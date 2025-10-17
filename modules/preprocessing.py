from dataclasses import dataclass
from typing import List, Set, Tuple
import os
import re

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer

try:
    import jieba  # type: ignore
except Exception:  # pragma: no cover
    jieba = None


_ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "stopwords")


@dataclass
class PreprocessConfig:
    language: str
    default_stopwords: Set[str]
    user_stopwords: Set[str]
    min_df: float
    max_df: float
    min_token_length: int
    do_stem_or_lemma: bool
    do_jieba: bool
    ngram: str  # 'unigram' | 'bigram' | 'trigram'


def _read_stopwords_file(path: str) -> Set[str]:
    if not os.path.exists(path):
        return set()
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return set(w.strip() for w in f if w.strip())


def build_stopwords(language: str) -> Set[str]:
    language = "zh" if str(language).lower().startswith("zh") else "en"
    defaults = set()
    if language == "zh":
        defaults |= _read_stopwords_file(os.path.join(_ASSETS_DIR, "zh.txt"))
        # minimal zh defaults
        defaults |= {"的", "了", "和", "是", "在", "就", "也", "与", "及", "或", "我们", "他们"}
    else:
        defaults |= _read_stopwords_file(os.path.join(_ASSETS_DIR, "en.txt"))
        defaults |= {"the", "a", "an", "and", "or", "is", "are", "to", "of", "in", "that", "for"}
    return defaults


_word_re = re.compile(r"[A-Za-z\u4e00-\u9fa5]+")


def _basic_tokenize(text: str, language: str, do_jieba: bool) -> List[str]:
    text = str(text).lower()
    if language == "zh" and do_jieba and jieba is not None:
        return [t.strip() for t in jieba.cut(text) if t.strip()]
    # fallback: extract words (english letters + CJK)
    return _word_re.findall(text)


def _apply_min_len(tokens: List[str], min_len: int) -> List[str]:
    if min_len <= 1:
        return tokens
    return [t for t in tokens if len(t) >= min_len]


def _join_tokens(tokens_list: List[List[str]]) -> List[str]:
    return [" ".join(tokens) for tokens in tokens_list]


def _ngram_range(ngram: str) -> Tuple[int, int]:
    if ngram == "bigram":
        return (1, 2)
    if ngram == "trigram":
        return (1, 3)
    return (1, 1)


def preprocess_corpus(texts: List[str], config: PreprocessConfig):
    stopwords = set(w.strip() for w in (config.default_stopwords | config.user_stopwords) if w)

    tokens_list: List[List[str]] = []
    for t in texts:
        tokens = _basic_tokenize(t, config.language, config.do_jieba)
        tokens = [tok for tok in tokens if tok not in stopwords]
        tokens = _apply_min_len(tokens, config.min_token_length)
        tokens_list.append(tokens)

    docs_joined = _join_tokens(tokens_list)
    ngram_range = _ngram_range(config.ngram)
    vectorizer = CountVectorizer(min_df=config.min_df, max_df=config.max_df, ngram_range=ngram_range)
    vectorizer.fit(docs_joined)

    # corpus here retains original tokens for later LDA/BERTopic usage
    corpus = docs_joined

    return corpus, vectorizer, tokens_list
