"""Create a Traditional Chinese HW3 summary image from saved scan results."""
from pathlib import Path
import json
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.font_manager import FontProperties

root = Path(__file__).resolve().parents[1]
evidence = root / 'evidence'
font = FontProperties(fname='/Library/Fonts/Arial Unicode.ttf')


def data(path):
    return json.loads((evidence / path).read_text())


def zap_alert_count(path):
    return sum(a.get('riskdesc', '').split(' ')[0] != 'Informational'
               for site in data(path).get('site', []) for a in site.get('alerts', []))


def audit_count(path):
    return data(path)['metadata']['vulnerabilities']['total']


all_before = audit_count('scan-before/PL-016_npm-audit.json')
all_after = audit_count('scan-after/PL-036_npm-audit.json')
prod_before = audit_count('scan-before/PL-018_npm-audit-prod.json')
prod_after = audit_count('scan-after/PL-037_npm-audit-prod.json')
zap_before = zap_alert_count('scan-before/PL-013_zap-passive.json')
zap_prod = zap_alert_count('verification/PL-041_zap-production.json')

fig = plt.figure(figsize=(16, 9), dpi=160, facecolor='#f4f7fb')
ax = fig.add_axes([0, 0, 1, 1])
ax.set_axis_off()


def box(x, y, w, h, color='white', edge='none', radius=0.025):
    patch = FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0.006,rounding_size={radius}',
                           transform=fig.transFigure, facecolor=color, edgecolor=edge, linewidth=1.5)
    fig.patches.append(patch)


def label(x, y, value, size=17, color='#12263f', weight='normal', ha='left'):
    fig.text(x, y, value, fontsize=size, color=color, fontproperties=font,
             fontweight=weight, ha=ha, va='center')

label(0.055, 0.91, 'HW3｜台灣氣象網站資安改善摘要', 29, '#10233e', 'bold')
label(0.055, 0.855, '僅限本機 localhost:3001  ·  2026 年 12 月 15 日  ·  ZAP 被動掃描／Semgrep／npm audit', 15, '#52677f')

metrics = [
    (0.055, '套件公告（全量）', f'{all_before} → {all_after}', 'npm audit'),
    (0.365, '執行階段公告', f'{prod_before} → {prod_after}', 'npm audit --omit=dev'),
    (0.675, '原始標頭告警', f'{zap_before} 類已消失', 'ZAP 同條件重掃'),
]
for x, title, value, note in metrics:
    box(x, 0.59, 0.27, 0.20)
    label(x + 0.025, 0.738, title, 17, '#425b77')
    label(x + 0.025, 0.664, value, 29, '#087f65', 'bold')
    label(x + 0.025, 0.615, note, 12, '#61758d')

box(0.055, 0.25, 0.54, 0.28)
label(0.085, 0.477, '已完成的修補與驗證', 21, '#10233e', 'bold')
for i, line in enumerate([
    '加入 CSP、防嵌入與 nosniff；移除 X-Powered-By',
    'Next.js 16.3.5 → 16.5.1，更新受公告影響的依賴',
    '測試 8/8、lint、型別、建置通過；GIS 正常顯示',
]):
    label(0.088, 0.414 - i * 0.063, '•  ' + line, 16, '#24435f')

box(0.625, 0.25, 0.32, 0.28, '#fff5e8')
label(0.655, 0.477, '仍需處理', 21, '#8c5108', 'bold')
label(0.655, 0.405, f'正式模式仍有 {zap_prod} 類 CSP 告警', 18, '#9b5a0a', 'bold')
label(0.655, 0.349, 'script/style unsafe-inline', 15, '#9b5a0a')
label(0.655, 0.293, 'CSP 屬部分改善，未宣稱全面修復', 13, '#8c5108')

label(0.055, 0.13, '掃描器告警與套件公告不等於已證實可利用漏洞；未掃描任何外部站台。', 14, '#50657d')
label(0.055, 0.085, '數據來源：HW3 原始 ZAP／npm JSON、測試 logs；完整指令與限制見正式報告。', 12, '#6d7f94')

out = root / 'submission' / 'HW3_作業區說明圖.png'
fig.savefig(out, dpi=160, facecolor=fig.get_facecolor())
print(out)
