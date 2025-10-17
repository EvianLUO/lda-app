from typing import List
import pandas as pd
from docx import Document


def read_uploaded_file(uploaded_file) -> pd.DataFrame:
    name = uploaded_file.name.lower()
    if name.endswith(".xlsx") or name.endswith(".xls"):
        return pd.read_excel(uploaded_file)
    if name.endswith(".docx"):
        doc = Document(uploaded_file)
        paragraphs = [p.text.strip() for p in doc.paragraphs if p.text and p.text.strip()]
        return pd.DataFrame({"text": paragraphs})
    raise ValueError(f"Unsupported file type: {uploaded_file.name}")


def detect_text_columns(df: pd.DataFrame) -> List[str]:
    candidates: List[str] = []
    for col in df.columns:
        if pd.api.types.is_string_dtype(df[col]) or df[col].dtype == object:
            candidates.append(col)
    ordered = sorted(
        candidates,
        key=lambda c: (0 if any(k in str(c).lower() for k in ["text", "content", "body"]) else 1, str(c)),
    )
    return ordered
