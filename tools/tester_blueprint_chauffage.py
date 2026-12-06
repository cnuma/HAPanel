r"""HAPanel : simulateur du blueprint chauffage/agenda_piece.yaml (D058, T24, T27).

Rend les modeles comme Home Assistant (types natifs), execute conditions, if,
choose et actions sur un thermostat simule, et compare les appels obtenus
(set_hvac_mode, set_preset_mode, set_temperature, journal) aux attendus :
radiateurs, clims, mode et consigne dans le titre, presence. Ne remplace pas
l'essai dans HA (cahier Z). Depuis la racine du depot :

    .venv\Scripts\python -I tools\tester_blueprint_chauffage.py blueprints\automation\chauffage\agenda_piece.yaml

Sortie : une ligne OK/KO par cas, puis TOUT OK (code 0) ou ECHEC (code 1).
"""
import sys, re, ast, yaml, jinja2, datetime as dt
from types import SimpleNamespace as NS

class L(yaml.SafeLoader): pass
L.add_constructor('!input', lambda l, n: ('INPUT', l.construct_scalar(n)))
BP = yaml.load(open(sys.argv[1], encoding='utf-8'), Loader=L)
DEF = {}
def collect(o):
    for k, v in o.items():
        if 'input' in v: collect(v['input'])
        else: DEF[k] = v.get('default')
collect(BP['blueprint']['input'])

env = jinja2.Environment()
env.filters['regex_findall'] = lambda v, p: re.findall(p, v)
_float = env.filters.get('float')
def flt(v, d=0.0):
    try: return float(v)
    except (TypeError, ValueError): return d
env.filters['float'] = flt

def natif(s):
    s = s.strip()
    try:
        v = ast.literal_eval(s)
        return v
    except Exception:
        return s

def resolve(o, ins):
    if isinstance(o, tuple) and o[0] == 'INPUT': return ins[o[1]]
    if isinstance(o, dict): return {k: resolve(v, ins) for k, v in o.items()}
    if isinstance(o, list): return [resolve(v, ins) for v in o]
    return o

class Stop(Exception): pass

def run(nom, *, cal='off', msg='', clim=None, tid='agenda', capteurs=(), heure='10:00',
        attendu=None, **ins_over):
    ins = dict(DEF); ins.update(ins_over)
    now = dt.datetime(2026, 11, 25, *map(int, heure.split(':')), tzinfo=dt.timezone.utc)
    ents = {f'binary_sensor.c{i}': NS(state=s, last_changed=now - dt.timedelta(minutes=m))
            for i, (s, m) in enumerate(capteurs)}
    ins['capteurs_presence'] = list(ents)
    ins['calendrier'] = 'calendar.p'; ins['thermostat'] = 'climate.p'
    th = dict(clim)
    appels = []
    def states(e): return cal if e == 'calendar.p' else th['state']
    def state_attr(e, a):
        if e == 'calendar.p': return msg if a == 'message' else None
        return th.get(a)
    base = dict(now=lambda: now, timedelta=dt.timedelta, expand=lambda l: [ents[e] for e in l],
                states=states, state_attr=state_attr, trigger=NS(id=tid), none=None)
    ctx = dict(base)
    for k, v in resolve(BP['variables'], ins).items():
        ctx[k] = natif(env.from_string(v).render(**ctx)) if isinstance(v, str) and '{' in v else v
    for k, v in resolve(BP.get('trigger_variables', {}), ins).items(): ctx[k] = v
    def rend(t): return natif(env.from_string(t).render(**ctx))
    def cond(c):
        assert c['condition'] == 'template'
        return rend(c['value_template']) in (True, 'True', 'true')
    def exe(seq):
        for a in seq:
            if 'variables' in a:
                for k, v in a['variables'].items():
                    ctx[k] = rend(v) if isinstance(v, str) else v
            elif 'condition' in a:
                if not cond(a): raise Stop('condition')
            elif 'if' in a:
                if all(cond(c) for c in a['if']): exe(a['then'])
                elif 'else' in a: exe(a['else'])
            elif 'choose' in a:
                for br in a['choose']:
                    if all(cond(c) for c in br['conditions']): exe(br['sequence']); break
                else: exe(a.get('default', []))
            elif 'action' in a:
                data = {k: rend(v) if isinstance(v, str) else v for k, v in (a.get('data') or {}).items()}
                appels.append((a['action'], data))
                if a['action'] == 'climate.set_hvac_mode': th['state'] = data['hvac_mode']
                if a['action'] == 'climate.set_preset_mode': th['preset_mode'] = data['preset_mode']
                if a['action'] == 'climate.set_temperature':
                    for k2 in ('temperature', 'target_temp_low', 'target_temp_high'):
                        if k2 in data: th[k2] = float(data[k2])
            elif 'wait_template' in a: pass
            elif 'stop' in a: raise Stop(a['stop'])
            else: raise ValueError(a)
    try:
        for c in BP['conditions']:
            if not cond(c): raise Stop('condition globale')
        exe(BP['actions'])
    except Stop as e:
        appels.append(('stop', str(e)))
    res = [(n, d) for n, d in appels if n != 'stop']
    simple = [(n.split('.')[1], *[v for v in d.values()]) for n, d in res]
    ok = simple == attendu or (attendu == 'journal' and len(simple) == 1 and simple[0][0] == 'write' and 'cool' in simple[0][3])
    print('OK ' if ok else 'KO ', nom, '->', simple, '' if ok else f'   attendu {attendu}  [{appels}]')
    return ok

GEN = dict(state='heat', preset_mode='eco', preset_modes=['none', 'away', 'comfort', 'eco', 'activity'],
           hvac_modes=['off', 'heat'], temperature=17.0, min_temp=7, max_temp=35)
CLIM = dict(state='off', preset_mode=None, preset_modes=None, hvac_modes=['off', 'heat', 'cool', 'dry', 'fan_only'],
            temperature=22.0, min_temp=16, max_temp=30)
CLIMP = dict(CLIM, preset_mode='none', preset_modes=['none', 'eco', 'boost'])
AUTO = dict(state='heat_cool', preset_mode=None, preset_modes=None, hvac_modes=['off', 'heat_cool'],
            temperature=None, target_temp_low=18.0, target_temp_high=26.0, min_temp=16, max_temp=30)
R = []
# --- Radiateurs : comportement d'avant inchangé
R.append(run('radiateur, Boost', cal='on', msg='Boost', clim=GEN, attendu=[('set_preset_mode', 'activity')]))
R.append(run('radiateur, hors evenement eco deja', clim=GEN, attendu=[]))
R.append(run('radiateur eteint, Confort : rien', cal='on', msg='Confort', clim=dict(GEN, state='off'), attendu=[]))
R.append(run('radiateur rallume (mode)', cal='on', msg='Confort', tid='mode', clim=GEN, attendu=[('set_preset_mode', 'comfort')]))
R.append(run('radiateur, titre Reunion -> confort', cal='on', msg='Réunion', clim=GEN, attendu=[('set_preset_mode', 'comfort')]))
R.append(run('radiateur, Hors-gel', cal='on', msg='Hors-gel', clim=GEN, attendu=[('set_preset_mode', 'away')]))
R.append(run('radiateur, consigne titre 21', cal='on', msg='Confort 21', clim=GEN,
             attendu=[('set_preset_mode', 'none'), ('set_temperature', 21.0)]))
R.append(run('radiateur, consigne 19,5 seule', cal='on', msg='19,5 °C', clim=dict(GEN, preset_mode='none'),
             attendu=[('set_temperature', 19.5)]))
# --- Clim : mode et consigne dans le titre
R.append(run('clim eteinte, Froid 25', cal='on', msg='Froid 25', clim=CLIM,
             attendu=[('set_hvac_mode', 'cool'), ('set_temperature', 25.0)]))
R.append(run('clim eteinte, Chaud 21,5', cal='on', msg='Chaud 21,5', clim=CLIM,
             attendu=[('set_hvac_mode', 'heat'), ('set_temperature', 21.5)]))
R.append(run('clim froid, Chaud (methode consigne)', cal='on', msg='chaud', methode='consigne', clim=dict(CLIM, state='cool'),
             attendu=[('set_hvac_mode', 'heat'), ('set_temperature', 20.0)]))
R.append(run('clim, Froid Eco (consigne)', cal='on', msg='Froid éco', methode='consigne', clim=CLIM,
             attendu=[('set_hvac_mode', 'cool'), ('set_temperature', 28.0)]))
R.append(run('clim, Froid Hors-gel borne a 30', cal='on', msg='Froid hors-gel', methode='consigne', clim=CLIM,
             attendu=[('set_hvac_mode', 'cool'), ('set_temperature', 30.0)]))
R.append(run('clim, Arret', cal='on', msg='Arrêt', clim=dict(CLIM, state='cool'), attendu=[('set_hvac_mode', 'off')]))
R.append(run('clim froid, fin evenement, hors = arret', clim=dict(CLIM, state='cool'), hors_evenement='arret',
             attendu=[('set_hvac_mode', 'off')]))
R.append(run('clim eteinte, hors = arret : rien', clim=CLIM, hors_evenement='arret', attendu=[]))
R.append(run('clim froid, fin evenement, hors eco (consigne)', clim=dict(CLIM, state='cool'), methode='consigne',
             attendu=[('set_temperature', 28.0)]))
R.append(run('clim froid, Confort sans mode (consigne)', cal='on', msg='Confort', methode='consigne', clim=dict(CLIM, state='cool'),
             attendu=[('set_temperature', 25.0)]))
R.append(run('clim chaud manuel pendant Froid 25 (mode) : rien', cal='on', msg='Froid 25', tid='mode', clim=dict(CLIM, state='heat'), attendu=[]))
R.append(run('clim eteinte a la main pendant Froid 25 : rien', cal='on', msg='Froid 25', tid='mode', clim=CLIM, attendu=[]))
R.append(run('clim allumee a la main, hors = arret : rien', tid='mode', clim=dict(CLIM, state='cool'), hors_evenement='arret', attendu=[]))
R.append(run('clim en dry, Confort : rien', cal='on', msg='Confort', methode='consigne', clim=dict(CLIM, state='dry'), attendu=[]))
R.append(run('clim, Froid : mode absent', cal='on', msg='Froid 25', clim=dict(CLIM, hvac_modes=['off', 'heat']), attendu='journal'))
R.append(run('clim prereglages, Froid Eco (preset)', cal='on', msg='Froid éco', clim=CLIMP, attendu=[('set_hvac_mode', 'cool'), ('set_preset_mode', 'eco')]))
R.append(run('clim prereglages, Froid 24 (preset none)', cal='on', msg='Froid 24', clim=dict(CLIMP, preset_mode='eco'),
             attendu=[('set_hvac_mode', 'cool'), ('set_preset_mode', 'none'), ('set_temperature', 24.0)]))
# --- Auto à deux bornes
R.append(run('auto, Confort (consigne)', cal='on', msg='Confort', methode='consigne', clim=AUTO,
             attendu=[('set_temperature', 20.0, 25.0)]))
R.append(run('auto, titre 19 27', cal='on', msg='Confort 19 27', clim=AUTO, attendu=[('set_temperature', 19.0, 27.0)]))
R.append(run('auto, deja 18-26 hors eco? (17->borne 16?)', clim=AUTO, methode='consigne', attendu=[('set_temperature', 17.0, 28.0)]))
# --- Présence
R.append(run('presence, clim froid eco -> confort', tid='presence', capteurs=[('on', 0)], presence_activee=True, methode='consigne',
             clim=dict(CLIM, state='cool', temperature=28.0), attendu=[('set_temperature', 25.0)]))
R.append(run('presence, consigne manuelle 23 respectee', tid='presence', capteurs=[('on', 0)], presence_activee=True, methode='consigne',
             clim=dict(CLIM, state='cool', temperature=23.0), attendu=[]))
R.append(run('presence, clim eteinte : rien', tid='presence', capteurs=[('on', 0)], presence_activee=True, clim=CLIM, attendu=[]))
R.append(run('fin presence, hors = arret -> off', tid='fin_presence', capteurs=[('off', 40)], presence_activee=True, methode='consigne',
             hors_evenement='arret', clim=dict(CLIM, state='cool', temperature=25.0), attendu=[('set_hvac_mode', 'off')]))
R.append(run('presence radiateur (preset)', tid='presence', capteurs=[('on', 0)], presence_activee=True, clim=GEN,
             attendu=[('set_preset_mode', 'comfort')]))
R.append(run('presence option eteinte', tid='presence', capteurs=[('on', 0)], clim=GEN, attendu=[]))
R.append(run('presence pendant evenement', tid='presence', cal='on', msg='Eco', capteurs=[('on', 0)], presence_activee=True, clim=GEN, attendu=[]))
R.append(run('demarrage, Froid 25, clim eteinte', tid='demarrage', cal='on', msg='Froid 25', clim=CLIM,
             attendu=[('set_hvac_mode', 'cool'), ('set_temperature', 25.0)]))
print('TOUT OK' if all(R) else 'ECHEC')
sys.exit(0 if all(R) else 1)
