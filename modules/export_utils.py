import io
import zipfile
from typing import Dict, Any, Optional

import pandas as pd


def _localize_headers(df: pd.DataFrame, lang: str) -> pd.DataFrame:
    lang = "en" if str(lang).lower().startswith("en") else "zh"
    mapping_zh = {
        "topic": "主题",
        "keywords": "关键词",
    }
    if lang == "zh":
        return df.rename(columns={c: mapping_zh.get(c, c) for c in df.columns})
    return df


def export_results_bundle(results: Dict[str, Any], lang: str, prefix: Optional[str] = None) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
        # topic keywords
        tk = results.get("topic_keywords")
        if isinstance(tk, pd.DataFrame):
            df_out = _localize_headers(tk, lang)
            name = f"{prefix+'_ ' if prefix else ''}topic_keywords_{lang}.csv".replace(" ", "")
            zf.writestr(name, df_out.to_csv(index=False))

        # doc-topic matrix
        dt = results.get("doc_topic_matrix")
        if isinstance(dt, pd.DataFrame):
            name = f"{prefix+'_ ' if prefix else ''}doc_topic_matrix_{lang}.csv".replace(" ", "")
            zf.writestr(name, dt.to_csv())

        # topic info (BERTopic)
        info = results.get("topic_info")
        if isinstance(info, pd.DataFrame):
            name = f"{prefix+'_ ' if prefix else ''}topic_info_{lang}.csv".replace(" ", "")
            zf.writestr(name, info.to_csv(index=False))

    buf.seek(0)
    return buf.getvalue()
