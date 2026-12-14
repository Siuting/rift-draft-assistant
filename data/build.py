import json, sys
from datetime import datetime, timezone

tiers = {}
cur = None
for line in open('raw_tiers.txt', encoding='utf-8'):
    line = line.strip()
    if not line:
        continue
    if line.startswith('@'):
        t, lane = line[1:].split()
        cur = tiers.setdefault(t, {}).setdefault(lane, [])
        continue
    n, w, p, b = line.split('|')
    cur.append([n, float(w), float(p), float(b)])

counters = {}
key = None
for line in open('raw_counters.txt', encoding='utf-8'):
    line = line.strip()
    if not line:
        continue
    if line.startswith('#'):
        key = line[1:]
        continue
    m = {}
    for part in line.split(','):
        n, v = part.rsplit(':', 1)
        m[n.strip()] = float(v)
    counters[key] = m

data = {
    "patch": "26.24",
    "ddragon": "16.24.1",
    "region": "kr",
    "updated": datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%MZ'),
    "source": "op.gg Ranked Solo/Duo, KR",
    "counterTier": "platinum_plus",
    "seasonEnd": "2027-01-06",
    "notes": [
        ["Akshan", "buff", "More E damage; ultimate applies on-hit", "E 傷害提高；大招可觸發攻擊特效"],
        ["Ivern", "buff", "Better Q scaling and E shield, AP builds favoured", "Q 加成與 E 護盾提升，偏向 AP 出裝"],
        ["Kennen", "buff", "Longer, stronger E attack speed; more R damage", "E 攻速加成更久更強；R 傷害提高"],
        ["Neeko", "buff", "Faster attacks, W adds AD, longer E root", "攻速提高，W 附加 AD，E 定身延長"],
        ["Nocturne", "buff", "More AD, armor and MR per level", "每級 AD、護甲與魔抗成長提高"],
        ["Rumble", "buff", "Stronger ultimate damage", "大招傷害提高"],
        ["Ryze", "buff", "Higher AP ratios on Q and E", "Q 與 E 的 AP 加成提高"],
        ["Vayne", "buff", "Q bonus damage up at every rank", "Q 額外傷害各等級提高"],
        ["Ziggs", "buff", "Mana reworked; more W base damage", "魔力調整；W 基礎傷害提高"],
        ["Briar", "nerf", "Less AD ratio on Q and E", "Q 與 E 的 AD 加成降低"],
        ["Darius", "nerf", "Bleed scales less with bonus AD", "出血傷害的額外 AD 加成降低"],
        ["Ekko", "nerf", "Lower mana growth and passive regen", "魔力成長與被動回血降低"],
        ["Kai'Sa", "nerf", "Lower Q AP scaling and damage caps", "Q 的 AP 加成與單體傷害上限降低"],
        ["Leona", "nerf", "Lower base armor", "基礎護甲降低"],
        ["Shaco", "nerf", "Lower W AP ratios and Backstab poison", "W 的 AP 加成與背刺毒傷降低"],
        ["Wukong", "nerf", "Weaker clone damage, longer R cooldown", "W 分身傷害降低，R 冷卻延長"],
        ["Xayah", "nerf", "Less AD growth per level", "每級 AD 成長降低"],
        ["Iceborn Gauntlet", "buff", "Ability haste 15 to 20", "技能急速由 15 提高至 20"]
    ],
    "tiers": tiers,
    "counters": counters,
}
json.dump(data, open('data.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('brackets', {t: {l: len(v) for l, v in d.items()} for t, d in tiers.items()})
print('counter pages', len(counters))
