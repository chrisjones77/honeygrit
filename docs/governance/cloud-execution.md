# Portable engineering execution architecture

Status: proposed; owner authorized investigation and bootstrap, not deployment.

## Direction
GitHub is the source and independent verification plane. Evaluate Cloudflare OS as an optional workspace and supervision substrate for QVCH/UWH/Spec Kit. HONEYGRIT is the first reference application, not the owner of shared frameworks.

## Boundaries
Keep unrelated commercial projects, their IP, identities, credentials, infrastructure and datasets outside the integration. Shared generic frameworks may be independently reused. No real OT connectivity, public service exposure or automatic deployment.

## Execution profiles
- local: developer workstation
- github: ephemeral hosted CI
- cloudflare: proposed isolated workspace adapter

All profiles must preserve scope, exact source revision, authority, evidence and independent review semantics. Provider-specific capabilities must be verified, not inferred. No provider adapter may silently expand authority.

## Sequence
1. Establish GitHub-hosted structural verification and negative tests.
2. Resolve and pin canonical framework versions and native extension interfaces.
3. Implement shared contract and evidence conformance tests.
4. Evaluate upstream Cloudflare OS and Gatekeepers against the same tests, including SHA-256 Git compatibility.
5. Integrate 4H supervision, MRM policy and evidence services only after interface verification.
6. Consider additional Wasi River applications separately.

No cloud resources or deployment authorized by this document.
