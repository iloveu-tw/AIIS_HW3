"""Render the observed HW3 before/after counts from saved scan JSON."""
from pathlib import Path
import json
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidence"


def zap_count(path):
    report = json.loads(path.read_text())
    return sum(
        alert.get("riskdesc", "").split(" ")[0] != "Informational"
        for site in report.get("site", [])
        for alert in site.get("alerts", [])
    )


def audit_count(path):
    return json.loads(path.read_text())["metadata"]["vulnerabilities"]["total"]


zap = [
    zap_count(EVIDENCE / "scan-before/PL-013_zap-passive.json"),
    zap_count(EVIDENCE / "scan-after/PL-028_zap-passive.json"),
    zap_count(EVIDENCE / "verification/PL-041_zap-production.json"),
]
audit = [
    audit_count(EVIDENCE / "scan-before/PL-016_npm-audit.json"),
    audit_count(EVIDENCE / "scan-after/PL-036_npm-audit.json"),
]

fig = plt.figure(figsize=(14, 7.875), facecolor="#f7f9fc")
fig.suptitle("Taiwan Weather Site | Security Before & After", x=0.05, y=0.95,
             ha="left", fontsize=22, fontweight="bold", color="#10213a")
fig.text(0.05, 0.90, "Local target: 127.0.0.1:3001  |  15 Dec 2026  |  Two read-only GET routes",
         color="#52647b", fontsize=11)

left = fig.add_axes([0.05, 0.17, 0.50, 0.64])
left.set_axis_off()
rows = [
    ("Content Security Policy", "Absent", "Present; inline remains"),
    ("Anti-framing", "Absent", "DENY + frame-ancestors"),
    ("MIME sniffing protection", "Absent", "nosniff"),
    ("X-Powered-By", "Next.js exposed", "Removed"),
]
left.text(0, 0.88, "CONTROL", weight="bold", color="#52647b")
left.text(0.48, 0.88, "BEFORE", weight="bold", color="#a83535")
left.text(0.69, 0.88, "AFTER", weight="bold", color="#177450")
for i, (name, before, after) in enumerate(rows):
    y = 0.72 - i * 0.18
    left.axhspan(y - 0.06, y + 0.09, color="#ffffff" if i % 2 == 0 else "#edf2f8")
    left.text(0, y, name, fontsize=10.5, va="center", color="#10213a")
    left.text(0.48, y, before, fontsize=10, va="center", color="#a83535")
    left.text(0.69, y, after, fontsize=10, va="center", color="#177450")

right = fig.add_axes([0.62, 0.26, 0.33, 0.50])
labels = ["ZAP dev before", "ZAP dev after", "ZAP production", "npm all before", "npm all after"]
values = [*zap, *audit]
colors = ["#c64b4b", "#d99133", "#d9aa59", "#c64b4b", "#27875d"]
right.barh(labels[::-1], values[::-1], color=colors[::-1], height=0.62)
right.set_xlim(0, max(values) + 3)
right.set_title("Tool alerts / advisories", fontsize=16, fontweight="bold", color="#10213a", loc="left", pad=18)
right.spines[["top", "right", "left"]].set_visible(False)
right.tick_params(axis="y", length=0)
right.grid(axis="x", color="#dce4ee")
right.set_axisbelow(True)
for y, value in enumerate(values[::-1]):
    right.text(value + 0.2, y, str(value), va="center", color="#10213a", weight="bold")

fig.text(0.05, 0.075,
         "ZAP after: original missing-header alerts cleared; CSP unsafe-inline remains. "
         "Dev mode also requires unsafe-eval. Counts are tool findings, not proven exploits.",
         color="#52647b", fontsize=10)
output = EVIDENCE / "visual-comparison"
output.mkdir(exist_ok=True)
fig.savefig(output / "security-before-after.svg", facecolor=fig.get_facecolor())
fig.savefig(output / "security-before-after.png", dpi=160, facecolor=fig.get_facecolor())
print(f"ZAP before/dev-after/production: {zap}; npm before/after: {audit}")
print(f"Saved {output / 'security-before-after.svg'} and PNG")
