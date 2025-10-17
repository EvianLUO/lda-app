from dataclasses import dataclass
from typing import List, Dict, Any

import pandas as pd
import plotly.graph_objects as go
from gensim.corpora import Dictionary
from gensim.models.ldamodel import LdaModel
from gensim.models.coherencemodel import CoherenceModel

try:
    import pyLDAvis.gensim_models as gensimvis  # type: ignore
    import pyLDAvis  # type: ignore
except Exception:  # pragma: no cover
    gensimvis = None
    pyLDAvis = None


@dataclass
class LDAModelConfig:
    k_values: List[int]
    alpha: Any
    eta: Any
    iterations: int
    topn: int


def _topics_to_df(model: LdaModel, topn: int) -> pd.DataFrame:
    rows = []
    for tid in range(model.num_topics):
        terms = model.show_topic(tid, topn=topn)
        keywords = ", ".join([w for w, _ in terms])
        rows.append({"topic": tid, "keywords": keywords})
    return pd.DataFrame(rows)


def run_lda_experiments(tokens_list: List[List[str]], cfg: LDAModelConfig) -> Dict[str, Any]:
    dictionary = Dictionary(tokens_list)
    bow_corpus = [dictionary.doc2bow(toks) for toks in tokens_list]

    perplexities = []
    coherences = []
    models_by_k: Dict[int, LdaModel] = {}

    for k in cfg.k_values:
        model = LdaModel(
            corpus=bow_corpus,
            id2word=dictionary,
            num_topics=k,
            alpha=cfg.alpha,
            eta=cfg.eta,
            iterations=cfg.iterations,
            random_state=42,
        )
        models_by_k[k] = model
        # gensim reports per-word bound; convert to perplexity approx
        try:
            perplexity = float(2 ** (-model.log_perplexity(bow_corpus)))
        except Exception:
            perplexity = float("nan")
        perplexities.append({"K": k, "Perplexity": perplexity})

        cm = CoherenceModel(model=model, texts=tokens_list, dictionary=dictionary, coherence='c_v')
        coherences.append({"K": k, "Coherence": float(cm.get_coherence())})

    # figures
    px_vals = pd.DataFrame(perplexities)
    cx_vals = pd.DataFrame(coherences)

    perp_fig = go.Figure()
    perp_fig.add_trace(go.Scatter(x=px_vals["K"], y=px_vals["Perplexity"], mode='lines+markers', name='Perplexity'))
    perp_fig.update_layout(title="Perplexity vs K", xaxis_title="K", yaxis_title="Perplexity")

    coh_fig = go.Figure()
    coh_fig.add_trace(go.Scatter(x=cx_vals["K"], y=cx_vals["Coherence"], mode='lines+markers', name='Coherence'))
    coh_fig.update_layout(title="Coherence vs K", xaxis_title="K", yaxis_title="Coherence (c_v)")

    # choose best by coherence
    best_k = int(cx_vals.sort_values("Coherence", ascending=False).iloc[0]["K"]) if len(cx_vals) else cfg.k_values[0]
    best_model = models_by_k[best_k]

    topic_keywords = _topics_to_df(best_model, cfg.topn)

    # doc-topic matrix (top topic per doc)
    doc_topic_rows = []
    for i, bow in enumerate(bow_corpus):
        dist = best_model.get_document_topics(bow, minimum_probability=0.0)
        row = {f"topic_{t}": p for t, p in dist}
        row["doc_id"] = i
        doc_topic_rows.append(row)
    doc_topic_df = pd.DataFrame(doc_topic_rows).set_index("doc_id").fillna(0)

    # pyLDAvis html
    pyldavis_html = None
    if gensimvis is not None and pyLDAvis is not None:
        try:
            prepared = gensimvis.prepare(best_model, bow_corpus, dictionary, mds='mmds')
            pyldavis_html = pyLDAvis.prepared_data_to_html(prepared)
        except Exception:
            pyldavis_html = None

    return {
        "perplexity_fig": perp_fig,
        "coherence_fig": coh_fig,
        "topic_keywords": topic_keywords,
        "doc_topic_matrix": doc_topic_df,
        "pyldavis_html": pyldavis_html,
        "best_k": best_k,
    }
