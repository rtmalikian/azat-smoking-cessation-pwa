# 📄 Download the full article — PDF

[![Download PDF](https://img.shields.io/badge/Download-PDF-red?style=for-the-badge)](https://github.com/rtmalikian/azat-smoking-cessation-pwa/raw/main/week5-azat-smoking-cessation-pwa.pdf)

**[Click here to download the PDF](https://github.com/rtmalikian/azat-smoking-cessation-pwa/raw/main/week5-azat-smoking-cessation-pwa.pdf)**

One click, no sign-up, no paywall.

# Azat: Building a Shame-Free Smoking-Cessation Progressive Web App for Armenia: A Single-Case Design Report

Raphael T. Malikian, MBBS BSc (Hons), Independent Researcher, Palmdale, California, USA. Email: rtmalikian@gmail.com. ORCID: [0009-0008-4326-4205](https://orcid.org/0009-0008-4326-4205). GitHub: github.com/rtmalikian.

Article page: https://rtmalikian.github.io/azat-smoking-cessation-pwa/

Zenodo preprint, published 23 December 2026 (version 1). Version DOI: [10.5281/zenodo.25578000](https://doi.org/10.5281/zenodo.25578000). All-versions DOI: [10.5281/zenodo.25577999](https://doi.org/10.5281/zenodo.25577999). Record: https://zenodo.org/records/25578000. Licence: CC BY 4.0.

## Summary

Introduction. In Armenia 24.3% of adults smoke, 51.7% of men, and tobacco kills more than 5,500 people a year. Most anti-smoking messages threaten or shame; a 2026 meta-analysis of 33 studies found forceful language raises reactance. Methods. This single-case design report describes Azat, a free, trilingual, offline-first smoking-cessation app for Armenia. The empirical base is the public GitHub record: 10 commits, the file tree, and 7 open issues. Features were counted from the source code, and every evidence claim was checked against its source. Results. Created 13 October 2026; 10 commits landed that day across 15 files and 204,820 bytes, spanning about 6 hours 31 minutes. Four of the 10 commits bumped the service-worker cache version. The app carries a quit-plan wizard, SOS tools, 8 triggers, 18 visible trophies and 13 hidden lore trophies (12 lore eggs plus 1 explorer egg). Two corrections: the reactance meta-analysis covers 33 studies, not 53, and the Cochrane review behind text messaging (risk ratio 1.54) found no effect for smartphone apps. Conclusions. Azat is a design report, not an effectiveness study. No user has been studied and no quit rate has been measured. Its design choices map to real effect sizes, but the ingredients have evidence; the assembled app has none. The same review found no effect for smartphone apps (risk ratio 1.00, 95% CI 0.66 to 1.52; 5 studies, 3,079 participants, very low certainty). The cache failure is an observation from one build, found in the author's own use, not a general rule. ---

## Key numbers

- Author GitHub record at extraction, 11 November 2026: 238 pull requests; Azat subset 0 pull requests.
- 10 commits in one day, 15 files, 204,820 bytes; 4 of 10 commits bumped the service-worker cache version.
- App repository: https://github.com/rtmalikian/azat-smokefree. Live app: https://rtmalikian.github.io/azat-smokefree/.
- Manuscript: 31 pages, 32 references, 6 tables, 3 figures.

## Files in this repo

- week5-azat-smoking-cessation-pwa.pdf
- week5-azat-smoking-cessation-pwa.md
- week5_commit_dataset.csv
- codebook.md
- feature-inventory.md
- literature-extraction-sheet.md
- extraction-summary.md
- make_figures.py
- figures/Figure-1.png
- figures/Figure-2.png
- figures/Figure-3.png
- LICENSE
- CITATION.cff
- README.md
- index.html

## Citation

Malikian RT. Azat: Building a Shame-Free Smoking-Cessation Progressive Web App for Armenia: A Single-Case Design Report. 2026. Preprint. Zenodo. Version DOI: 10.5281/zenodo.25578000. All-versions DOI: 10.5281/zenodo.25577999.

## Licence

CC BY 4.0. The licence covers the author's manuscript, extraction and tabulation, not the underlying GitHub content, which remains under its own licences.

---

## Full article text

# Azat: Building a Shame-Free Smoking-Cessation Progressive Web App for Armenia: A Single-Case Design Report

**Running head:** AZAT: A SMOKING-CESSATION PWA FOR ARMENIA

**Author:** Raphael T. Malikian, MBBS BSc (Hons)

**Affiliation:** Independent Researcher, Palmdale, California, USA

**Corresponding author:** Raphael T. Malikian. Email: rtmalikian@gmail.com. GitHub: github.com/rtmalikian

**ORCID:** 0009-0008-4326-4205

**Article type:** Single-case design report

**Keywords:** smoking cessation; progressive web app; Armenia; psychological reactance; implementation intentions; gamification; single-case design

**Author background, in brief.** The author trained in medicine in the United Kingdom and completed family medicine residency training in the United States. He later bootstrapped a direct primary care clinic and ran it as chief executive. He now builds clinical artificial intelligence tools and contributes code to open-source health and AI projects. This paper covers a different layer of his work: a small, free, trilingual quit-smoking app built for Armenia, and what its design owes to the published evidence.

---

## Abstract

**Introduction.** In Armenia 24.3% of adults smoke, 51.7% of men, and tobacco kills more than 5,500 people a year. Most anti-smoking messages threaten or shame; a 2026 meta-analysis of 33 studies found forceful language raises reactance.

**Methods.** This single-case design report describes Azat, a free, trilingual, offline-first smoking-cessation app for Armenia. The empirical base is the public GitHub record: 10 commits, the file tree, and 7 open issues. Features were counted from the source code, and every evidence claim was checked against its source.

**Results.** Created 13 October 2026; 10 commits landed that day across 15 files and 204,820 bytes, spanning about 6 hours 31 minutes. Four of the 10 commits bumped the service-worker cache version. The app carries a quit-plan wizard, SOS tools, 8 triggers, 18 visible trophies and 13 hidden lore trophies (12 lore eggs plus 1 explorer egg). Two corrections: the reactance meta-analysis covers 33 studies, not 53, and the Cochrane review behind text messaging (risk ratio 1.54) found no effect for smartphone apps.

**Conclusions.** Azat is a design report, not an effectiveness study. No user has been studied and no quit rate has been measured. Its design choices map to real effect sizes, but the ingredients have evidence; the assembled app has none. The same review found no effect for smartphone apps (risk ratio 1.00, 95% CI 0.66 to 1.52; 5 studies, 3,079 participants, very low certainty). The cache failure is an observation from one build, found in the author's own use, not a general rule.

---

## 1. Introduction

Armenia has a smoking problem shaped like a cliff. The World Health Organization's 2025 trends report puts current tobacco smoking among Armenian adults aged 15 and older at 24.3% in 2024 [1]. The average hides the split: 51.7% of men smoke, against 1.9% of women [1]. One man in two. The United Nations investment case for tobacco control in Armenia, published in November 2021, puts the toll at more than 5,500 deaths a year, close to 20% of all deaths in the country, and an economic cost of AMD 273.1 billion a year, equivalent to 4.2% of GDP in 2017 [2]. The same report notes that 52% of those deaths fall on people under 70. The burden is heavy, male, and early.

The usual response to numbers like these is a warning. Armenia has run its share of them, and the record gives reason to doubt the method. Reactance theory, stated by Brehm in 1966, predicts that a message felt as a threat to freedom produces motivation to restore that freedom, often by doing the threatened thing [3]. The prediction has held up. Li and Shi, in a 2026 meta-analysis of 28 articles and 33 studies with 146 effect sizes, found that high freedom-threatening language raised anger (k = 28, r = .21), negative cognitions (k = 25, r = .17), and overall psychological reactance (k = 53 effect sizes, r = .20) compared with lower-threat language [4]. In O'Keefe and Jensen's meta-analysis of 93 disease-prevention studies, gain-framed messages, which stress what a person gains, were more persuasive than loss-framed messages overall, by a small margin (r = .03, 0.09% of variance) [5]. That overall advantage appears attributable to messages advocating dental hygiene behaviours, and the review found no significant gain-loss difference for other preventive actions; for smoking specifically (12 studies), the mean effect was r = .02 (95% CI -.053 to .092), an interval crossing zero. Gain framing therefore cannot carry a design decision on its own, and no smoking-specific advantage is established; it is one ingredient, not a quit method. Fear without a path to act backfires, but the fear-appeal evidence cuts both ways: Witte and Allen's meta-analysis found that strong fear appeals paired with high-efficacy messages produced the greatest behaviour change, while strong fear appeals paired with low-efficacy messages produced the greatest defensive responses [6]. Azat's design therefore pairs no fear with high efficacy: it gives the user tools first and never threatens. That is the design problem Azat starts from: how to build a cessation tool for a population where half the men smoke, without telling half the men what to do.

The mobile evidence cuts both ways, and the paper reports both cuts. Whittaker and colleagues, in a Cochrane review of 26 studies and 33,849 participants, found moderate-certainty evidence that automated text messaging raises quit rates by 50% to 60% over minimal support (risk ratio 1.54, 95% CI 1.19 to 2.00; 13 studies, 14,133 participants in that comparison) [7]. The landmark trial behind that finding, txt2stop, randomised 5,800 smokers and found biochemically verified continuous abstinence at six months of 10.7% against 4.9% in the control group (risk ratio 2.20, 95% CI 1.80 to 2.68) [8]. But the same Cochrane review found no evidence that smartphone apps improve quitting: five studies, 3,079 participants, risk ratio 1.00 (95% CI 0.66 to 1.52), very low certainty [7]. A later meta-analysis of eHealth cessation interventions reached a similar split: apps helped in the short term and not in the long term [9]. Azat is an app. That fact sits at the centre of this paper, not in a footnote.

The app itself is small. Azat, Armenian for "free", is a static progressive web app in English, Russian, and casual Eastern Armenian, built for Armenia. It has no login, no accounts, and no tracking. All data stays in the browser, in two localStorage keys (`azat-v1` for app state, `azat-notify` for notification settings), and the app is hosted on GitHub Pages, so "no server" means no application server, not no server at all (see §2.2). It works offline. It costs nothing to host or use, because GitHub Pages hosting is free. The design bets are explicit: gain-framed copy throughout, motivational-interviewing style reflection instead of instruction [10], self-determination theory's three needs of autonomy, competence, and relatedness as the frame for every feature [11], small wins and trophies to build self-efficacy before fear enters the picture [12], and Armenian cultural pride instead of stigma. The app's own line puts it plainly: "Our grandfathers crossed mountains, you can cross one craving." Section 4.4 confronts the pride and shame edge of that line directly.

### 1.1 Purpose of the paper

Papers in this series divide one contributor's record by domain. Earlier papers covered clinical natural language processing, medical imaging, vector databases and retrieval, FHIR and clinical data infrastructure, LLM tooling and agent infrastructure, and synthetic patients. This paper is the Week 5 item in the queue: Azat, a digital health intervention design. It differs from the earlier papers in one structural way, and the paper states it at once. The earlier papers studied pull requests. Azat has no pull requests. The author commits directly to his own repository, so the empirical base is the commit history, the file tree, and the open issues. The paper reports that plainly rather than dressing it up as a PR study. The author's earlier peer-reviewed work includes a four-station knee simulator study published in 2013 [13].

This paper is a single-case design report. It describes one build, by one author, on one day, with no users studied. That form limits what the paper can claim, and the paper stays inside those limits. "Shame-free" is used throughout as a design intent, meaning the app is designed to avoid shaming language, not as a measured property: no user data exists on shame or stigma.

The paper asks three questions.

**RQ1.** What did the commit record show the single-day build produced, in concrete features and code, and what does it show about how it was built?

**RQ2.** How does each design choice map to published evidence, and where does the evidence run thin?

**RQ3.** What does the service-worker cache failure show about shipping a health PWA, and what must change before the app can claim effects?

**Author reflection.** I built Azat because the men in my family smoked, and because the messages aimed at them never worked. The app tries to give other people room to quit on their own terms. This reflection is the author's own experience. Family health details that appear in the app are not repeated in this paper; see §2.5.

### 1.2 The diaspora and the language

The Round 1 draft of this paper claimed the app for "Armenia and the Armenian diaspora". That claim is narrowed here to Armenia, because no published smoking-prevalence figure for Armenians in the diaspora was found in the searches run for this revision, and no diaspora community member has read or tested the app. The author is diaspora-born and lives in Los Angeles, and the diaspora is the design context: the app exists because a diaspora-born Armenian built it. But the population numbers in this paper are all from Armenia, and the paper claims no diaspora figure it cannot source.

The language profile of the diaspora matters to the design even where no prevalence figure exists. Los Angeles is home to the third largest Armenian community outside the Republic of Armenia [14]. Within that community, Western Armenian remains the dominant language of instruction in Armenian Prelacy schools, while Eastern Armenian is the language of the overwhelming majority of recent immigrants [14]. Most immigrant groups shift entirely to English typically within three generations, and among U.S.-born Armenians the share reporting Armenian spoken at home fell from 25% in 1980 to 16% in 2000 (the census category is Armenian, with no dialect split) [14]. The 2009 release of UNESCO's Atlas of the World's Languages in Danger (3rd edition, 2010) defined Western Armenian in Turkey as definitely endangered [15]. The app is written in casual Eastern Armenian, the language of the Republic, with English and Russian interfaces alongside. A Western Armenian speaker gets the English or Russian interface, or Eastern Armenian copy they may read with effort; a diaspora member who reads no Armenian gets the English or Russian interface and misses the Armenian lore text unless they read the English version. Section 2.2 names the dialect choice and exhibits the copy; §4.5 carries the limitation.

## 2. Methods

### 2.1 Data source and extraction

Data came from the GitHub REST API on 11 November 2026. Two searches ran first. The author search, query `author:rtmalikian type:pr`, returned a total count of 238 PRs in the author's public record. The Azat search, restricted to the repository rtmalikian/azat-smokefree, returned 0 PRs. That zero is a finding, not a gap in the search: the author is the sole committer to his own repository and works by direct commits. The study therefore used the repository's commit history as its primary source. All 10 commits were fetched through the commits API and read in full, including messages and timestamps. The file tree was fetched through the git trees API, giving file paths and byte sizes for all 15 files. Open issues were fetched through the issues API. Repository metadata (creation date, last push, language, size, topics) came from the repository API.

The live app was checked at https://rtmalikian.github.io/azat-smokefree/ on 11 November 2026. That check covered the app loading, the manifest, and the about page; it did not cover completing the quit wizard, running a timer, or triggering an egg. A headless desktop-Chrome installability check was run the same day: the page loaded, the manifest fetched with every installability field present (name, display standalone, start_url, scope, a 192 px icon and a 512 px maskable icon), and sw.js fetched with the azat-v5 cache and a fetch handler. Service-worker registration could not be tested in that run: the sandbox proxy certificate broke the worker script fetch, so no worker registered and no install prompt appeared. That is a limit of the check environment, not a finding about the app. No install steps were tested on a real phone, on Android or iPhone, and the install test on real phones remains open work for the author. The source files were fetched through the contents API on the same day and read in full: js/app.js, js/data.js, js/eggs.js, js/notify.js, js/i18n.js, sw.js, index.html, and manifest.webmanifest. A snapshot of the dataset (commit list as CSV, plus the raw API JSON) is deposited with the published version of this paper; see Declarations.

### 2.2 Feature inventory and privacy audit

App features were counted from the source code, not from the README. The rule is stated in feature-inventory.md, deposited with this paper: a feature counts when the code that implements it exists in the fetched files. Trophies are counted as objects in the `TROPHIES` array in js/data.js; lore eggs as entries in the `LORE` registry in js/eggs.js; triggers as entries in the `TRIGGERS` array in js/data.js. The README's own evidence table was treated as a claim to verify, not as a source. Every cited claim in it was checked against the source it named, and two corrections resulted (see §3.5). The three READMEs are not identical translations: the English README has 16 feature bullets, 8 evidence-table rows and 7 roadmap issue links, while the Armenian and Russian READMEs each have 13 feature bullets, 6 evidence-table rows and no roadmap issue links. They share the same 7 top-level sections and the MIT licence line. The Russian text is a translation of the English by the author, not a version adapted for Russian-speaking Armenians: the same feature list and evidence rows appear in Russian with no Russia- or diaspora-specific content added, and no separate Russian-language reviewer is recorded.

The privacy claim was audited at the code level on 11 November 2026. The audit read index.html, js/app.js, js/data.js, js/eggs.js, js/i18n.js, js/notify.js, and sw.js, and listed every network call and external asset. The result: the app makes no network call to any external host. There is no `fetch()` to an external host, no `XMLHttpRequest`, and no analytics or telemetry call. All scripts, styles, icons, and the manifest are same-origin files. The Learn cards carry source URLs as links the user can tap; the app does not fetch them. The only network activity is the service worker's runtime fetch of same-origin requests, which re-fetches a request from the network when it is not in the cache and stores a copy. User state sits in two localStorage keys (`azat-v1` for app state, `azat-notify` for notification settings): `azat-v1` holds the whole app state as JSON. The settings screen offers data export and "Delete all my data and start fresh?", which removes the state key and reloads. The app is hosted on GitHub Pages, which is a server and logs requests, so the paper states "no application server (hosted on GitHub Pages)" wherever the claim appears. Web Push is scaffold only: `VAPID_PUBLIC_KEY` is null and `subscribePush()` throws unless a key is set, so no push subscription can be created as shipped. No Capacitor code, `package.json`, or native configuration exists in the tree; the Capacitor port is a README-described plan, not a feature.

The app carries no app-wide "general information, not medical advice" notice. The about page carries one line, "A personal story, for medical guidance, please talk to your doctor", in all three languages. Adding an app-wide disclaimer is on the roadmap (§3.6).

The Armenian copy in the app is casual Eastern Armenian. Two lines are exhibited here so the register claim is checkable. The grandfathers line, in English "Our grandfathers crossed mountains without complaining. You can cross one craving", reads in Armenian "Մեր պապերը լեռներ են հաղթահարել առանց բողոքելու։ Դու մի գայթակղությունը կարաս հաղթահարել։" A win message reads in English "That craving lost. You won. Our grandfathers crossed mountains, you just crossed this", and in Armenian "Գայթակղությունը պարտվեց։ Դու հաղթեցիր։ Մեր պապերը լեռներ են հաղթահարել՝ դու հիմա սա հաղթահարեցիր։" The Legends codex explains each lore reference in all three languages, so a reader who does not already know Vahagn, Hayk, or Anania Shirakatsi can read what the reference means.

### 2.3 Evidence selection

The evidence mapping in §4.2 is an author-selected mapping, not a systematic review. The selection method is stated honestly: the starting set was the app's README evidence table, and the author added sources he already knew from the tobacco-control and behaviour-change literature. No database search, no date limits, and no inclusion criteria were set in advance. That method biases the mapping toward supportive sources, and §4.5 names the direction.

A contrary-evidence search was run for this revision on 11 November 2026 and is reported here so a reader can repeat it. The searches covered fear appeals, app-based cessation, and local or push notifications for cessation. Two findings resulted. First, Witte and Allen's meta-analysis of fear appeals found that strong fear appeals paired with high-efficacy messages produced the greatest behaviour change, while strong fear appeals paired with low-efficacy messages produced the greatest defensive responses [6]. That finding cuts against a flat "fear always backfires" reading and is cited in §1 and §4.1. Second, no trial isolating local or push notifications as a cessation intervention was found. The nearest work is a feasibility trial of smartphone medication reminders combined with varenicline and nicotine replacement therapy (N = 34) [30], which tested reminders for medication adherence, not notifications for quitting, and a feasibility study of an app that used pushed notifications as one component (n = 8) [31]. Neither supports a notification effect size, and the paper states that no direct evidence for local notifications was found. The full search record, with the exact source location for each quoted effect size, is deposited as literature-extraction-sheet.md.

### 2.4 Commit coding

Commits were coded by theme from their messages, under one deterministic rule published in codebook.md and deposited with this paper: the primary code is the first clause of the commit message, the text before the first semicolon. A second engineering change named after a semicolon is recorded as "also touched" and does not change the primary code. Cache-bump counts are reported separately from theme counts. The coding is single-author coding: the coder is the author of the commits. No second coder exists, and none was added, because no second person with access to the author's intent was available. Theme counts should be read as the author's own classification of his own messages, not as an independent judgement; §4.5 carries that limitation. Files were grouped by layer: JavaScript, documentation, icons, stylesheet, and markup plus manifest. Roadmap issues were grouped by theme: platform/infrastructure, behavioural support, social, clinical linkage, and population-specific. Counts and byte sizes come from the API snapshot. No user data exists for this app, so no outcome analysis was possible, and none is attempted.

### 2.5 Ethics and consent

This study used public software records only. It involved no patient data, no clinical records, and no private messages. It makes no clinical recommendation to any reader. The health facts it reports are published findings, cited to their sources, and the app's own content is described, not prescribed.

Family health details that appear in the app's about-the-maker page are withheld from this paper. Only the author's own experience appears here (see the author reflection in §1.1). No consent record exists for publishing a family member's health details, and the author has not obtained one. The app still carries the story; obtaining a consent record, or removing the details from the app, is an open governance item for the author and is not claimed as done. The Round 1 draft's sentence asserting a governance basis for reporting the story ("reported here as the author chose to publish it") is withdrawn.

No reporting checklist for trials, reviews, or observational studies fits a design study of a software artefact. The checklists considered and set aside are CONSORT-EHEALTH (a trial checklist; this paper reports no trial), TRIPOD+AI (a prediction-model checklist; this paper reports no model), and STROBE (an observational-studies checklist; this paper reports no observational study). The paper follows the series' standing format instead, and states its limits in §4.5.

## 3. Results

### 3.1 The record in numbers

The author's full GitHub record held 238 PRs at extraction on 11 November 2026. The Azat repository held 0 PRs. The repository was created 13 October 2026, last pushed 13 October 2026, and has not changed since. Its language is JavaScript. GitHub reports its size as 277 KB; the measured file tree totals 204,820 bytes (200 KB) across 15 files (plus directory entries in the tree). The two figures differ because GitHub's size includes git objects and history, while the tree total is working-tree file bytes. The repository carries 14 topics: armenia, armenian, harm-reduction, health, nicotine, open-source, progressive-web-app, public-health, pwa, quit-smoking, russian-language, smoking-cessation, tobacco-control, and wellness. Table 1 gives the record.

**Table 1.** The Azat record at extraction, 11 November 2026.

| Item | Count or value |
|---|---|
| Author PRs, full record (author:rtmalikian, type:pr) | 238 |
| PRs to rtmalikian/azat-smokefree | 0 |
| Commits to rtmalikian/azat-smokefree | 10, all 13 October 2026 |
| Open issues | 7, all contributor-opportunity roadmap issues |
| Files in the tree | 15 (plus directory entries in the tree) |
| Total file size (measured from tree) | 200 KB (204,820 bytes) |
| Repository size (as reported by GitHub) | 277 KB |
| Topics | 14 |
| Dependencies | 0 |
| Build step | None |
| Accounts, login, tracking | None |

The zero in the second row deserves a sentence. In the earlier papers of this series, the PR count was the study. Here the PR count is zero, and the study is the commit history instead. A sole-author repository worked by direct commit has no review trail, no merge decisions, and no outside contributor yet. That is a limit on what the record can show, and the paper does not pretend otherwise. It also explains the speed in the next section: one person, one day, no review queue.

### 3.2 The build day

All 10 commits landed on 13 October 2026, between 03:29 and 10:00 UTC by commit timestamp, a span of about 6 hours 31 minutes. Five commits landed in the first about 23 minutes (03:29 to 03:52). Then nothing for about 5 hours 54 minutes. Then five more commits in about 14 minutes (09:46 to 10:00). Figure 1 shows the timeline. Table 2 lists every commit.

**Table 2.** All 10 commits to rtmalikian/azat-smokefree, 13 October 2026. Times are the commit timestamps (UTC) in the deposited dataset (commits_azat.json). Primary theme by the first clause of the commit message; see codebook.md.

| No. | Time (UTC) | Commit (short) | Primary theme | Also touched |
|---:|---|---|---|---|
| 1 | 03:29 | Trilingual README (English, Armenian, Russian) | Docs | |
| 2 | 03:30 | Initial PWA: trilingual app, SOS tools, trophies, reminders | Build | |
| 3 | 03:37 | Accessibility: radio/checkbox cards exposed to assistive tech | Accessibility | |
| 4 | 03:41 | Roadmap section linking 7 contributor-opportunity issues | Docs | |
| 5 | 03:52 | 12 Armenian-lore easter eggs, hidden trophies, Legends codex | Content | |
| 6 | 09:46 | About-the-maker page with the author's story, trilingual | Content | |
| 7 | 09:51 | Service-worker cache bump to v2, precache eggs.js | Service worker | |
| 8 | 09:55 | Family story added; service-worker cache v3 | Content | Service worker |
| 9 | 09:58 | Egg triggers moved to dedicated tap spots; service-worker v4, app self-updates | Content | Service worker |
| 10 | 10:00 | Explorer egg (Anania Shirakatsi lore); service-worker cache v5 | Content | Service worker |

![Figure 1](figures/Figure-1.png)

**Figure 1.** Azat build day: 10 commits on 13 October 2026, 03:29 to 10:00 UTC. Five commits in the first about 23 minutes, a gap of about 5 hours 54 minutes, then five commits in about 14 minutes. Colours mark the primary theme of each commit (first clause of the message). Commit 10 is coloured Content; it also bumped the cache to v5.

Three patterns stand out. First, the app shipped whole. The second commit, one minute after the first, already carried the trilingual interface, the SOS tools, the trophies, and the reminders. This was not a scaffold followed by weeks of feature work. It was a complete first version, then polish. Second, accessibility came third, 7 minutes 33 seconds after the first commit, before the content work. The commit exposes radio and checkbox cards to assistive technology with roles, keyboard support, and aria-checked states. Third, the commit record shows two clusters. The gap between them is uninterpretable from the data: no record distinguishes a break from offline drafting, testing, or writing done before the first commit. The paper does not read the gap as two sessions.

Theme counts for the day, by the first-clause rule: docs 2, build 1, accessibility 1, content 5, service worker 1. Three commits touched both content and the service worker (commits 8, 9, 10). The cache version was bumped in 4 of the 10 commits. The cache is the single most revisited part of the build. Commit timestamps record when code was pushed, not when it was written, and the paper reports the span as a commit span, not a build time: commit 2, the full app, landed one minute after commit 1, so pre-commit drafting time is unobserved. The 43,341-byte size for js/app.js reported in §3.3 is the final-tree size, not a commit 2 size: app.js changed in later commits.

### 3.3 What the app is

Azat is a static PWA: one HTML file, one stylesheet, five JavaScript files, a service worker, a manifest, three icons, and three README files. There are no dependencies and no build step. A user opens the live URL and the app installs from the browser. The manifest reports `display` as `standalone`, `start_url` as `./index.html#/home`, `scope` as `./`, and `lang` as `hy`, with icons in any and maskable purposes at 512 px. Install steps were not tested on a real phone in this study, on Android or iPhone, so the paper reports the manifest fields, not a tested install. A headless desktop-Chrome check confirmed the manifest fields and that sw.js is served with the azat-v5 cache, but service-worker registration could not be tested in that sandboxed run (see §2.1), so the desktop check is not an install test either. On Android the app installs from the browser prompt; on iPhone there is no install prompt, and the user must add the app to the Home Screen by hand. iOS Web Push is available only for installed PWAs on iOS and iPadOS 16.4 and later, and only after a user tap [16].

Notifications are local, driven by page timers, the service worker, and Periodic Background Sync, with a Web Push scaffold ready for a later phase. The daily reminders use a `setTimeout` timer in the page, which fires only while the page is open or the browser keeps the timer alive. Periodic Background Sync is attempted only behind feature detection and a permission query, with a silent fallback to the timer. Periodic Background Sync is Chromium-only: it exists in Chrome, Edge, and Samsung Internet, and not in Firefox or Safari [17]. On iOS Safari it does not exist, so an iPhone user gets page-timer reminders only. The paper reconciles "daily local notifications" with roadmap issue #1, which concedes the current reminders are not true background reminders: the reminders are local and scheduled, not delivered by a server, and they cannot reach a user who has not opened the app in days.

The code is structured so that a language is one object in js/i18n.js, but no language has been added since launch, so that claim is untested; it also ignores pluralisation, date handling, and layout differences across scripts. A Capacitor port to native apps is documented in the README as a plan; no Capacitor code exists in the tree.

The codebase is small and its shape is informative. Figure 2 shows every file by size. Table 3 groups the files by layer. JavaScript is 158,728 bytes, 77.5% of the total, once the service worker is counted as the JavaScript it is. The three largest files are js/data.js (43,529 bytes), js/app.js (43,341 bytes), and js/i18n.js (41,515 bytes). Content and language data alone, js/data.js plus js/i18n.js, are 85,044 bytes, 41.5% of the whole codebase. More than two-fifths of the codebase is words. That fits the design: the intervention is the copy, the plans, the reflections, and the lore, and the code exists to carry them.

**Table 3.** Codebase composition by layer, 13 October 2026 (measured from the git tree).

| Layer | Files | Bytes | Share |
|---|---:|---:|---:|
| JavaScript (app, data, i18n, eggs, notify, service worker) | 6 | 158,728 | 77.5% |
| Documentation (README in English, Armenian, Russian) | 3 | 18,820 | 9.2% |
| Icons (192 px, 512 px, SVG) | 3 | 13,172 | 6.4% |
| Stylesheet (css/style.css) | 1 | 10,584 | 5.2% |
| Markup and manifest (index.html, manifest.webmanifest) | 2 | 3,516 | 1.7% |
| **Total** | **15** | **204,820** | **100%** |

![Figure 2](figures/Figure-2.png)

**Figure 2.** Azat codebase by file size, 13 October 2026. The three largest files are content and language data (js/data.js), application logic (js/app.js), and translations (js/i18n.js). The service worker that caused the day's main failure is 2,713 bytes, the smallest code file in the tree by a wide margin; the two smaller files are the manifest (675 bytes) and the SVG icon (742 bytes), both non-code assets. The remaining file sizes plotted are js/eggs.js 22,297 bytes, icons/icon-512.png 9,257 bytes, README.md 6,740 bytes, README.hy.md 6,135 bytes, README.ru.md 5,945 bytes, js/notify.js 5,333 bytes, icons/icon-192.png 3,173 bytes, and index.html 2,841 bytes.

The features, counted from the source code under the rule in §2.2, are as follows. The quit-plan wizard lets a user quit completely or cut down gradually, set a quit date, name triggers, and receive auto-generated if-then plans. The choice between quitting outright and cutting down gradually rests on the Cochrane comparison of the two paths, which found neither approach superior (risk ratio 1.01 across 22 studies and 9,219 participants) [18]. The craving SOS offers the 4 Ds (delay, deep breathe, drink water, do something else), 4-7-8 breathing, a three-minute urge-surfing exercise, and a call to a support person named in the app's settings. A guided reflection, "Why do I smoke?", includes a generational question about whether the men in the family smoked, and matches the answer to coping tools. An Ararat visualisation clears smoke from Mount Ararat as smoke-free days grow. A trigger mapper covers eight triggers (morning coffee, alcohol and celebrations, friends, after meals, stress, work breaks, boredom, driving) with a coping strategy for each. Most of the triggers carry over between Armenia and diaspora life; "driving" differs, since driving everywhere is the norm in Los Angeles in a way it is not in Yerevan, and "alcohol and celebrations" is shaped by Armenian family gatherings. Exercises cover the user's reasons, a money calculator, a values affirmation, and a support buddy. The Learn section gives 8 short facts, each with a linked source. The trophy system carries 18 achievements for time, money saved, cravings beaten, and streaks, including the Ararat trophy at 100 days. Thirteen hidden lore trophies, drawn from Armenian legend (Vahagn the dragon-slayer, Hayk's arrow, Noah's Ark, the duduk, and the scholar Anania Shirakatsi), sit behind tap spots and typed triggers, tracked in a Legends codex.[^trophies]

[^trophies]: The trophy reconciliation: 12 lore eggs plus 1 explorer egg equals 13 hidden trophies; 18 visible achievements plus 13 hidden equals 31 rewards in all.

The about-the-maker page carries the author's own story, in all three languages. It also carries a short account of a family member's health history; those details are not repeated in this paper, for the reason given in §2.5.

Support and bug reports go to the repository's issue tracker (github.com/rtmalikian/azat-smokefree/issues). No in-app support contact exists, and no support route is named inside the app. That gap is recorded in §4.6.

### 3.4 The service-worker cache failure

The service worker, sw.js, is 2,713 bytes. Its logic, paraphrased from the file fetched on 11 November 2026, is as follows. A constant `CACHE` holds the versioned cache name, currently `azat-v5`. An `ASSETS` list of 12 entries names the files to precache. On `install`, the worker opens the cache, adds every listed asset, then calls `skipWaiting()`. On `activate`, it deletes every cache except the current one, then calls `clients.claim()`. On `fetch`, it serves from the cache first, ignoring the query string, re-fetches from the network when a request is not cached, stores a copy for later, and falls back to `./index.html` when the network fails. A `message` handler shows notifications sent from the page, and a `periodicsync` handler for the tag `azat-daily` asks an open page for a localised message and otherwise shows a fixed bilingual line.

The update mechanism has four separate steps, and the Round 1 draft collapsed them into one. First, an update check: the browser checks for a new worker on navigation, on `registration.update()`, and on push or sync events, and compares the fetched worker byte for byte with the installed one [19]. The app itself forces that check on every page load: js/app.js calls `r.update()` on boot. The browser also runs the check when a functional event arrives more than 24 hours after the last check, and `registration.update()` triggers the same check on demand [20]. Under the default `updateViaCache` setting, `imports`, the HTTP cache may serve only `importScripts()` dependencies during an update check, and the browser ignores any cached copy older than 24 hours [20]. Azat registers sw.js with no `updateViaCache` option and sw.js contains no `importScripts()` calls, so the main-script check is not served from the HTTP cache under that default. Second, install: a byte-different worker installs and waits. Third, activation: `skipWaiting()` moves the waiting worker to activation, and the `activate` handler deletes the old caches. Fourth, client takeover: `clients.claim()` lets the activated worker take control of existing pages, but a page already open keeps running the old shell until it reloads [19]. Neither `skipWaiting()` nor `clients.claim()` makes the new app shell reach the user "as soon as it installs".

That is what happened on the build day. The author's own phone ran pre-egg code because the cache name had stayed at azat-v1 while the eggs shipped. Four commits then chased the fix: v2 at 09:51, which also added eggs.js to the precache list so phones would receive updates; v3 at 09:55, alongside the family-story content; v4 at 09:58, whose message says the app "self-updates on new releases"; and v5 at 10:00, alongside the explorer egg. Four of the 10 commits went to that failure mode. The v4 message describes a mechanism the shipped code does contain, in js/app.js rather than in sw.js: on every page load the app forces an update check (`navigator.serviceWorker.getRegistration().then(r => { if (r) r.update(); })`), and when a new worker takes control the app shows an "update found" toast and reloads once into it. What v4 changed was the cache name, which is what the forced update check detects: a byte-different worker is what the check finds. The correction strengthens the observation rather than weakening it: the app does attempt to self-update, and the stale-cache failure happened anyway. The forced check still depends on the browser fetching and byte-comparing the worker, and the reload happens only after the new worker activates, so the four-step account above still holds. The failure was found by the author on his own phone, not by a test, and the fix took about nine minutes once found. Intermediate versions were not separately verified on a phone, and no later release exists to show the proposed rule works: there have been no commits since 13 October 2026. Prior accounts of the same failure in shipped PWAs describe the same shape: content updated, worker bytes unchanged, users stuck on the stale shell [21]. Section 4.3 reports this as an observation from one build, found in the author's own use, not as a general rule.

### 3.5 Evidence verification

The evidence base for the app's factual claims, checked claim by claim, is summarised in Table 5.

**Table 5.** Evidence base for the factual claims carried in the app, verified against the sources named.

| Claim in the app | Source checked | Verdict |
|---|---|---|
| 24.3% of Armenian adults smoke; 51.7% of men, 1.9% of women (2024) | WHO trends report, 6th edition, 2025 [1] | Confirmed; figures are WHO modelled estimates for 2024 |
| More than 5,500 tobacco deaths a year in Armenia, near 20% of all deaths | UN investment case, November 2021 [2] | Confirmed; also AMD 273.1 billion a year, equivalent to 4.2% of GDP in 2017 |
| Health gains after quitting, 20 minutes to 15 years | WHO questions and answers on the benefits of quitting [22] | Confirmed; heart rate and blood pressure fall within 20 minutes, coronary heart disease risk about halves at 1 year and equals a non-smoker's at 15 years |
| Text-message programmes raise quit rates 50% to 60% | Cochrane, Whittaker and colleagues, 26 studies in the review [7] | Confirmed for text messaging: RR 1.54 (95% CI 1.19 to 2.00; 13 studies, 14,133 participants); the same review found no effect for apps |
| NRT raises quit success 50% to 60% | Cochrane, Hartmann-Boyce and colleagues, 133 trials in the primary comparison [23] | Confirmed; 136 trials identified, 133 contributing to the main comparison |
| If-then plans nearly double quit rates | McWilliams and colleagues, 12 studies [24] | Confirmed in substance: quit rates 10.7% vs 4.9%, a factor of 2.18; pooled OR 1.70. "Nearly double" understates the quit-rate ratio |
| Gradual reduction works as well as abrupt quitting | Cochrane, Lindson and colleagues [18] | Confirmed: RR 1.01 across 22 studies; neither approach superior |
| Parental smoking raises child uptake odds about 1.7 times | Leonardi-Bee and colleagues, 58 studies [25] | Confirmed: OR 1.72 for at least one parent smoking |
| Controlling language increases reactance | Li and Shi, 2026 [4] | Confirmed with a correction: 33 studies, not 53; 53 is the effect-size count for reactance |
| Gain-framed messages are more persuasive than loss-framed messages for disease prevention behaviours | O'Keefe and Jensen [5] | Confirmed only as a small overall difference (r = .03, 0.09% of variance) across 93 studies; the review attributes it to dental-hygiene messages, found no significant difference for other preventive actions, and no smoking-specific advantage (12 studies, r = .02, 95% CI -.053 to .092) |

Two corrections in that table deserve a sentence each. The first concerns the reactance meta-analysis. The app's README describes it as a meta-analysis of 53 studies. The source is 28 articles holding 33 studies and 146 effect sizes [4]. The number 53 is the count of effect sizes for the overall reactance outcome (k = 53), not the count of studies. The paper uses the corrected figures throughout. The second concerns the app evidence itself. The README states that text-message programmes raise quit rates by 50% to 60%, which the Cochrane review supports [7]. The same review, in the same abstract, reports that smartphone apps showed no effect on quitting: risk ratio 1.00 across five studies [7]. Azat is an app, not a text programme. Its reminders are local notifications, which resemble texts in form and differ in evidence. The paper keeps both halves of that finding in view.

The duplicated 10.7% vs 4.9% figures need a note, because they look like a copying error. They are not. McWilliams and colleagues' smoking-specific implementation-intentions meta-analysis reports average quit rates of 10.7% vs 4.9% across 12 studies [24], and the txt2stop trial independently reports biochemically verified continuous abstinence of 10.7% vs 4.9% at six months [8]. Two Round 1 reviewers verified both figures against their sources. The literature-extraction sheet deposited with this paper quotes the exact source location for each figure so a reader can check them without re-running the search.

### 3.6 The roadmap

Seven issues are open, all created as contributor opportunities and all still open at extraction. Figure 3 groups them by theme. Table 6 lists them. Two are platform work: a real Web Push backend for true background reminders (issue #1) and an on-device Armenian conversational coach (issue #4). Two are behavioural: just-in-time support that nudges before the craving rather than after (issue #2) and movement as a craving tool (issue #6). One is social: quit-buddy circles (issue #3). One is clinical linkage: a bridge to real-world help in Armenia, quitline, NRT, and pharmacies (issue #5). One is population-specific: a separate, age-appropriate track for teens (issue #7). Issues #5 and #6 both carry the "good first issue" label.

![Figure 3](figures/Figure-3.png)

**Figure 3.** Azat roadmap: 7 open contributor-opportunity issues by theme, 11 November 2026. Issue numbers: platform/infrastructure #1 and #4; behavioural support #2 and #6; social #3; clinical linkage #5; population-specific #7.

**Table 6.** The 7 open roadmap issues in rtmalikian/azat-smokefree, 11 November 2026.

| Issue | Title (short) | Theme | Label |
|---:|---|---|---|
| 1 | Real Web Push backend for true background reminders | Platform/infrastructure | |
| 2 | Just-in-time support: nudge before the craving, not after | Behavioural support | |
| 3 | Quit-buddy circles that actually work | Social | |
| 4 | On-device Armenian conversational coach | Platform/infrastructure | |
| 5 | Bridge to real-world help in Armenia (quitline, NRT, pharmacies) | Clinical linkage | good first issue |
| 6 | "Walk it off": movement as a craving tool | Behavioural support | good first issue |
| 7 | A separate, age-appropriate track for teens | Population-specific | |

The ordering matters. The issue the evidence most supports, the bridge to real-world help, is issue #5, and it is the one that would connect the app to the strongest cessation evidence in the literature: NRT at a risk ratio of 1.55 [23] and the text programmes at 1.54 [7]. It is also the issue that needs real-world partners in Armenia, a quitline, pharmacies, and a supply chain, which a single developer cannot conjure from a repository. The "good first issue" label on issue #5 is justified only for the content part of the work: adding quitline numbers and pharmacy links to a static page is a reasonable first contribution. The partner work, verifying NRT availability by pharmacy and region and keeping a directory current, is maintainer work, not first-contributor work, and the paper says so rather than leaving the label unexamined. Issue #6, movement as a craving tool, is also labelled a good first issue; it is a content change (timers and exercise copy), and the label fits it.

Which roadmap items fit the current stack, and which need a different architecture, is the question §4.3 answers in full. In short: issue #2 and issue #6 fit as content and timers, issue #5 fits as static links, and issues #1, #3, and #4 do not fit the current stack at all. Issue #2, just-in-time support, is the hardest of the seven in research terms: it needs a model of when a craving is coming, and the app currently has no data to train one on. The roadmap is honest about that. Each issue is framed as an open problem, not an assignment with a solution. One more item belongs on the roadmap though it has no issue number yet: an app-wide general-information notice, since the app carries only the one-line about-page note and no app-wide disclaimer (see §2.2).

## 4. Discussion

### 4.1 What the design gets right

Three choices in Azat are easy to defend, and each ties to a number in the same paragraph. First, the app lets the user choose between quitting outright and cutting down gradually. The Cochrane comparison of the two paths found a risk ratio of 1.01 across 22 studies and 9,219 participants, which means neither approach beat the other [18]. Offering the choice costs nothing in expected effect and buys autonomy, which self-determination theory names as one of the three needs that keep motivation alive [11]. Second, the app generates if-then plans from the user's own triggers. Implementation intentions raised smoking quit rates from 4.9% to 10.7% in McWilliams and colleagues' smoking-specific meta-analysis, an odds ratio of 1.70 across 12 studies [24], and the wider meta-analysis of 94 tests found a medium-to-large effect on goal attainment, d = 0.65 [26]. The app's trigger mapper feeds the plan generator directly: the trigger is the "if", and the coping strategy is the "then". One limit sits inside that mechanism: the plan generator cycles three canned responses (walk, breath, water) across the user's chosen triggers, rather than writing a distinct coping plan per trigger, so the "then" is less specific than the literature's if-then plans. Third, the app refuses the scolding register. The reactance evidence gives that refusal a number: high freedom-threatening language raised anger and negative thoughts with correlations near .2 across dozens of studies [4]. Small effects, but they point the wrong way, and a cessation tool cannot afford to push its user toward the cigarette. The fear-appeal evidence adds a qualifier the design respects: fear works when paired with efficacy [6], so the app's choice is efficacy without fear, not fear avoided out of principle.

The privacy design deserves a paragraph of its own. Azat has no login, no accounts, and no tracking, and all data stays in the browser, in two localStorage keys (`azat-v1` for app state, `azat-notify` for notification settings). In a community where half the men smoke, a quit app that phones home with a user's smoking status is a disclosure risk, not a feature. The offline-first build also fits the setting: a user with patchy connectivity still gets the SOS tools at the moment of craving, which is the only moment that counts.

The privacy argument stops at the server, and the disclosure risk that matters most is not the server. It is the phone itself. Daily notifications marking milestones appear on a lock screen where a spouse, parent, or child can read them, and the notification wording names the app and the milestone. The app icon and trophies sit on a home screen a family member may pick up. The SOS tool asks the user to call a support person, and that call tells another human being, in real time, that the user smokes and is craving. Issue #3, quit-buddy circles, would expose a user's smoking status to other users. The storage mechanism is two localStorage keys (`azat-v1` for app state, `azat-notify` for notification settings), and the settings screen offers data export and full deletion, but a shared device has no separate profile, and nothing in the app hides it from someone holding the phone. For a woman who hides her smoking from her household, or a teenager whose parents check the phone, that exposure is the reason not to install the app at all. The paper records it as a limit, not as a solved problem.

### 4.2 Design-rationale map

Table 4 is the paper's answer to RQ2. It sits in the Discussion, not the Results, because it maps other people's effect sizes onto this app's design choices, and that mapping generates hypotheses to test, not findings. The commercial app market is thin on evidence: Haskins and colleagues found that only 2 of the top 50 smoking cessation apps in the app stores had any scientific support [27]. The table is split in two. Section A holds outcome-evidence rows, where the source reports an effect size. Section B holds design-rationale rows, where the source reports a theory, a style, or background context, and no effect size is claimed. No row in section B carries an effect size in its effect column.

**Table 4.** Design-rationale map: what Azat does, what evidence it rests on, and the honest limit. Section A: outcome evidence (effect sizes reported by the source). Section B: design rationale (theory, style, or background context; no effect size claimed).

| Design choice in Azat | Evidence | Effect reported by the source | Honest limit |
|---|---|---|---|
| **A. Outcome evidence** | | | |
| No controlling language; no orders, no shame, no fear | Reactance theory [3]; Li and Shi meta-analysis [4] | High freedom-threatening language raised anger (r = .21), negative cognitions (r = .17), reactance (r = .20) | Effects are small on average and vary by context; the meta-analysis measured reactions right after exposure, not behaviour months later |
| Gain-framed copy throughout; every screen about what the user gains | O'Keefe and Jensen meta-analysis [5] | Gain-framed appeals more persuasive overall (r = .03 across 93 studies), an advantage the review attributes to dental-hygiene messages; no significant difference for other preventive actions, and no smoking-specific advantage (12 studies, r = .02, 95% CI -.053 to .092) | r = .03 explains 0.09% of variance and rests on dental hygiene, not smoking; framing cannot carry a design decision on its own and is retained as a register choice alongside the reactance evidence, not as a proven cessation effect |
| If-then plans auto-generated in the quit wizard | Gollwitzer [28]; Gollwitzer and Sheeran meta-analysis [26]; McWilliams and colleagues [24] | Implementation intentions: d = 0.65 over goal intentions alone (94 tests); smoking cessation OR 1.70, quit rates 10.7% vs 4.9% (McWilliams and colleagues, 12 studies) | McWilliams and colleagues' smoking meta-analysis had 12 studies and substantial heterogeneity; the app's plan generator cycles three canned responses across triggers |
| Quit or cut down gradually, user's choice | Lindson and colleagues, Cochrane [18] | Reduction to quit vs abrupt quitting: RR 1.01 (95% CI 0.87 to 1.17; 22 studies, 9,219 participants); neither approach superior | Moderate certainty, limited by imprecision; the single large trial in the area favoured abrupt quitting |
| Small wins, streaks, 18 trophies, Ararat at 100 days | Bandura, self-efficacy [12]; Johnson and colleagues, gamification review [29] | Self-efficacy from mastery experiences; 19 papers, positive effects in 59% of assessed cases (n = 22 of 37), neutral or mixed effects in 41% (n = 15 of 37) | Gamification evidence is mostly moderate or lower quality; no study compared a gamified version against the same app without game elements |
| Link to real-world help left for the roadmap (issue #5) | Hartmann-Boyce and colleagues, Cochrane [23] | NRT vs control: RR 1.55 (95% CI 1.49 to 1.61; 133 trials, 64,640 participants); quit rates up 50% to 60% | The app does not provide NRT or a quitline; issue #5 is open, so the strongest cessation evidence in the literature is the one the app cannot yet deliver |
| **B. Design rationale** | | | |
| Daily local notifications | Whittaker and colleagues, Cochrane [7]; Free and colleagues, txt2stop [8] | No direct effect size: no trial of local or push notifications for cessation was found | Nearest analogue is text messaging (RR 1.54; 13 studies, 14,133 participants), a different channel that does not transfer directly; the app itself has no outcome data |
| Motivational-interviewing style reflection; user's own reasons, user's pace | Miller and Rollnick [10] | No single effect size reported; style descriptor | The app borrows the style; it is not a counselling session, and no trial of this app exists |
| Generational reflection: did the men in your family smoke? | Leonardi-Bee and colleagues [25] | No effect size: evidence is about uptake in children, not adult quitting; background context only | No evidence links this prompt to adult quitting; the prompt is a design choice, not an evidence claim |
| Cultural pride and lore eggs instead of stigma | Ryan and Deci, self-determination theory [11] | No effect size claimed; theory only | The link from lore eggs to quitting is a design bet, not a tested effect |

### 4.3 The cache as an observation, and the stack's ceiling

Four of ten commits fixed the service-worker cache. That is a lot of a build day for a 2,713-byte file, and it is reported here as the most useful observation from this build, not as a finding. A stale-cache failure found by the author in his own use, in the build-day release, cannot support a rule any PWA team can adopt, and the paper does not present it as such. The failure mode is a known pitfall, not a novelty: a PWA's update path is part of its intervention, and the update only reaches the user when the worker's own bytes change [19][20]. Prior accounts of the same failure in shipped PWAs describe the same shape [21]. The paper states the observation once, with its author-use basis attached, and moves the cross-PWA generalisation into Future Work (§5.1), where a release-discipline study across health PWAs can test whether the failure is common.

The release rule Azat now follows is short, and it is stated as a proposal, not as a verified practice. Bump the cache name on every release. Add every new file to the precache list in the same commit. Delete old caches on activation, which sw.js already does. Remember that the browser decides when to check for updates: on navigation, on push or sync events, and when a functional event arrives more than 24 hours after the last check [20]. The app forces an update check on every page load (js/app.js) with `registration.update()`, and under the default `updateViaCache` setting the HTTP cache may serve only `importScripts()` dependencies during that check, with any cached copy older than 24 hours ignored [20]. Verify the update on a real Android phone and a real iPhone, and confirm it by reading the version in the app, not by looking at a desktop browser. The project will adopt one automated guard: a visible version stamp in the settings screen showing the installed cache version (azat-v5), so a user can see whether they are on the current version. That guard is not implemented yet, and the paper does not claim it is. A CI check failing when the precache list changes without a sw.js byte change was considered and set aside as the second guard, not the first, because the version stamp is the check a user can see.

The same commits show the stack's ceiling, and the paper states it instead of presenting zero-dependency as pure strength. The intervention lives in three single files (js/app.js, js/data.js, js/i18n.js), with no modules, no tests, and a manual release checklist. That stack fits some roadmap items and not others. Issue #2, just-in-time support, and issue #6, movement as a craving tool, fit as content and timers. Issue #5, the bridge to real-world help, fits as static links. Issue #1, a real Web Push backend, does not fit: it needs a server, a VAPID key, and ongoing operation, which contradicts "no application server" and "costs nothing to host", and it changes the privacy position, because a push backend knows a user's subscription and when to wake them. Issue #3, quit-buddy circles, does not fit: it needs accounts, messaging, and moderation, which the architecture deliberately lacks, and it would expose a user's smoking status to other users. Issue #4, an on-device Armenian conversational coach, does not fit the current stack and is reframed here as a long-term research question, not a roadmap item: no model size or download cost is stated, no small model has been shown to counsel in Armenian, and no check exists for motivational-interviewing fidelity or for unsafe advice. The maintainability trade-off is real: a five-file vanilla-JavaScript app with no build step is easy for one person to hold in their head, and it is also a codebase with no tests, no modules, and no second maintainer.

### 4.4 Culture as a hypothesis, not a mechanism

The lore eggs look like decoration. The design predicts they are mechanism, and the prediction runs through self-determination theory [11]. The theory names three needs: autonomy, competence, and relatedness. The design predicts the app serves all three. Autonomy: the user picks the path, the pace, and the reasons. Competence: small wins, streaks, and trophies build the sense that quitting is something the user can do, which is Bandura's self-efficacy in app form [12]. Relatedness: the lore, the Ararat visualisation, and the about-the-maker page tie quitting to a shared identity instead of a private shame. The eggs reward exploration of the app itself, which keeps the user inside the tool long enough for the other features to work. The gamification review gives that bet a cautious number: across 19 papers, positive effects were reported in 59% of assessed cases (n = 22 of 37) and neutral or mixed effects in 41% (n = 15 of 37), with mostly moderate or lower quality evidence [29]. The bet is plausible. It is not proven. The paper keeps those two sentences apart.

The prediction is a hypothesis, and the paper states the two limits that keep it one. First, no Armenian reader, smoker or former smoker, in Armenia or the diaspora, has been quoted, surveyed, or reported as having seen the app. The paper's own data is a commit history; it contains no human voice except the author's. Second, the combination problem: even if every ingredient worked alone, no evidence exists that they work together, in this order, in this app, for Armenian men who smoke. Future Work adds a community-reading step before any effectiveness claim: named Armenian readers, in both dialects, reacting to the actual copy.

Mount Ararat as a progress bar carries a weight the paper should name. Ararat is the most emotionally loaded symbol in Armenian life: a mountain the community can see and cannot reach. Using it as a gamified progress bar that clears of smoke as smoke-free days grow could feel moving, and it could feel trivialising. The paper records the judgement involved in that choice rather than treating the image as decoration.

The grandfathers line carries a pride and shame edge, and the paper confronts it directly. "Our grandfathers crossed mountains, you can cross one craving" will land with older diaspora men, and it also sets a test: your grandfathers endured, so what is wrong with you that you cannot quit? That is a shame frame with a proud face, and for a man who has tried and failed to quit it can cut the other way. The same problem sits in "did the men in your family smoke?": in Armenian families the grandfather is often a revered figure, sometimes a genocide survivor, and the question invites the user to link his smoking to that man's smoking. The app does not say what happens when the answer is painful: when the father died of lung cancer, or of a heart attack. The reflection flow answers "yes" with a reframe ("Breaking the pattern isn't against them. It's for the ones who come after you"), and it offers "Prefer not to say", but neither is a response to grief. "He did it on his own terms" is inspiring, and it is also a model that quietly says needing help is a lesser way to quit. The line and the reflection prompt survive that scrutiny as written only because the app offers the choice to skip them; whether that is enough is a question for the community-reading step, not for this paper to settle.

Women who smoke are the users the app speaks to least. The 1.9% figure for Armenian women is an Armenia figure; no diaspora figure for women is given, and the paper states that gap plainly. No woman is ever addressed as a user. Every cultural voice in the app is male: grandfathers, "the men in your family", the author's story. In the community a woman who smokes hides it far more carefully than a man does, from family, from church, from her children's school, and a shame-free tool is arguably most needed by her. As written, the app speaks to her in her grandfather's voice and never speaks to her at all. What the app offers a smoker who must keep her smoking secret from her own household is, honestly, nothing yet: the notification wording, the icon, and the trophies are all visible on a shared phone, and no discreet mode exists. That is recorded here as a gap, in §4.5 as well as here.

### 4.5 Limitations, bias by bias

Each paragraph names one bias, the design choice it comes from, and the direction it pushes the result.

**Self-report of the commit record.** Commit messages are the author's own post-hoc self-report, so the RQ1 record is single-source. The direction is toward a tidy narrative: the build looks more coherent and intentional than it was. Commit 2 landing one minute after commit 1, carrying the full app, shows how much work the timestamps hide (E-06).

**Single-author coding.** The coder is the author of the commits, with no codebook in Round 1 and no second coder in either round. The direction is toward the author's own framing of his work: theme counts reflect how the author describes his commits, not an independent judgement (E-07). What would have checked it is an independent second coder with agreement reported.

**Unobserved pre-commit time.** The paper reports a commit span, not a build time, because pre-commit drafting time is unobserved. The direction of the Round 1 error was toward understating the true build time: "built in a single day" read as a fact about the work, when it is a fact about the pushes (E-06).

**Purposive evidence selection.** The mapping in Table 4 is author-selected from the README evidence table plus sources the author already knew. The direction is toward supportive sources: the strongest contrary finding, risk ratio 1.00 for apps, surfaced only because it sat in the same review as a supportive finding (E-10). What would have checked it is a second reader for the evidence map, or a pre-set search strategy.

**The uninterpretable gap.** The 5-hour-54-minute gap between commit clusters is data; no record distinguishes a break from offline drafting, testing, or writing done before the first commit. The Round 1 reading of "two sessions" was inference, and the paper withdraws it. The direction of the error was toward a story about how the day went that the data cannot support.

**Author-position bias.** The author is the builder, the subject, and the analyst. The direction is toward overstating the cache lesson and the design's coherence: the Round 1 draft called the cache failure "the most useful finding" and "the paper's bold claim", and both framings are deleted in this revision. What would have checked the design reading is an independent coder for the commits and a second reader for the evidence map.

**No user data.** No user has been studied, no quit rate has been measured, and no usability data exists. The direction is that every claim in this paper is about the build, not about quitting. The paper claims nothing about effectiveness, and any reader who takes Table 4 as proof the app works has misread it.

**Language and dialect bias.** The app is written in casual Eastern Armenian, with English and Russian interfaces. The direction is toward excluding Western Armenian speakers and diaspora members who read no Armenian, who get the English or Russian interface and miss the Armenian lore text. No diaspora community member has read or tested the app, so the size of that exclusion is unmeasured.

**Publication bias in the cited reviews.** The effect sizes in Table 4 come from published reviews, and published reviews skew toward positive results. The direction is that the quoted effects, including risk ratio 1.54 for text messaging and odds ratio 1.70 for if-then plans, may be inflated relative to the true effects.

The app has no outcome data, no usability data, and no data on who uses it, in which language, or for how long. The repository has had no commits since 13 October 2026, so the roadmap in §3.6 is a plan, not progress. Finally, the paper describes a cessation tool. It does not advise any reader to quit in any particular way, and it does not recommend any medication. The NRT evidence is reported as published findings, and the app's link to real-world help is an open issue, not a delivered feature.

### 4.6 Maintenance, support, and distribution

The repository was last pushed 13 October 2026 and has not changed since. The maintainer is the author, sole maintainer, and no successor is named. Support and bug reports go to the repository's issue tracker; no in-app support contact exists. The Learn-section links and evidence claims will be re-checked against their sources every six months, as a stated plan, not as a past practice. If the author cannot maintain the app, the repository is public and MIT-licensed, so anyone can fork it, but no handover is arranged.

GitHub Pages hosting being free does not make the service free. Hosting costs nothing; the author's time is the cost, and it is unmeasured. The distribution route is a direct link to the GitHub Pages URL. No referral partner, clinic, or community channel currently distributes the app, and no app store lists it. A smoker in Armenia or the diaspora finds the app only if someone shares the link. That is the adoption gap the paper leaves open: a community service cannot adopt a tool it cannot put in front of users, and this paper does not solve that problem.

The teen track, issue #7, is kept in the roadmap with a safeguarding paragraph, because removing it would hide a real population. In the Armenia Global Youth Tobacco Survey conducted in 2009, 6.1% of boys aged 13-15 currently smoked cigarettes [32]; issue #7 repeats that figure without a citation, and the paper cites the survey instead. Reactance is strongest with adolescents, where fear-based messaging can increase the behaviour it targets. The app as shipped has no login and therefore no age gate: a 14-year-old can open it today and walk into adult cessation content, including the generational reflection and the grandfathers line, with no age-appropriate content and no safeguarding. The intended age range is 18 and over, and the app does not enforce it. Any teen track must stay separate from the adult flow, with consent, age assurance, content governance, a named accountable person, youth co-design, and data separation, and the Future Work user study carries an age floor of 18. Until that governance exists, the teen track is a deferred item, not a delivered feature, and the app-wide disclaimer gap in §2.2 applies to teenagers first.

## 5. Conclusions

Azat is a small app for a large problem. Half the men in Armenia smoke. Tobacco kills more than 5,500 Armenians a year. The app answers with a tool that costs nothing to host, tracks nothing, works offline, speaks three languages, and refuses to scold. It was committed in one day: 10 commits, 15 files, 204,820 bytes, zero dependencies. Its design choices map to real effect sizes. If-then plans raised quit rates from 4.9% to 10.7% in McWilliams and colleagues' smoking meta-analysis. Gradual reduction matched abrupt quitting. Gain-framed messages were more persuasive overall in the O'Keefe and Jensen meta-analysis, by a small margin the review attributes to dental-hygiene messages, with no smoking-specific advantage established. Controlling language raised reactance, so the app contains none. In the same paragraph, the limit: the Cochrane review that supports its reminders also reports no effect for smartphone apps as a class, risk ratio 1.00 (95% CI 0.66 to 1.52; 5 studies, 3,079 participants, very low certainty). The ingredients have evidence; the assembled app has none. Design evidence is not effectiveness evidence, and the next study must close that gap with users, not with features.

The most useful observation from this build is not a feature. It is the failure. Four of ten commits fixed the service-worker cache, after the author's own phone kept running the old version. A health app that cannot get an update onto the user's phone is frozen at its first bug, and the fix is a release rule plus a version stamp a user can see. That observation comes from one build, found in the author's own use, and the paper claims no more for it.

### 5.1 Future work

Three follow-ups are practical, in this order. The first is the clinical linkage on the roadmap: close issue #5, the bridge to real-world help in Armenia, so the app can point a user to a quitline, a pharmacy, and NRT, the intervention with the strongest trial evidence in the literature at a risk ratio of 1.55 [23]. Linkage comes before the user study, because testing an intervention that is missing its most effective component would measure the wrong thing. The second is a feasibility and usability pilot, not an effectiveness trial. Recruitment runs through the Armenian community in Los Angeles (church, library, and community groups) and online through the repository, for adults aged 18 and over who smoke. Ethics approval and informed consent come first, with participant smoking-status data handled on device and no data leaving the phone. The sample is 20 to 30 participants, sized for usability and feasibility, not powered for cessation: the outcomes are task completion, time to first use, notification receipt by platform, and self-reported usefulness, not quit rates. Follow-up uses in-app check-ins plus an opt-in contact channel the participant chooses at consent, because the app as built has no accounts, no login, and no way to contact a user at three or six months. That opt-in channel changes the privacy architecture the paper presents as a core design strength, and the pilot must state that tension in its protocol rather than hide it. A community-reading step runs inside the pilot and before any effectiveness claim: named Armenian readers, in both dialects, reacting to the actual copy, including the grandfathers line and the generational reflection. The third is a release-discipline study across health PWAs: measure how many shipped health PWAs update correctly on a real phone after a content change, and report the stale-cache rate. Azat's own build-day experience was a stale-cache failure in the build-day release, found by the author in his own use. The field's rate is unknown, and it should not be.

### 5.2 Implications

A single author can ship a culturally specific, privacy-first cessation tool in a day on a stack one person can maintain, and can document every design choice against the published evidence. That does not show the tool helps anyone quit. Services and researchers who adopt this pattern should budget for linkage to real-world help and for a feasibility pilot with real users before claiming effects.

## Declarations

**Funding.** None. This work received no grant or sponsor support.

**Conflicts of interest.** The author declares no conflicts of interest and no industry affiliations of any kind. The author is an independent researcher.

**Data availability.** Every commit and issue analysed here is public at github.com/rtmalikian/azat-smokefree. The dataset extracted on 11 November 2026 (commit list as week5_commit_dataset.csv, plus the raw API JSON) and the supporting files deposited with this paper (codebook.md, feature-inventory.md, literature-extraction-sheet.md) are deposited in the paper's folder and will be deposited to Zenodo with the published version; the DOI will be added at publication. The live app is at https://rtmalikian.github.io/azat-smokefree/.

**Ethics.** This study is not human-subjects research. It used public software records only and involved no patient data. It makes no clinical recommendation to any individual reader.

**AI assistance.** An AI tool was used for literature searching, drafting support, and editing. The author reviewed the full text, verified the counts against the GitHub API extraction of 11 November 2026, and takes full responsibility for the content.

**Pre-submission peer review.** The draft received structured multi-agent pre-submission peer review under the author's published protocol. The human author reviewed every comment and is accountable for the final text.

**Licences.** The app is released under the MIT licence. The manuscript and the dataset are released under a Creative Commons Attribution 4.0 International (CC BY 4.0) licence.

**Author contributions.** The author designed the study, built the app, extracted and coded the data, and wrote the paper.

## References

1. World Health Organization. WHO global report on trends in prevalence of tobacco use 2000-2024 and projections 2025-2030. 6th ed. Geneva: World Health Organization; 2025.
2. Ministry of Health of Armenia, RTI International, United Nations Development Programme, Secretariat of the WHO Framework Convention on Tobacco Control, World Health Organization. The case for investing in WHO FCTC implementation in Armenia. Geneva: United Nations Interagency Task Force on the Prevention and Control of Noncommunicable Diseases; 2021.
3. Brehm JW. A theory of psychological reactance. New York: Academic Press; 1966.
4. Li Z, Shi J. Message effects on psychological reactance: meta-analyses. Hum Commun Res. 2026;52(1):38-52. doi:10.1093/hcr/hqaf016.
5. O'Keefe DJ, Jensen JD. The relative persuasiveness of gain-framed and loss-framed messages for encouraging disease prevention behaviors: a meta-analytic review. J Health Commun. 2007;12(7):623-644. doi:10.1080/10810730701615198.
6. Witte K, Allen M. A meta-analysis of fear appeals: implications for effective public health campaigns. Health Educ Behav. 2000;27(5):591-615. doi:10.1177/109019810002700506.
7. Whittaker R, McRobbie H, Bullen C, Rodgers A, Gu Y, Dobson R. Mobile phone text messaging and app-based interventions for smoking cessation. Cochrane Database Syst Rev. 2019;(10):CD006611. doi:10.1002/14651858.CD006611.pub5.
8. Free C, Knight R, Robertson S, Whittaker R, Edwards P, Zhou W, et al. Smoking cessation support delivered via mobile phone text messaging (txt2stop): a single-blind, randomised trial. Lancet. 2011;378(9785):49-55. doi:10.1016/S0140-6736(11)60701-0.
9. Fang Y, Zhang Z, Wang R, Yang B, Chen C, Nisa CF, et al. Effectiveness of eHealth smoking cessation interventions: a systematic review and meta-analysis. J Med Internet Res. 2023;25:e45111. doi:10.2196/45111.
10. Miller WR, Rollnick S. Motivational interviewing: helping people change. 3rd ed. New York: Guilford Press; 2013.
11. Ryan RM, Deci EL. Self-determination theory and the facilitation of intrinsic motivation, social development, and well-being. Am Psychol. 2000;55(1):68-78. doi:10.1037/0003-066X.55.1.68.
12. Bandura A. Self-efficacy: toward a unifying theory of behavioral change. Psychol Rev. 1977;84(2):191-215. doi:10.1037/0033-295X.84.2.191.
13. Malikian R, Maruthainar K, Stammers J, Wilding CP, Blunn GW. Four station knee simulator wear testing comparing titanium niobium nitride with cobalt chrome. J Bioeng Biomed Sci. 2013;3(3):125. doi:10.4172/2155-9538.1000125.
14. Karapetian S. "How do I teach my kids my broken Armenian?": a study of Eastern Armenian heritage language speakers in Los Angeles [dissertation]. Los Angeles: University of California, Los Angeles; 2014. https://escholarship.org/uc/item/7jq085nr
15. UNESCO. Atlas of the World's Languages in Danger. 3rd ed. Paris: UNESCO; 2010. ISBN 978-92-3-104095-5. Accessed 11 November 2026.
16. OpenPWA. Web Push on iOS and iPadOS (16.4+). Accessed 11 November 2026. https://openpwa.net/reference/notifications/ios-safari-push/
17. OpenPWA. Periodic Background Sync API. Accessed 11 November 2026. https://www.openpwa.net/reference/service-worker/periodic-background-sync/
18. Lindson N, Klemperer E, Hong B, Ordonez-Mena JM, Aveyard P. Smoking reduction interventions for smoking cessation. Cochrane Database Syst Rev. 2019;(9):CD013183. doi:10.1002/14651858.CD013183.pub2.
19. OpenPWA. Service worker lifecycle. Accessed 11 November 2026. https://www.openpwa.net/reference/service-worker/lifecycle/
20. OpenPWA. skipWaiting() and the update flow. Accessed 11 November 2026. https://www.openpwa.net/reference/service-worker/update-skipwaiting/
21. Nanmu. Why my content served by PWA service worker is not updating? 2020. Accessed 11 November 2026. https://nanmu.me/en/posts/2020/why-my-content-served-by-pwa-service-worker-not-updating/
22. World Health Organization. Tobacco: health benefits of smoking cessation. Geneva: World Health Organization; n.d. Available from: https://www.who.int/news-room/questions-and-answers/item/tobacco-health-benefits-of-smoking-cessation. Accessed 11 November 2026.
23. Hartmann-Boyce J, Chepkin SC, Ye W, Bullen C, Lancaster T. Nicotine replacement therapy versus control for smoking cessation. Cochrane Database Syst Rev. 2018;(5):CD000146. doi:10.1002/14651858.CD000146.pub5.
24. McWilliams L, Bellhouse S, Yorke J, Lloyd K, Armitage CJ. Beyond "planning": a meta-analysis of implementation intentions to support smoking cessation. Health Psychol. 2019;38(12):1059-1068. doi:10.1037/hea0000768.
25. Leonardi-Bee J, Jere ML, Britton J. Exposure to parental and sibling smoking and the risk of smoking uptake in childhood and adolescence: a systematic review and meta-analysis. Thorax. 2011;66(10):847-855. doi:10.1136/thx.2010.153379.
26. Gollwitzer PM, Sheeran P. Implementation intentions and goal achievement: a meta-analysis of effects and processes. Adv Exp Soc Psychol. 2006;38:69-119. doi:10.1016/S0065-2601(06)38002-1.
27. Haskins BL, Lesperance D, Gibbons P, Boudreaux ED. A systematic review of smartphone applications for smoking cessation. Transl Behav Med. 2017;7(2):292-299. doi:10.1007/s13142-017-0492-2.
28. Gollwitzer PM. Implementation intentions: strong effects of simple plans. Am Psychol. 1999;54(7):493-503. doi:10.1037/0003-066X.54.7.493.
29. Johnson D, Deterding S, Kuhn KA, Staneva A, Stoyanov S, Hides L. Gamification for health and wellbeing: a systematic review of the literature. Internet Interv. 2016;6:89-106. doi:10.1016/j.invent.2016.10.002.
30. Sifat M, Hébert ET, Ahluwalia JS, Businelle MS, Waring JJC, Frank-Pearce SG, Bryer C, Benson L, Madison S, Planas LG, Baranskaya I, Kendzor DE. Varenicline combined with oral nicotine replacement therapy and smartphone-based medication reminders for smoking cessation: feasibility randomized controlled trial. JMIR Form Res. 2023;7:e48857. doi:10.2196/48857.
31. Schick RS, Kelsey TW, Marston J, Samson K, Humphris GW. MapMySmoke: feasibility of a new quit cigarette smoking mobile phone application using integrated geo-positioning technology, and motivational messaging within a primary care setting. Pilot Feasibility Stud. 2017;4:19. doi:10.1186/s40814-017-0165-4.
32. Global Youth Tobacco Survey. Armenia (ages 13-15) Global Youth Tobacco Survey (GYTS) fact sheet. 2009. Accessed 20 December 2026.

