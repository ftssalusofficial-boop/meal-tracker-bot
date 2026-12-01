"""
2026-12分の月次バッチ記事に使う説明図を、まとめて生成する。
diagram_helpers.py（同梱フォント使用）を使うため、Windows・クラウド（Linux）どちらでも同じ見た目になる。

実行方法:
    pip install matplotlib
    python note_system/scripts/generate_batch_2026_12.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagram_helpers import (
    two_panel_compare, three_panel_compare, bidirectional_pair, timeline, save,
    BLUE, BLUE_BG, ORANGE, ORANGE_BG, GREEN, GREEN_BG,
)

# 1) 巻き肩：胸郭の開きと呼吸の深さ
fig = two_panel_compare(
    "巻き肩と良い姿勢で、胸郭の動きはどう変わるか",
    {"color": BLUE, "bg": BLUE_BG, "heading": "巻き肩", "sub": "（肩が内側に入り胸が縮む）",
     "bar_width": 0.3, "bottom_label": "肋骨が動きにくく呼吸が浅くなりやすい"},
    {"color": ORANGE, "bg": ORANGE_BG, "heading": "肩が開いた姿勢", "sub": "（胸郭が広がる）",
     "bar_width": 1.0, "bottom_label": "横隔膜が動きやすく呼吸が深く入りやすい"},
)
save(fig, "makigata_mechanism_diagram.png")

# 2) 集中力低下：3タイプ比較
fig = three_panel_compare(
    "集中力が続かない、3つのタイプ",
    [
        {"color": BLUE, "bg": BLUE_BG, "tag": "タイプ1", "heading": "興奮しすぎ型", "desc": "焦りが先に立ち\n頭に力が入って空回りする"},
        {"color": GREEN, "bg": GREEN_BG, "tag": "タイプ2", "heading": "午後失速型", "desc": "午前は動けるが\n午後に一気に落ちる"},
        {"color": ORANGE, "bg": ORANGE_BG, "tag": "タイプ3", "heading": "切り替え下手型", "desc": "休憩しても\n頭が休まらない"},
    ],
)
save(fig, "shuchuryoku_type_diagram.png")

# 3) PMS・生理不順：黄体期と卵胞期の自律神経の揺らぎ
fig = two_panel_compare(
    "月経周期で、自律神経の揺らぎやすさはどう変わるか",
    {"color": ORANGE, "bg": ORANGE_BG, "heading": "黄体期（排卵後〜月経前）", "sub": "（ホルモンの変動が大きい）",
     "bar_width": 1.0, "bottom_label": "自律神経が揺らぎやすい"},
    {"color": BLUE, "bg": BLUE_BG, "heading": "卵胞期（月経後〜排卵前）", "sub": "（ホルモンが比較的安定）",
     "bar_width": 0.3, "bottom_label": "自律神経も安定しやすい"},
)
save(fig, "pms_episode_diagram.png")

# 4) ダイエット停滞：追い込み方の違い
fig = two_panel_compare(
    "停滞期に、体をどう扱うかで回復のしかたが変わる",
    {"color": BLUE, "bg": BLUE_BG, "heading": "さらに食事を減らす", "sub": "（交感神経の緊張が続く）",
     "bar_width": 0.3, "bottom_label": "体が省エネモードから抜けにくい"},
    {"color": ORANGE, "bg": ORANGE_BG, "heading": "休む期間を設ける", "sub": "（自律神経を整える）",
     "bar_width": 1.0, "bottom_label": "次の減量に向けて体勢を整えやすい"},
)
save(fig, "diet_teitai_diagram.png")

# 5) 冷え×トレーニング：運動習慣の違い
fig = two_panel_compare(
    "運動習慣の違いで、冷えの自覚症状はどう変わるか",
    {"color": BLUE, "bg": BLUE_BG, "heading": "運動不足の状態", "sub": "（血流を動かす機会が少ない）",
     "bar_width": 0.3, "bottom_label": "手足の冷えを強く感じやすい"},
    {"color": ORANGE, "bg": ORANGE_BG, "heading": "軽い運動を継続", "sub": "（筋肉を使い血流を促す）",
     "bar_width": 1.0, "bottom_label": "冷えの自覚症状が和らぎやすい"},
)
save(fig, "hie_training_diagram.png")

# 6) むくみQ&A：交感神経と副交感神経での血流の違い
fig = two_panel_compare(
    "自律神経の状態で、血流とむくみやすさはどう変わるか",
    {"color": BLUE, "bg": BLUE_BG, "heading": "交感神経が優位", "sub": "（緊張・ストレス状態）",
     "bar_width": 0.3, "bottom_label": "血管が収縮し血流が滞りやすい"},
    {"color": ORANGE, "bg": ORANGE_BG, "heading": "副交感神経が優位", "sub": "（リラックス状態）",
     "bar_width": 1.0, "bottom_label": "血管が開き血流が保たれやすい"},
)
save(fig, "mukumi_qa_diagram.png")

print("batch 2026-12 diagrams generated")
