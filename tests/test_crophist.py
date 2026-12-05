import pytest
import mobile.crophist as mod

CASES = [
    ("crh_undo_stack", (1,)),
    ("crh_export_current", (1,)),
    ("crh_rotate_merge", (1,)),
    ("crh_quality_restore", (1,)),
    ("crh_draft_save", (1,)),
    ("crh_image_coord", (1,)),
    ("load_crophist", (1,)),
    ("build_crophist", (1,)),
    ("render_crophist", (1,)),
    ("validate_crophist", (1,)),
    ("metrics_crophist", (1,)),
    ("audit_crophist", (1,)),
    ("fallback_crophist", (1,)),
    ("determinism_crophist", (1,)),
    ("replay_crophist", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
