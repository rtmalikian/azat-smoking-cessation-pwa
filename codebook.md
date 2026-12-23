# Codebook: commit coding for Azat (rtmalikian/azat-smokefree)

**Paper:** Week 5, Azat single-case design report (Round 2 revision)
**Coder:** Raphael T. Malikian (author of the commits and of the paper; single-author coding)
**Date coded:** 11 November 2026 (Round 2; replaces the Round 1 coding, which had no written codebook)
**Material coded:** All 10 commits to rtmalikian/azat-smokefree, 13 October 2026, fetched via the GitHub REST API (commits_azat.json in this folder). Commit messages quoted verbatim below.

## Rule (one deterministic rule, applied uniformly)

**Primary code: the first clause of the commit message.** The first clause is the text before the first semicolon, or the whole message where there is no semicolon. The conventional-commit prefix (docs, feat, a11y, fix, about, eggs) is part of the first clause and does not override it: a message whose first clause names a content change is coded Content even if a later clause names a cache bump.

**Secondary code: a second engineering change named after a semicolon in the same message is recorded as "also touched".** It does not change the primary code and does not add to the primary theme counts.

**Cache-bump count: reported separately from theme counts.** A commit counts as a cache bump when its message names a service-worker cache version (v2, v3, v4, v5). The cache-bump count is not a theme count and is never added to one.

**Theme counts sum to 10** (one primary code per commit). Counts of commits that "touched" a layer may sum above 10 and are always labelled as touches, not themes.

## Themes

| Code | Meaning |
|---|---|
| Docs | Documentation only (README, roadmap text) |
| Build | First construction of the app itself |
| Accessibility | Assistive-technology or accessibility change |
| Content | App content, copy, lore, about pages, triggers |
| Service worker | Service-worker or offline/update change as the first clause |

## Coded list

| # | Time (UTC) | Commit message (first clause in bold) | Primary code | Also touched |
|---:|---|---|---|---|
| 1 | 03:29 | **docs: trilingual README (EN/HAY/RU)** | Docs | |
| 2 | 03:30 | **feat: Azat quit-smoking PWA, trilingual, SOS, trophies, reminders** | Build | |
| 3 | 03:37 | **a11y: expose radio/checkbox cards to assistive tech (roles, keyboard, aria-checked)** | Accessibility | |
| 4 | 03:41 | **docs: roadmap section linking 7 contributor-opportunity issues** | Docs | |
| 5 | 03:52 | **feat: 12 Armenian-lore easter eggs, hidden trophies, legends codex** | Content | |
| 6 | 09:46 | **feat: about-the-maker page with Raphael's story (trilingual)** | Content | |
| 7 | 09:51 | **fix: bump SW cache to v2 and precache eggs.js so phones get updates** | Service worker | |
| 8 | 09:55 | **about: dad's full story, quit smoking years before heart attack, quit drinking, lifestyle/diet**; SW cache v3 | Content | Service worker |
| 9 | 09:58 | **eggs: move triggers off artwork to dedicated tap spots**; app self-updates on new releases (SW v4) | Content | Service worker |
| 10 | 10:00 | **eggs: explorer egg for visiting all sections (Anania Shirakatsi lore)**; SW v5 | Content | Service worker |

## Counts

- **Primary theme counts (sum to 10):** Docs 2, Build 1, Accessibility 1, Content 5, Service worker 1.
- **Mixed commits (content plus service worker in one message):** 3 (commits 8, 9, 10). This corrects the Round 1 text, which said four; commit 7 is service-worker only.
- **Cache bumps:** 4 commits (7, 8, 9, 10) bumped the cache version (v2, v3, v4, v5). Reported separately from theme counts.
- **Commits that touched the service worker in any clause:** 4 (7, 8, 9, 10).

## What changed from Round 1 and why

Round 1 coded by "engineering change" with no written rule. That rule was applied inconsistently: commits 8 and 9 (content plus cache bump) were coded Service worker while commit 10 (content plus cache bump) was coded Content, and the text then said both "content 3, service worker 3" in Table 2 and "content 4 and service worker 3" in section 3.2, double-counting commit 10. The first-clause rule removes the judgement call: commits 8, 9 and 10 all start with a content clause, so all three are Content, and the cache work they also did is kept visible in the "also touched" column and in the separate cache-bump count. The substantive finding is unchanged (four commits chased one cache failure in nine minutes); only the theme counts change.

## Limitations

- Single-author coding: the coder is the author of the commits. No second coder exists and none was added, because no second person with access to the author's intent was available. Theme counts should be read as the author's own classification of his own messages, not as an independent judgement.
- Commit messages are post-hoc self-report. The code describes what the messages say the commits did, not what the author was thinking while writing the code before the first commit.
- The rule classifies messages, not diffs. A commit whose message understates its diff would be misclassified; the diffs were not re-coded.
