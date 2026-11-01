"""
2026-11分の月次バッチ記事に使う説明図を、まとめて生成する。
diagram_helpers.py（同梱フォント使用）を使うため、Windows・クラウド（Linux）どちらでも同じ見た目になる。

実行方法:
    pip install matplotlib
    python note_system/scripts/generate_batch_2026_11.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagram_helpers import (
    two_panel_compare, three_panel_compare, bidirectional_pair, timeline, save,
    BLUE, BLUE_BG, ORANGE, ORANGE_BG, GREEN, GREEN_BG,
)

# 1) 胃腸の不調：3タイプ比較
fig = three_panel_compare(
    "胃腸の不調、3つのタイプ",
    [
        {"color": BLUE, "bg": BLUE_BG, "tag": "タイプ1", "heading": "緊張型", "desc": "食欲不振・胃の張り\n交感神経が優位"},
        {"color": GREEN, "bg": GREEN_BG, "tag": "タイプ2", "heading": "切り替わり型", "desc": "便秘と下痢を\n繰り返す"},
        {"color": ORANGE, "bg": ORANGE_BG, "tag": "タイプ3", "heading": "過敏型", "desc": "緊張する場面で\n急にお腹が痛くなる"},
    ],
)
save(fig, "ichou_type_diagram.png")

# 2) イライラ：ストレスからイライラが続くまでの流れ（タイムライン）
fig = timeline(
    "ストレスからイライラが続きやすくなるまでの体の流れ",
    [(1.0, "ストレスを\n感じる"), (3.0, "交感神経が興奮\nアドレナリン"), (5.0, "コルチゾール\n分泌"),
     (7.0, "緊張が\n抜けきらない"), (9.0, "些細な刺激にも\n反応しやすくなる")],
    footer="一度スイッチが入ると、刺激が無くなった後も緊張状態が残りやすいのがポイントです。",
)
save(fig, "iraira_mechanism_diagram.png")

# 3) 更年期：放置 vs 早めのケア
fig = two_panel_compare(
    "更年期の不調、そのままにするか早めにケアするか",
    {"color": BLUE, "bg": BLUE_BG, "heading": "そのまま我慢", "sub": "（緊張が抜けないまま過ごす）",
     "bar_width": 0.25, "bottom_label": "こり・不調が蓄積しやすい"},
    {"color": ORANGE, "bg": ORANGE_BG, "heading": "自律神経の視点でケア", "sub": "（緩める時間を増やす）",
     "bar_width": 1.0, "bottom_label": "こり・不調が軽くなりやすい"},
)
save(fig, "konenki_episode_diagram.png")

# 4) 呼吸×トレーニング：追い込み方の違い
fig = two_panel_compare(
    "トレーニング中、呼吸をどう扱うか",
    {"color": BLUE, "bg": BLUE_BG, "heading": "呼吸を止めて追い込む", "sub": "（浅く速い呼吸のまま）",
     "bar_width": 0.3, "bottom_label": "交感神経が入りっぱなしになりやすい"},
    {"color": ORANGE, "bg": ORANGE_BG, "heading": "呼吸を意識して追い込む", "sub": "（吐く息を長く保つ）",
     "bar_width": 1.0, "bottom_label": "トレーニング後の切り替えがスムーズになりやすい"},
)
save(fig, "kokyu_training_diagram.png")

# 5) 運動疲労Q&A：疲労の2パターン
fig = two_panel_compare(
    "疲労が抜けない人によくある2つのパターン",
    {"color": BLUE, "bg": BLUE_BG, "heading": "興奮型の疲労", "sub": "（交感神経が高いまま）",
     "bar_width": 0.3, "bottom_label": "寝ても休まった感じがしない"},
    {"color": ORANGE, "bg": ORANGE_BG, "heading": "回復できている状態", "sub": "（夜は副交感神経に切り替わる）",
     "bar_width": 1.0, "bottom_label": "眠りの質も上がりやすい"},
)
save(fig, "undou_qa_diagram.png")

# 6) 猫背：胸郭と呼吸の深さ
fig = two_panel_compare(
    "猫背と良い姿勢で、呼吸の深さはどう変わるか",
    {"color": BLUE, "bg": BLUE_BG, "heading": "猫背", "sub": "（胸がすぼまっている）",
     "bar_width": 0.3, "bottom_label": "横隔膜が動きにくく呼吸が浅くなりやすい"},
    {"color": ORANGE, "bg": ORANGE_BG, "heading": "良い姿勢", "sub": "（胸が開いている）",
     "bar_width": 1.0, "bottom_label": "横隔膜が動きやすく呼吸が深く入りやすい"},
)
save(fig, "nekoze_jiten_diagram.png")

print("batch 2026-11 diagrams generated")
