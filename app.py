import io
from typing import List, Dict, Optional, Tuple

import streamlit as st
import pandas as pd

from modules.i18n import I18N, get_text
from modules.file_io import read_uploaded_file, detect_text_columns
from modules.preprocessing import (
    PreprocessConfig,
    build_stopwords,
    preprocess_corpus,
)
from modules.lda_module import LDAModelConfig, run_lda_experiments
from modules.export_utils import export_results_bundle


APP_TITLE_KEY = "app_title"


def init_session_state():
    if "lang" not in st.session_state:
        st.session_state.lang = "zh"
    if "uploaded_df" not in st.session_state:
        st.session_state.uploaded_df = None
    if "text_column" not in st.session_state:
        st.session_state.text_column = None
    if "time_column" not in st.session_state:
        st.session_state.time_column = None
    if "results" not in st.session_state:
        st.session_state.results = {}
    if "auto_explain" not in st.session_state:
        st.session_state.auto_explain = True


def lang_switcher():
    col1, col2 = st.columns([1, 5])
    with col1:
        st.session_state.lang = st.toggle(
            label=get_text("lang_toggle"),
            value=(st.session_state.lang == "zh"),
            help=get_text("lang_toggle_help"),
        )
        st.session_state.lang = "zh" if st.session_state.lang else "en"
        I18N.set_lang(st.session_state.lang)
    with col2:
        st.title(get_text(APP_TITLE_KEY))


def step_file_upload():
    st.header(get_text("step_upload_title"))
    st.caption(get_text("step_upload_desc"))

    uploaded = st.file_uploader(
        get_text("upload_label"),
        type=["xlsx", "xls", "docx"],
        accept_multiple_files=False,
        help=get_text("upload_help"),
    )

    if uploaded is not None:
        try:
            df = read_uploaded_file(uploaded)
            st.session_state.uploaded_df = df
            text_cols = detect_text_columns(df)
            with st.expander(get_text("select_columns"), expanded=True):
                st.session_state.text_column = st.selectbox(
                    get_text("text_column_label"), text_cols or list(df.columns)
                )
                st.session_state.time_column = st.selectbox(
                    get_text("time_column_label"), [""] + list(df.columns), index=0
                )
            st.success(get_text("upload_success").format(rows=len(df)))
            with st.expander(get_text("preview")):
                st.dataframe(df.head(50))
        except Exception as e:
            st.error(get_text("upload_error").format(msg=str(e)))


def step_preprocess():
    st.header(get_text("step_preprocess_title"))
    st.caption(get_text("step_preprocess_desc"))
    if st.session_state.uploaded_df is None or st.session_state.text_column is None:
        st.info(get_text("need_upload_first"))
        return None

    with st.expander(get_text("stopwords_panel"), expanded=False):
        lang_choice = st.selectbox(get_text("language_for_stopwords"), ["zh", "en"],
                                   index=0 if st.session_state.lang == "zh" else 1)
        default_sw = build_stopwords(lang_choice)
        st.text_area(get_text("default_stopwords"), "\n".join(sorted(list(default_sw)))[:1000], height=120, disabled=True)
        user_sw_text = st.text_area(get_text("custom_stopwords"), "", height=120,
                                    help=get_text("custom_stopwords_help"))
        sw_file = st.file_uploader(get_text("upload_stopwords"), type=["txt"], accept_multiple_files=False)
        user_sw_from_file = set()
        if sw_file is not None:
            try:
                user_sw_from_file = set(io.StringIO(sw_file.getvalue().decode("utf-8")).read().splitlines())
                st.success(get_text("stopwords_file_loaded").format(n=len(user_sw_from_file)))
            except Exception as e:
                st.error(get_text("stopwords_file_error").format(msg=str(e)))

    with st.expander(get_text("clean_options"), expanded=True):
        min_df = st.slider(get_text("min_df"), 1, 20, 2, help=get_text("min_df_help"))
        max_df = st.slider(get_text("max_df"), 50, 100, 95, help=get_text("max_df_help"))
        min_token_length = st.slider(get_text("min_token_length"), 1, 10, 2, help=get_text("min_token_length_help"))
        do_stem_lemma = st.checkbox(get_text("do_stem_lemma"), value=(st.session_state.lang == "en"), help=get_text("do_stem_lemma_help"))
        do_jieba = st.checkbox(get_text("do_jieba"), value=(st.session_state.lang == "zh"), help=get_text("do_jieba_help"))
        ngram = st.selectbox(get_text("ngram"), ["unigram", "bigram", "trigram"], index=0, help=get_text("ngram_help"))

    config = PreprocessConfig(
        language=lang_choice,
        default_stopwords=default_sw,
        user_stopwords=set([s.strip() for s in user_sw_text.splitlines() if s.strip()]) | user_sw_from_file,
        min_df=min_df / 100 if max_df > 0 else 0.02,
        max_df=max_df / 100,
        min_token_length=min_token_length,
        do_stem_or_lemma=do_stem_lemma,
        do_jieba=do_jieba,
        ngram=ngram,
    )

    if st.button(get_text("run_preprocess")):
        with st.spinner(get_text("preprocess_running")):
            texts = st.session_state.uploaded_df[st.session_state.text_column].astype(str).fillna("").tolist()
            corpus, vectorizer, tokens_list = preprocess_corpus(texts, config)
            st.session_state.preprocessed = {
                "corpus": corpus,
                "vectorizer": vectorizer,
                "tokens_list": tokens_list,
            }
            st.success(get_text("preprocess_done").format(n=len(texts)))

    return config


def _render_auto_explain_for_lda(res: Dict[str, any]):
    if not res:
        return
    best_k = res.get("best_k")
    st.subheader(get_text("explain_section"))
    if best_k:
        st.write(f"{get_text('k_value')}: {best_k}")
    st.write("- " + ("一致性越高通常表示主题更可解释。" if I18N.lang == 'zh' else "Higher coherence often indicates more interpretable topics."))
    st.write("- " + ("困惑度用于衡量泛化能力，但不同实现不可直接比较。" if I18N.lang == 'zh' else "Perplexity indicates generalization but is not always comparable across impls."))


def step_model_selection_and_params():
    st.header(get_text("step_model_title"))
    st.caption(get_text("step_model_desc"))

    st.toggle(get_text("auto_explain"), value=st.session_state.auto_explain, key="auto_explain")

    st.subheader(get_text("lda_params"))
    k_mode = st.radio(get_text("k_mode"), [get_text("k_single"), get_text("k_range")], index=0, help=get_text("k_mode_help"))
    if k_mode == get_text("k_single"):
        k_values = [st.slider(get_text("k_value"), 2, 50, 10, help=get_text("k_value_help"))]
    else:
        k_min = st.slider(get_text("k_min"), 2, 20, 5, help=get_text("k_min_help"))
        k_max = st.slider(get_text("k_max"), 5, 50, 20, help=get_text("k_max_help"))
        k_values = list(range(min(k_min, k_max), max(k_min, k_max) + 1))

    alpha = st.selectbox(get_text("alpha"), ["auto", "symmetric", "asymmetric"], index=0, help=get_text("alpha_help"))
    eta = st.selectbox(get_text("beta"), ["auto", 0.01, 0.05, 0.1, 0.5], index=0, help=get_text("beta_help"))
    iterations = st.slider(get_text("iterations"), 200, 2000, 800, step=50, help=get_text("iterations_help"))
    topn = st.slider(get_text("topn"), 5, 50, 10, help=get_text("topn_help"))

    if st.button(get_text("run_lda")):
        if "preprocessed" not in st.session_state:
            st.warning(get_text("need_preprocess_first"))
        else:
            with st.spinner(get_text("lda_running")):
                tokens_list = st.session_state.preprocessed["tokens_list"]
                lda_cfg = LDAModelConfig(k_values=k_values, alpha=alpha, eta=eta, iterations=iterations, topn=topn)
                res = run_lda_experiments(tokens_list, lda_cfg)
                st.session_state.results["lda"] = res
                st.success(get_text("lda_done").format(k=len(k_values)))

    if "lda" in st.session_state.results:
        res = st.session_state.results["lda"]
        if res.get("perplexity_fig") is not None:
            st.plotly_chart(res["perplexity_fig"], use_container_width=True)
        if res.get("coherence_fig") is not None:
            st.plotly_chart(res["coherence_fig"], use_container_width=True)
        if res.get("topic_keywords") is not None:
            st.dataframe(res["topic_keywords"])
        if res.get("doc_topic_matrix") is not None:
            st.dataframe(res["doc_topic_matrix"].head(50))
        html = res.get("pyldavis_html")
        if html:
            st.components.v1.html(html, height=800, scrolling=True)

        if st.session_state.auto_explain:
            _render_auto_explain_for_lda(res)

        st.download_button(
            label=get_text("download_results"),
            data=export_results_bundle(res, lang=st.session_state.lang),
            file_name=f"lda_results_{st.session_state.lang}.zip",
            mime="application/zip",
        )


def main():
    st.set_page_config(page_title="LDA Toolkit", layout="wide")
    init_session_state()
    I18N.set_lang(st.session_state.lang)

    lang_switcher()

    steps = st.tabs([
        get_text("nav_upload"),
        get_text("nav_preprocess"),
        get_text("nav_model"),
        get_text("nav_help"),
    ])

    with steps[0]:
        step_file_upload()

    with steps[1]:
        step_preprocess()

    with steps[2]:
        step_model_selection_and_params()

    with steps[3]:
        st.header(get_text("help_title"))
        st.markdown(get_text("help_markdown"))


if __name__ == "__main__":
    main()
