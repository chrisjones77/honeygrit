# Hook bootstrap

Run `python3 scripts/check_governance.py` from a checkout. The check only verifies required governance artifacts exist and are nonempty.

The tracked `.githooks/pre-commit` is a prototype. To activate locally, first inspect existing `core.hooksPath` and preserve any existing hooks. Then run `chmod +x .githooks/pre-commit` and `git config --local core.hooksPath .githooks`. Do not silently replace existing hooks. The executable bit and hook behavior must be verified locally. Git hooks can be bypassed and are not a security boundary.

Independent CI, native Spec Kit adapters, UWH contract admission, and negative tests remain pending. No deployment authorization.
