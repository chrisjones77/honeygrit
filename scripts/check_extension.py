from pathlib import Path
import copy
import yaml

ROOT = Path(__file__).resolve().parents[1] / 'extensions/honeygrit-governance'
EXPECTED = {'before_specify','after_specify','before_plan','after_plan','after_tasks','before_implement','after_implement','after_analyze'}

def validate(m):
    if set(m['hooks']) != EXPECTED:
        raise ValueError('hook coverage mismatch')
    commands = {c['name']: c['file'] for c in m['provides']['commands']}
    if len(commands) != len(EXPECTED) + 1:
        raise ValueError('command coverage mismatch')
    event = m['events']['session_start']['command']
    if event not in commands or not (ROOT / commands[event]).is_file():
        raise ValueError('missing session event command')
    for hook in m['hooks'].values():
        if hook['optional'] is not False or hook['command'] not in commands:
            raise ValueError('invalid mandatory hook binding')
        p = (ROOT / commands[hook['command']]).resolve()
        if not p.is_relative_to(ROOT.resolve()) or not p.is_file():
            raise ValueError('missing or external command')

m = yaml.safe_load((ROOT / 'extension.yml').read_text())
validate(m)
for mutate in (lambda x: x['hooks'].pop('before_implement'), lambda x: x['hooks']['before_implement'].update(optional=True), lambda x: x['hooks']['before_implement'].update(command='unknown')):
    bad = copy.deepcopy(m)
    mutate(bad)
    try:
        validate(bad)
    except ValueError:
        continue
    raise SystemExit('negative fixture unexpectedly accepted')
print('Extension structural checks passed; native installation and dispatch not assessed.')
