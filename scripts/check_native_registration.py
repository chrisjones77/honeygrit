from pathlib import Path
import sys
import yaml

fixture = Path(sys.argv[1])
config = yaml.safe_load((fixture / '.specify/extensions.yml').read_text())
manifest = yaml.safe_load((fixture / '.specify/extensions/honeygrit-governance/extension.yml').read_text())
assert 'honeygrit-governance' in config['installed']
for event, expected in manifest['hooks'].items():
    matches = [h for h in config['hooks'][event] if h['extension'] == 'honeygrit-governance']
    assert len(matches) == 1, event
    h = matches[0]
    assert h['command'] == expected['command'], event
    assert h['enabled'] is True and h['optional'] is False, event
    print(event, h['command'], 'registered and mandatory')
assert len(manifest['hooks']) == 8
print('Native registration verified; actual agent dispatch and authority enforcement not assessed.')
