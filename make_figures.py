import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import datetime

OUT = '/home/hatch/workspace/publications/weekly-series/week5-azat-smoking-cessation-pwa/figures'
plt.rcParams.update({'font.size': 11, 'axes.titlesize': 12})

# ---- Figure 1: commit timeline, 13 Oct 2026 ----
# (time UTC, short label, theme); y = commit order so no two labels share a row
commits = [
    ("03:29", "Trilingual README", "Docs"),
    ("03:30", "Initial PWA build", "Build"),
    ("03:37", "Accessibility cards", "Accessibility"),
    ("03:41", "Roadmap (7 issues)", "Docs"),
    ("03:52", "12 lore eggs", "Content"),
    ("09:46", "About-the-maker page", "Content"),
    ("09:51", "SW cache v2", "Service worker"),
    ("09:55", "Family story + SW v3", "Content"),
    ("09:58", "Egg tap spots + SW v4", "Content"),
    ("10:00", "Explorer egg + SW v5", "Content"),
]
colors = {"Docs": "#5b7fa6", "Build": "#2e7d32", "Accessibility": "#8e44ad",
          "Content": "#e67e22", "Service worker": "#c0392b"}
times = [datetime.datetime(2026, 10, 13, int(t[:2]), int(t[3:])) for t, _, _ in commits]
fig, ax = plt.subplots(figsize=(8.2, 5.0))
import matplotlib.patches as mpatches
for i, (t, lab, th) in enumerate(commits):
    ax.scatter(times[i], i + 1, s=90, color=colors[th], zorder=3, edgecolors='white')
    if i < 5:
        ax.annotate(f"{t}  {lab}", (times[i], i + 1), textcoords="offset points",
                    xytext=(10, 0), va='center', fontsize=10)
    else:
        ax.annotate(f"{lab}  {t}", (times[i], i + 1), textcoords="offset points",
                    xytext=(-10, 0), va='center', ha='right', fontsize=10)
ax.legend(handles=[mpatches.Patch(color=colors[k], label=k) for k in
                   ["Docs", "Build", "Accessibility", "Content", "Service worker"]],
          loc='upper left', fontsize=9.5, title='Primary theme (first clause of message)')
ax.set_yticks(range(1, 11))
ax.set_yticklabels([f"Commit {i}" for i in range(1, 11)])
ax.set_ylim(0.3, 10.7)
ax.set_xlim(datetime.datetime(2026, 10, 13, 3, 20), datetime.datetime(2026, 10, 13, 10, 15))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
ax.set_xlabel('Time (UTC), 13 October 2026')
ax.set_title('Azat build day: 10 commits, 13 October 2026 (n = 10)')
ax.grid(axis='x', alpha=0.3)
fig.tight_layout()
fig.savefig(f'{OUT}/Figure-1.png', dpi=200)
plt.close()

# ---- Figure 2: codebase composition by file size ----
files = [
    ('js/data.js', 43529, 'JavaScript'),
    ('js/app.js', 43341, 'JavaScript'),
    ('js/i18n.js', 41515, 'JavaScript'),
    ('js/eggs.js', 22297, 'JavaScript'),
    ('css/style.css', 10584, 'Stylesheet'),
    ('icons/icon-512.png', 9257, 'Icons'),
    ('README.md', 6740, 'Documentation'),
    ('README.hy.md', 6135, 'Documentation'),
    ('README.ru.md', 5945, 'Documentation'),
    ('js/notify.js', 5333, 'JavaScript'),
    ('icons/icon-192.png', 3173, 'Icons'),
    ('index.html', 2841, 'Markup'),
    ('sw.js', 2713, 'JavaScript'),
    ('icons/icon.svg', 742, 'Icons'),
    ('manifest.webmanifest', 675, 'Markup'),
]
layer_colors = {'JavaScript': '#2e7d32', 'Documentation': '#5b7fa6',
                'Icons': '#e67e22', 'Stylesheet': '#8e44ad', 'Markup': '#7f8c8d'}
labels = [f for f, _, _ in files]
sizes = [s for _, s, _ in files]
cols = [layer_colors[l] for _, _, l in files]
fig, ax = plt.subplots(figsize=(8.2, 5.6))
y = range(len(files))
ax.barh(list(y), sizes, color=cols)
for i, v in enumerate(sizes):
    ax.text(v + 700, i, f'{v:,}', va='center', fontsize=9.5)
ax.set_yticks(list(y))
ax.set_yticklabels(labels)
ax.invert_yaxis()
ax.set_xlabel('File size (bytes)')
ax.set_title('Azat codebase by file size, 13 October 2026 (total 204,820 bytes)')
import matplotlib.patches as mpatches
ax.legend(handles=[mpatches.Patch(color=c, label=l) for l, c in layer_colors.items()],
          loc='lower right', fontsize=9.5)
ax.set_xlim(0, 52000)
fig.tight_layout()
fig.savefig(f'{OUT}/Figure-2.png', dpi=200)
plt.close()

# ---- Figure 3: the 7 roadmap issues by theme ----
groups = [
    ('Platform /\ninfrastructure', 2, '#1, #4'),
    ('Behavioural\nsupport', 2, '#2, #6'),
    ('Social', 1, '#3'),
    ('Clinical\nlinkage', 1, '#5'),
    ('Population-\nspecific', 1, '#7'),
]
fig, ax = plt.subplots(figsize=(8.2, 4.6))
xs = [g[0] for g in groups]
vals = [g[1] for g in groups]
bars = ax.bar(xs, vals, color=['#2e7d32', '#5b7fa6', '#e67e22', '#c0392b', '#8e44ad'])
for i, v in enumerate(vals):
    ax.text(i, v + 0.08, str(v), ha='center', fontsize=12)
    ax.text(i, -0.38, groups[i][2], ha='center', va='top', fontsize=10)
ax.set_ylim(0, 2.6)
ax.set_yticks([0, 1, 2])
ax.set_ylabel('Open roadmap issues')
ax.set_title('Azat roadmap: 7 open contributor-opportunity issues by theme, 11 November 2026')
fig.tight_layout()
fig.savefig(f'{OUT}/Figure-3.png', dpi=200)
plt.close()
print('figures done')
