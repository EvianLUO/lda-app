from typing import Dict


class I18N:
    lang: str = "zh"

    TEXTS: Dict[str, Dict[str, str]] = {
        "zh": {
            "app_title": "LDA 主题分析工具",
            "lang_toggle": "中文 / English",
            "lang_toggle_help": "切换界面语言 / Toggle UI language",

            "nav_upload": "文件上传",
            "nav_preprocess": "预处理配置",
            "nav_model": "模型与结果",
            "nav_help": "帮助说明",

            "step_upload_title": "步骤 1：上传文件",
            "step_upload_desc": "支持 Excel（.xlsx/.xls）与 Word（.docx），请选择包含文本的列。",
            "upload_label": "上传文件",
            "upload_help": "上传包含待分析文本的 Excel 或 Word 文件",
            "select_columns": "选择列",
            "text_column_label": "文本列",
            "time_column_label": "时间列（可选）",
            "upload_success": "读取成功，共 {rows} 行。",
            "upload_error": "读取失败：{msg}",
            "preview": "预览",

            "step_preprocess_title": "步骤 2：预处理配置",
            "step_preprocess_desc": "配置停用词、分词、词干/词形、N-gram 等文本清洗选项。",
            "need_upload_first": "请先完成文件上传与列选择。",
            "stopwords_panel": "停用词管理",
            "language_for_stopwords": "停用词语言",
            "default_stopwords": "默认停用词（只读，截断展示）",
            "custom_stopwords": "自定义停用词（每行一个）",
            "custom_stopwords_help": "可手动添加或通过下方上传文件追加。",
            "upload_stopwords": "上传停用词文件（.txt，UTF-8，每行一个）",
            "stopwords_file_loaded": "停用词文件读取成功，{n} 条。",
            "stopwords_file_error": "停用词文件读取失败：{msg}",
            "clean_options": "文本清洗选项",
            "min_df": "最小词频（文档比例%）",
            "min_df_help": "丢弃在少于该比例文档中出现的词。",
            "max_df": "最大文档频率（%）",
            "max_df_help": "丢弃过于常见的词（如停用词）。",
            "min_token_length": "最小词长",
            "min_token_length_help": "过滤过短的词。",
            "do_stem_lemma": "英文词干/词形还原",
            "do_stem_lemma_help": "将单词还原到词干或原型。",
            "do_jieba": "中文分词（jieba）",
            "do_jieba_help": "中文需先分词。",
            "ngram": "N-gram 设置",
            "ngram_help": "是否包含词组：unigram/bigram/trigram。",
            "run_preprocess": "开始预处理",
            "preprocess_running": "正在预处理…",
            "preprocess_done": "预处理完成，共 {n} 条文本。",

            "step_model_title": "步骤 3：模型与参数",
            "step_model_desc": "运行 LDA 并查看结果与导出。",

            "lda_params": "LDA 参数设置",
            "k_mode": "主题数量 K 模式",
            "k_mode_help": "选择单个K或设定范围评估。",
            "k_single": "单值",
            "k_range": "区间",
            "k_value": "主题数量 K",
            "k_value_help": "主题数；过小混合，过大碎片。",
            "k_min": "K 最小值",
            "k_min_help": "范围评估下界。",
            "k_max": "K 最大值",
            "k_max_help": "范围评估上界。",
            "alpha": "Alpha（先验）",
            "alpha_help": "文档-主题稀疏度，auto/对称/非对称。",
            "beta": "Beta / Eta（先验）",
            "beta_help": "主题-词稀疏度，auto更智能。",
            "iterations": "迭代次数",
            "iterations_help": "训练步数，越大越稳但更慢。",
            "topn": "每个主题的 TopN 关键词",
            "topn_help": "每个主题展示的关键词数量。",
            "run_lda": "运行 LDA",
            "need_preprocess_first": "请先完成预处理。",
            "lda_running": "LDA 训练与评估中…",
            "lda_done": "LDA 结束，尝试了 {k} 组 K。",

            "download_results": "打包导出结果",

            "auto_explain": "自动解释结果",
            "explain_section": "结果解读",

            "help_title": "帮助文档 / 使用说明",
            "help_markdown": (
                "**使用步骤**：\n"
                "1. 上传 Excel/Word 文件，并选择文本列。\n"
                "2. 配置停用词与清洗参数，运行预处理。\n"
                "3. 设置 LDA 参数并运行，查看图表与表格。\n"
                "4. 可打包导出结果（表头随语言变化）。\n"
            ),
        },
        "en": {
            "app_title": "LDA Topic Analysis Toolkit",
            "lang_toggle": "中文 / English",
            "lang_toggle_help": "Toggle UI language / 切换界面语言",

            "nav_upload": "Upload",
            "nav_preprocess": "Preprocess",
            "nav_model": "Model & Results",
            "nav_help": "Help",

            "step_upload_title": "Step 1: Upload Files",
            "step_upload_desc": "Support Excel (.xlsx/.xls) and Word (.docx). Select the text column.",
            "upload_label": "Upload file",
            "upload_help": "Upload Excel or Word file containing texts",
            "select_columns": "Select columns",
            "text_column_label": "Text column",
            "time_column_label": "Time column (optional)",
            "upload_success": "Loaded successfully with {rows} rows.",
            "upload_error": "Failed to read: {msg}",
            "preview": "Preview",

            "step_preprocess_title": "Step 2: Preprocessing",
            "step_preprocess_desc": "Configure stopwords, tokenization, stemming/lemmatization, and N-gram.",
            "need_upload_first": "Please upload file and select columns first.",
            "stopwords_panel": "Stopwords Management",
            "language_for_stopwords": "Stopwords language",
            "default_stopwords": "Default stopwords (readonly, truncated)",
            "custom_stopwords": "Custom stopwords (one per line)",
            "custom_stopwords_help": "Add manually or via uploaded file below.",
            "upload_stopwords": "Upload stopwords file (.txt UTF-8, one per line)",
            "stopwords_file_loaded": "Stopwords file loaded: {n} entries.",
            "stopwords_file_error": "Stopwords file error: {msg}",
            "clean_options": "Text cleaning options",
            "min_df": "Min term frequency (doc %)",
            "min_df_help": "Drop terms appearing in fewer docs than this percentage.",
            "max_df": "Max document frequency (%)",
            "max_df_help": "Drop overly frequent terms like stopwords.",
            "min_token_length": "Min token length",
            "min_token_length_help": "Filter out very short tokens (noise).",
            "do_stem_lemma": "English stemming/lemmatization",
            "do_stem_lemma_help": "Normalize inflected forms to stems/lemmas.",
            "do_jieba": "Chinese tokenization (jieba)",
            "do_jieba_help": "Chinese texts require tokenization.",
            "ngram": "N-gram",
            "ngram_help": "Include phrases: unigram/bigram/trigram.",
            "run_preprocess": "Run preprocessing",
            "preprocess_running": "Preprocessing…",
            "preprocess_done": "Preprocessing done for {n} texts.",

            "step_model_title": "Step 3: Model & Parameters",
            "step_model_desc": "Run LDA and view/export results.",

            "lda_params": "LDA Parameters",
            "k_mode": "K mode",
            "k_mode_help": "Choose a single K or evaluate a range.",
            "k_single": "Single",
            "k_range": "Range",
            "k_value": "K topics",
            "k_value_help": "Number of topics; too small mixes, too large fragments.",
            "k_min": "K min",
            "k_min_help": "Lower bound when evaluating a range.",
            "k_max": "K max",
            "k_max_help": "Upper bound when evaluating a range.",
            "alpha": "Alpha (prior)",
            "alpha_help": "Sparsity of doc-topic: auto/symmetric/asymmetric.",
            "beta": "Beta / Eta (prior)",
            "beta_help": "Sparsity of topic-word: auto is smarter.",
            "iterations": "Iterations",
            "iterations_help": "More iterations are slower but stabler.",
            "topn": "TopN keywords per topic",
            "topn_help": "How many top keywords to show per topic.",
            "run_lda": "Run LDA",
            "need_preprocess_first": "Please run preprocessing first.",
            "lda_running": "Training & evaluating LDA…",
            "lda_done": "LDA finished with {k} K settings.",

            "download_results": "Export results (zip)",

            "auto_explain": "Auto explain results",
            "explain_section": "Interpretation",

            "help_title": "Help & Instructions",
            "help_markdown": (
                "**How to use**:\n"
                "1. Upload Excel/Word file and select text column.\n"
                "2. Configure stopwords and cleaning options, then run preprocessing.\n"
                "3. Set LDA parameters and run to view charts/tables.\n"
                "4. Export results as a zip (headers follow language).\n"
            ),
        },
    }

    @classmethod
    def set_lang(cls, lang: str) -> None:
        cls.lang = "en" if str(lang).lower().startswith("en") else "zh"


def get_text(key: str) -> str:
    lang = I18N.lang
    return I18N.TEXTS.get(lang, {}).get(key, I18N.TEXTS["en"].get(key, key))
