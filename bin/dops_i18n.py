"""design-ops: tiny message helper for human-facing script output (FB-013).

Scripts write console output and generated human documents in the user's docs_language
(resolved by dops-config.py). Messages exist in English and German; other languages fall back to English.
Usage in a script:
    import pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    from dops_i18n import t, LANG
    print(t("Done", "Fertig"))
"""
import importlib.util, pathlib

_cfg = pathlib.Path(__file__).resolve().parent / "dops-config.py"


def _resolve():
    try:
        spec = importlib.util.spec_from_file_location("dops_config", _cfg)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        return mod.resolve()
    except Exception:
        return {"docs_language": "en", "decimal_separator": ".", "date_format": "YYYY-MM-DD"}


_R = _resolve()
LANG = _R["docs_language"]
AGENT = _R.get("agent", "claude")
DECIMAL = _R["decimal_separator"]
DATE_FORMAT = _R["date_format"]
_PY_DATE = {"DD.MM.YYYY": "%d.%m.%Y", "YYYY-MM-DD": "%Y-%m-%d", "MM/DD/YYYY": "%m/%d/%Y", "DD/MM/YYYY": "%d/%m/%Y", "DD-MM-YYYY": "%d-%m-%Y"}
PY_DATE = _PY_DATE.get(DATE_FORMAT, "%Y-%m-%d")
DE = LANG.lower().startswith("de")
CHAT_DE = _R.get("chat_language", LANG).lower().startswith("de")


def t(en, de=None):
    """English text, German variant if docs_language is German."""
    return de if (DE and de is not None) else en
