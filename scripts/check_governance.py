"""Bootstrap structural check; not framework conformance or safety approval."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ['README.md', 'AGENTS.md', 'PROJECT-MAP.md', 'docs/governance/integration.md', 'specs/001-harness-integration/spec.md']
missing = [p for p in REQUIRED if not (ROOT / p).is_file() or not (ROOT / p).stat().st_size]
if missing:
    print('Missing governance artifacts:', ', '.join(missing), file=sys.stderr)
    sys.exit(1)
print('Bootstrap structural check passed; framework conformance not assessed.')
