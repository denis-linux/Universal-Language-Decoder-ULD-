# Implementation protocol / Реализация
```mermaid
flowchart TD
 A[Corpus A and B] --> B[Segmentation]
 B --> C[Context statistics and embeddings]
 C --> D[Alignment candidates]
 D --> E[Independent grounding and held-out evaluation]
 E --> F{Evidence sufficient?}
 F -->|Yes| G[Dictionary and translation with confidence]
 F -->|No| H[Abstain or collect anchors]
```
Input: отдельные корпуса UTF-8/JSONL, seed, конфиг, необязательные якоря. Output: словарь кандидатов, оценки, альтернативы, unknown, метрики, время/RAM. Ground truth отдельно от обучения.
1. CPU smoke: два независимых выборочных корпуса из общей скрытой марковской модели; случайная перестановка символов, скрытый ключ. Сортированные профили переходов инвариантны к переименованию; Hungarian assignment. Сравнить с random и независимой структурой null.
2. Усложнение: разный размер корпусов, шум, неодинаковые переходы, симметрии, неизвестные токены. Не подбирать параметры на тесте.
3. MUSE: обучить fastText/word2vec отдельно на корпусах, экспортировать .vec, проверить upstream README и совместимость зависимостей (репозиторий архивирован). Изолированное окружение. Сравнить с VecMap (https://github.com/artetxem/vecmap), supervised anchors и frequency baseline.
4. Независимые естественные корпуса: лицензированные монолингвальные тексты; словарь только для оценки; split по документам. Precision@1/5, coverage, seed variance, время/RSS.
5. Перевод предложений: UnsupervisedMT/XLM, отдельный параллельный тест; BLEU/chrF и проверка смысла человеком.
6. Сигналы: сегментация, синхронизация с объективными состояниями, экспериментальные вмешательства, held-out prediction. Без привязки выводить структуру, не перевод.

Предварительная цель: accuracy выше случайного уровня 1/V на серии >=20 seeds, доверительные интервалы и сравнение с null. При симметрии оценивать классы эквивалентности. Успех синтетики не доказывает перевод реальных сигналов. Проверять утечки, лицензии, воспроизводимость.
Python, NumPy, SciPy для baseline; CPU достаточно. Для нейронных методов отдельно проверить PyTorch/fastText, CUDA при необходимости. Логировать версии, seed, параметры, хеши данных. Статус: план и стартовый код, не измерено.

## HSI/1 — known meanings and cross-language handles
Research extension, not implemented. After grounding, map Russian/English paraphrases to versioned semantic concepts with original sources, exact slots, negation, modality and uncertainty. Compare sentence embedding alignment (SONAR candidate), structured propositions and ordinary translation; test held-out languages, ambiguities, unknown meanings and mismatched dictionaries. A two-word label is a reference, not a universal decipherment key. Preserve the existing unknown-language baseline and abstention. See [canonical HSI/1](https://github.com/denis-linux/AGI/blob/main/SEMANTIC-INTELLIGENCE.md).
