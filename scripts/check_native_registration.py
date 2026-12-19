from pathlib import Path
import sys
import copy
import yaml

ID = "honeygrit-governance"
EVENTS = ("before_specify","after_specify","before_plan","after_plan","after_tasks","before_implement","after_implement","after_analyze")

def verify(config, manifest, expected):
    assert manifest == expected, "Manifest mismatch"
    assert set(manifest["hooks"]) == set(EVENTS), "Hook membership"
    assert ID in config["installed"], "Missing extension"
    actual = {event for event, bindings in config["hooks"].items() if any(h["extension"] == ID for h in bindings)}
    assert actual == set(EVENTS), "Registry hook membership"
    for event in EVENTS:
        matches = [h for h in config["hooks"].get(event,[]) if h["extension"] == ID]
        assert len(matches)==1, "Binding membership"
        h=matches[0]
        assert h["command"]==manifest["hooks"][event]["command"]==f"speckit.{ID}.{event.replace('_','-')}", "Binding identity"
        assert h["enabled"] is True and h["optional"] is False and manifest["hooks"][event]["optional"] is False, "Mandatory binding"

fixture = Path(sys.argv[1])
expected = yaml.safe_load(Path(sys.argv[2]).read_text())
config = yaml.safe_load((fixture / ".specify/extensions.yml").read_text())
manifest = yaml.safe_load((fixture / ".specify/extensions" / ID / "extension.yml").read_text())
verify(config,manifest,expected)
for event in EVENTS:
    print("HG_NATIVE_BINDING",event)
for name,diagnostic in (("missing","Registry hook membership"),("optional","Mandatory binding"),("wrong","Binding identity"),("extra","Registry hook membership")):
    bad=copy.deepcopy(config)
    hooks=bad["hooks"][EVENTS[0]]
    h=next(h for h in hooks if h["extension"]==ID)
    if name=="missing": hooks.remove(h)
    elif name=="optional": h["optional"]=True
    elif name=="wrong": h["command"]="wrong"
    else: bad["hooks"]["unexpected_event"]=[copy.deepcopy(h)]
    try: verify(bad,manifest,expected)
    except AssertionError as exc:
        if str(exc)!=diagnostic: raise
        print("HG_NATIVE_NEGATIVE",name,diagnostic)
    else: raise RuntimeError("Negative accepted")
print("HG_NATIVE_REGISTRATION_PASS execution_authorized=false")
