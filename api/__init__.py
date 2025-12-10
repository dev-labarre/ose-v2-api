"""OSE v3 API Package"""

import os
import sys
from pathlib import Path


# Ensure the sibling ose-v2 package (which exposes the `src` module) is on the
# import path. Allows running the API without installing ose-v2 globally.
_API_ROOT = Path(__file__).resolve().parents[1]
_default_ose_root = _API_ROOT.parent / "ose-v2"
_ose_root = Path(os.environ.get("OSE_V2_PATH", _default_ose_root))

for candidate in (_ose_root, _ose_root / "src"):
    if candidate.exists():
        candidate_str = str(candidate.resolve())
        if candidate_str not in sys.path:
            sys.path.insert(0, candidate_str)

