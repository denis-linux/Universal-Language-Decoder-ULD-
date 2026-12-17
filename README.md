# Universal Language Decoder (ULD)
Автор идеи: Денис Коновалов. Research prototype / исследовательский прототип.

Цель: выяснить, когда неизвестные структурированные сигналы можно сопоставить с известными понятиями без готового словаря. Не предполагает, что произвольные данные являются языком или реальность искусственна.

- [Исследование и источники](research.md)
- [Архитектура и реализация](implementation.md)
- [CPU baseline](baseline.py)
- [Зависимости](requirements.txt)

Запуск на Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python baseline.py --seed 42
python baseline.py --seed 43 --null
```
Стартовый код не является MUSE или универсальным переводчиком. Исполнение и результаты пока не проверены.

- [HSI/1 — semantic translation extension](https://github.com/denis-linux/AGI/blob/main/SEMANTIC-INTELLIGENCE.md) · [ULD integration](implementation.md#hsi1--known-meanings-and-cross-language-handles). Proposed, not evaluated.
