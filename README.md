# 📄 Download the full article — PDF

[![Download PDF](https://img.shields.io/badge/Download-PDF-red?style=for-the-badge)](https://github.com/rtmalikian/azat-smoking-cessation-pwa/raw/main/week5-azat-smoking-cessation-pwa.pdf)

**[Click here to download the PDF](https://github.com/rtmalikian/azat-smoking-cessation-pwa/raw/main/week5-azat-smoking-cessation-pwa.pdf)**

One click, no sign-up, no paywall.

# Azat: Building a Shame-Free Smoking-Cessation Progressive Web App for Armenia: A Single-Case Design Report

Raphael T. Malikian, MBBS, BSc, family medicine residency, Independent Researcher, Palmdale, California, USA. Email: rtmalikian@gmail.com. ORCID: [0009-0008-4326-4205](https://orcid.org/0009-0008-4326-4205). GitHub: github.com/rtmalikian.

Article page: https://rtmalikian.github.io/azat-smoking-cessation-pwa/

Zenodo preprint, version 3 published 30 December 2026. Version DOI: [10.5281/zenodo.25814602](https://doi.org/10.5281/zenodo.25814602). All-versions DOI: [10.5281/zenodo.25577999](https://doi.org/10.5281/zenodo.25577999). Record: https://zenodo.org/records/25814602. First Contact. 2026;1(3):443–458. Licence: CC BY 4.0.

## Summary

**Introduction.** In Armenia 24.3% of adults smoke, 51.7% of men, and tobacco kills more than 5,500 people a year. Most anti-smoking messages threaten or shame; a 2026 meta-analysis of 33 studies found forceful language raises reactance.

**Methods.** This single-case design report describes Azat, a free, trilingual, offline-first smoking-cessation app for Armenia. The empirical base is the public GitHub record: 10 commits, the file tree, and 7 open issues. Features were counted from the source code, and every evidence claim was checked against its source.

**Results.** Created 13 October 2026; 10 commits landed that day across 15 files and 204,820 bytes, spanning about 6 hours 31 minutes. Four of the 10 commits bumped the service-worker cache version. The app carries a quit-plan wizard, SOS tools, 8 triggers, 18 visible trophies and 13 hidden lore trophies (12 lore eggs plus 1 explorer egg). Two corrections: the reactance meta-analysis covers 33 studies, not 53, and the Cochrane review behind text messaging (risk ratio 1.54) found no effect for smartphone apps (risk ratio 1.00, 95% CI 0.66 to 1.52; 5 studies, 3,079 participants, very low certainty).

**Conclusions.** Azat is a design report, not an effectiveness study. No user has been studied and no quit rate has been measured. Its design choices map to real effect sizes, but the ingredients have evidence; the assembled app has none. The cache failure is an observation from one build, identified during initial use of that build, not a general rule.

---

## Key numbers

- Condensed two-column journal version 3: 16 pages, First Contact 2026;1(3):443–458.
- Manuscript source: 10,354 words including references and appendices.
- Version DOI 10.5281/zenodo.25814602; licence CC BY 4.0, open access.

## Files in this repo

- CITATION.cff
- LICENSE
- README.md
- codebook.md
- commits_azat.json
- feature-inventory.md
- figures
- index.html
- issues_azat.json
- literature-extraction-sheet.md
- readme_azat.json
- repo_azat.json
- tree_azat.json
- week5-azat-smoking-cessation-pwa.md
- week5-azat-smoking-cessation-pwa.pdf
- week5_commit_dataset.csv
- figures/Figure-1.png
- figures/Figure-2.png
- figures/Figure-3.png

## Citation

Malikian RT. Azat: Building a Shame-Free Smoking-Cessation Progressive Web App for Armenia: A Single-Case Design Report. First Contact. 2026;1(3):443–458. Preprint. Zenodo. Version DOI: 10.5281/zenodo.25814602. All-versions DOI: 10.5281/zenodo.25577999.

## Version history

- Version 3 (30 December 2026): condensed corrected version; redundant and personal material removed, main text shortened to journal length, two-column journal format. Scientific findings and conclusions unchanged. Version DOI: 10.5281/zenodo.25814602.
- Earlier version DOI: 10.5281/zenodo.25812940.

## Licence

CC BY 4.0. See LICENSE.

---

# Full article text

# Azat: Building a Shame-Free Smoking-Cessation Progressive Web App for Armenia: A Single-Case Design Report

**Running head:** AZAT: A SMOKING-CESSATION PWA FOR ARMENIA

**Author:** Raphael T. Malikian, MBBS BSc (Hons)

**Affiliation:** Independent Researcher, Palmdale, California, USA

**Corresponding author:** Raphael T. Malikian. Email: rtmalikian@gmail.com. GitHub: github.com/rtmalikian

**ORCID:** 0009-0008-4326-4205

**Article type:** Single-case design report

**Keywords:** smoking cessation; progressive web app; Armenia; psychological reactance; implementation intentions; gamification; single-case design

---

## Abstract

**Introduction.** In Armenia 24.3% of adults smoke, 51.7% of men, and tobacco kills more than 5,500 people a year. Most anti-smoking messages threaten or shame; a 2026 meta-analysis of 33 studies found forceful language raises reactance.

**Methods.** This single-case design report describes Azat, a free, trilingual, offline-first smoking-cessation app for Armenia. The empirical base is the public GitHub record: 10 commits, the file tree, and 7 open issues. Features were counted from the source code, and every evidence claim was checked against its source.

**Results.** Created 13 October 2026; 10 commits landed that day across 15 files and 204,820 bytes, spanning about 6 hours 31 minutes. Four of the 10 commits bumped the service-worker cache version. The app carries a quit-plan wizard, SOS tools, 8 triggers, 18 visible trophies and 13 hidden lore trophies (12 lore eggs plus 1 explorer egg). Two corrections: the reactance meta-analysis covers 33 studies, not 53, and the Cochrane review behind text messaging (risk ratio 1.54) found no effect for smartphone apps (risk ratio 1.00, 95% CI 0.66 to 1.52; 5 studies, 3,079 participants, very low certainty).

**Conclusions.** Azat is a design report, not an effectiveness study. No user has been studied and no quit rate has been measured. Its design choices map to real effect sizes, but the ingredients have evidence; the assembled app has none. The cache failure is an observation from one build, identified during initial use of that build, not a general rule.

---

## 1. Introduction

Armenia has a smoking problem shaped like a cliff. The World Health Organization's 2025 trends report puts current tobacco smoking among Armenian adults aged 15 and older at 24.3% in 2024 [1]. The average hides the split: 51.7% of men smoke, against 1.9% of women [1]. One man in two. The United Nations investment case for tobacco control in Armenia, published in November 2021, puts the toll at more than 5,500 deaths a year, close to 20% of all deaths in the country [2]. The burden is heavy, male, and early.

The usual response to numbers like these is a warning, and the record gives reason to doubt the method. Reactance theory, stated by Brehm in 1966, predicts that a message felt as a threat to freedom produces motivation to restore that freedom, often by doing the threatened thing [3]. Li and Shi, in a 2026 meta-analysis of 28 articles and 33 studies with 146 effect sizes, found that high freedom-threatening language raised anger (r = .21), negative cognitions (r = .17), and overall psychological reactance (r = .20) compared with lower-threat language [4]. Fear without a path to act backfires, but the fear-appeal evidence cuts both ways: strong fear appeals paired with high-efficacy messages produced the greatest behaviour change, while strong fear appeals paired with low-efficacy messages produced the greatest defensive responses [6]. Azat therefore pairs no fear with high efficacy: it gives the user tools first and never threatens. That is the design problem: how to build a cessation tool for a population where half the men smoke, without telling half the men what to do.

The mobile evidence cuts both ways, and the paper reports both cuts. Whittaker and colleagues, in a Cochrane review of 26 studies and 33,849 participants, found moderate-certainty evidence that automated text messaging raises quit rates by 50% to 60% over minimal support (risk ratio 1.54, 95% CI 1.19 to 2.00; 13 studies, 14,133 participants in that comparison) [7]. But the same Cochrane review found no evidence that smartphone apps improve quitting: five studies, 3,079 participants, risk ratio 1.00 (95% CI 0.66 to 1.52), very low certainty [7]. A later meta-analysis of eHealth cessation interventions reached a similar split: apps helped in the short term and not in the long term [9]. Azat is an app. That fact sits at the centre of this paper.

Azat, Armenian for "free", is a static progressive web app in English, Russian, and casual Eastern Armenian, built for Armenia. It has no login, no accounts, and no tracking. All data stays in the browser, in two localStorage keys (`azat-v1` for app state, `azat-notify` for notification settings), and the app is hosted on GitHub Pages, so "no server" means no application server, not no server at all (see §2.2). It works offline and costs nothing to host or use. The design bets are explicit: gain-framed copy, motivational-interviewing style reflection instead of instruction [10], self-determination theory’s three needs of autonomy, competence, and relatedness [11], small wins and trophies to build self-efficacy [12], and Armenian cultural pride instead of stigma.

### 1.1 Purpose of the paper

This paper is a single-case design report: one build, by one author, on one day, with no users studied. "Shame-free" is used throughout as a design intent, meaning the app is designed to avoid shaming language, not as a measured property: no user data exists on shame or stigma.

Three questions follow.

**RQ1.** What did the commit record show the single-day build produced, in concrete features and code, and what does it show about how it was built?

**RQ2.** How does each design choice map to published evidence, and where does the evidence run thin?

**RQ3.** What does the service-worker cache failure show about shipping a health PWA, and what must change before the app can claim effects?

### 1.2 The diaspora and the language

The claim is narrowed to Armenia: no published smoking-prevalence figure for Armenians in the diaspora was found, and no diaspora community member has read or tested the app. The population numbers in this paper are all from Armenia, and §4.5 carries the dialect limitation.

## 2. Methods

### 2.1 Data source and extraction

Data came from the GitHub REST API on 11 November 2026. The repository rtmalikian/azat-smokefree had a single committer working by direct commits, so the study used the repository's commit history as its primary source. All 10 commits were fetched and read in full, including messages and timestamps. The file tree, open issues, and repository metadata were fetched through the same API. Detail is in Appendix A.

The live app was checked on 11 November 2026, covering loading, the manifest, and the about page; it did not cover completing the quit wizard, running a timer, or triggering an egg. A headless desktop-Chrome check confirmed the manifest fields and the azat-v5 cache, but service-worker registration could not be tested in that sandboxed run, and no install steps were tested on a real phone, on Android or iPhone. The source files were fetched the same day and read in full (Appendix A). A dataset snapshot is deposited with the published version; see Declarations.

### 2.2 Feature inventory and privacy audit

App features were counted from the source code, not from the README, under the rule in feature-inventory.md, deposited with this paper: a feature counts when the code that implements it exists in the fetched files. Trophies, lore eggs, and triggers are counted as entries in their registries in js/data.js and js/eggs.js. The README’s evidence table was treated as a claim to verify, not as a source, and two corrections resulted (see §3.5).

The privacy claim was audited at the code level on 11 November 2026, listing every network call and external asset in the fetched files. The result: the app makes no network call to any external host. There is no `fetch()` to an external host, no `XMLHttpRequest`, and no analytics or telemetry call. All scripts, styles, icons, and the manifest are same-origin files; the Learn cards carry source URLs as links the user can tap, and the app does not fetch them. User state sits in two localStorage keys (`azat-v1` for app state, `azat-notify` for notification settings), and the settings screen offers data export and full deletion. The app is hosted on GitHub Pages, which is a server and logs requests, so the paper states "no application server (hosted on GitHub Pages)" wherever the claim appears. Web Push is scaffold only: `VAPID_PUBLIC_KEY` is null and `subscribePush()` throws unless a key is set, so no push subscription can be created as shipped. No Capacitor code exists in the tree; the Capacitor port is a README-described plan, not a feature.

The app carries no app-wide "general information, not medical advice" notice; the about page carries one line, "A personal story, for medical guidance, please talk to your doctor", in all three languages. Adding an app-wide disclaimer is on the roadmap (§3.6). The Armenian copy is casual Eastern Armenian; exhibited lines are in Appendix A, and the Legends codex explains each lore reference in all three languages.

### 2.3 Evidence selection

The evidence mapping in §4.2 is an author-selected mapping, not a systematic review. The selection method is stated honestly: the starting set was the app's README evidence table, and additional sources were selected from the tobacco-control and behaviour-change literature. No database search, no date limits, and no inclusion criteria were set in advance. That method biases the mapping toward supportive sources, and §4.5 names the direction.

A contrary-evidence search was run on 11 November 2026, covering fear appeals, app-based cessation, and local or push notifications. The fear-appeal finding above cuts against a flat "fear always backfires" reading [6]. No trial isolating local or push notifications as a cessation intervention was found: the nearest work tested smartphone medication reminders (N = 34) [27] and an app using pushed notifications as one component (n = 8) [28]. Neither supports a notification effect size. The full record is in Appendix A.

### 2.4 Commit coding

Commits were coded by theme from their messages, under one deterministic rule in codebook.md, deposited with this paper: the primary code is the first clause of the commit message, before the first semicolon, and cache-bump counts are reported separately. The coder is the author of the commits and no second coder exists, so theme counts are a single-coder classification, not an independent judgement (§4.5).

### 2.5 Ethics and consent

This study used public software records only: no patient data, no clinical records, and no private messages. It makes no clinical recommendation to any reader; the health facts it reports are published findings, cited to their sources.

Personal and family health details in the application’s about page are withheld from this paper, and no personal anecdote is reported. No consent record exists for publishing a family member’s health details; obtaining one, or removing the details from the application, is an open governance item and is not claimed as done.

No reporting checklist for trials, reviews, or observational studies fits a design study of a software artefact. The paper states its limits in §4.5.

## 3. Results

### 3.1 The repository in numbers

At extraction on 11 November 2026, the repository had been created 13 October 2026, last pushed 13 October 2026, and has not changed since. It had a single committer, so the record contains no independent review trail. Table 1 summarises the repository; GitHub’s reported size includes git objects and history, which is why it exceeds the measured file tree.

**Table 1.** The Azat repository at extraction, 11 November 2026.

| Item | Count or value |
|---|---|
| Commits to rtmalikian/azat-smokefree | 10, all 13 October 2026 |
| Open issues | 7, all contributor-opportunity roadmap issues |
| Files in the tree | 15 (plus directory entries in the tree) |
| Total file size (measured from tree) | 200 KB (204,820 bytes) |
| Repository size (as reported by GitHub) | 277 KB |
| Topics | 14 |
| Dependencies | 0 |
| Build step | None |
| Accounts, login, tracking | None |

### 3.2 The build day

All 10 commits landed on 13 October 2026, between 03:29 and 10:00 UTC by commit timestamp, a span of about 6 hours 31 minutes, in two clusters separated by a gap of about 5 hours 54 minutes (Figure 1; commit-by-commit Table 2 in Appendix B).

![Figure 1](figures/Figure-1.png)

**Figure 1.** Azat build day: 10 commits on 13 October 2026, 03:29 to 10:00 UTC, in two clusters separated by a gap of about 5 hours 54 minutes. Colours mark the primary theme of each commit (first clause of the message).

Three patterns stand out. First, the app shipped whole: the second commit, one minute after the first, already carried the trilingual interface, the SOS tools, the trophies, and the reminders. Second, accessibility came third, 7 minutes 33 seconds after the first commit, before the content work. Third, the record shows two clusters, and the gap between them is uninterpretable: no record distinguishes a break from offline drafting or testing. The paper does not read the gap as two sessions.

Theme counts, by the first-clause rule: docs 2, build 1, accessibility 1, content 5, service worker 1. Three commits touched both content and the service worker (commits 8, 9, 10), and the cache version was bumped in 4 of the 10 commits: the cache is the single most revisited part of the build. Commit timestamps record when code was pushed, not when it was written, so the span is a commit span, not a build time, and pre-commit drafting time is unobserved.

### 3.3 What the app is

Azat is a static PWA with no dependencies and no build step; install steps were not tested on a real phone, on Android or iPhone, so the paper reports the manifest fields, not a tested install (Appendix C). On iPhone there is no install prompt, and iOS Web Push is available only for installed PWAs on iOS and iPadOS 16.4 and later, and only after a user tap [13].

Notifications are local, driven by page timers, the service worker, and Periodic Background Sync, with a Web Push scaffold ready for a later phase (Appendix C). Periodic Background Sync is Chromium-only and does not exist in Firefox or Safari [14], so an iPhone user gets page-timer reminders only, and the reminders cannot reach a user who has not opened the app in days; roadmap issue #1 concedes they are not true background reminders.

The codebase is small and its shape is informative (Appendix C, Table 3 and Figure 2). Content and language data alone, js/data.js plus js/i18n.js, are 85,044 bytes, 41.5% of the whole codebase. More than two-fifths of the codebase is words: the intervention is the copy, the plans, the reflections, and the lore, and the code exists to carry them.

The features, counted from the source code under the rule in §2.2, are as follows. The quit-plan wizard lets a user quit completely or cut down gradually, set a quit date, name triggers, and receive auto-generated if-then plans; the choice between the two paths rests on the Cochrane comparison, which found neither approach superior (risk ratio 1.01 across 22 studies and 9,219 participants) [15]. The craving SOS offers the 4 Ds (delay, deep breathe, drink water, do something else), 4-7-8 breathing, a three-minute urge-surfing exercise, and a call to a support person named in settings. A guided reflection, "Why do I smoke?", includes a generational question about whether the men in the family smoked. An Ararat visualisation clears smoke from Mount Ararat as smoke-free days grow. A trigger mapper covers eight triggers (morning coffee, alcohol and celebrations, friends, after meals, stress, work breaks, boredom, driving) with a coping strategy for each. Exercises cover reasons, a money calculator, a values affirmation, and a support buddy. The Learn section gives 8 short facts, each with a linked source. The trophy system carries 18 achievements, including the Ararat trophy at 100 days, and 13 hidden lore trophies behind tap spots and typed triggers, tracked in a Legends codex.[^trophies]

[^trophies]: The trophy reconciliation: 12 lore eggs plus 1 explorer egg equals 13 hidden trophies; 18 visible achievements plus 13 hidden equals 31 rewards in all.

Support and bug reports go to the repository’s issue tracker; no in-app support contact exists (§4.6).

### 3.4 The service-worker cache failure

The service worker, sw.js, is 2,713 bytes; its logic and the four separate update steps (update check, install, activation, client takeover) are set out in Appendix D [16][17]. A page already open keeps running the old shell until it reloads [16], and the app forces an update check on every page load: js/app.js calls `r.update()` on boot.

That is what happened on the build day. A device running the initial build continued to run pre-egg code because the cache name had stayed at azat-v1 while the eggs shipped. Four commits then chased the fix: v2 at 09:51, which also added eggs.js to the precache list; v3 at 09:55; v4 at 09:58, whose message says the app "self-updates on new releases"; and v5 at 10:00, alongside the explorer egg. The shipped code does attempt to self-update: on every page load the app forces an update check, and when a new worker takes control it shows an "update found" toast and reloads once into it. What v4 changed was the cache name, which is what the forced check detects. The correction strengthens the observation: the app does attempt to self-update, and the stale-cache failure happened anyway. The failure was identified during initial use on the builder’s device, not by a test, and the fix took about nine minutes once found. Intermediate versions were not separately verified on a phone, and there have been no commits since 13 October 2026. Prior accounts of the same failure in shipped PWAs describe the same shape [18]. Section 4.3 reports this as an observation from one build, not as a general rule.

### 3.5 Evidence verification

The evidence base for the app's factual claims, checked claim by claim, is in Appendix E (Table 5). Two corrections in that table deserve a sentence each, and they are stated here because they change what the app may claim.

The first correction concerns the reactance meta-analysis. The app’s README describes it as a meta-analysis of 53 studies. The source is 28 articles holding 33 studies and 146 effect sizes [4]; 53 is the count of effect sizes for the overall reactance outcome (k = 53), not the count of studies. The paper uses the corrected figures throughout. The second concerns the app evidence itself. Text-message programmes raise quit rates by 50% to 60% (risk ratio 1.54) [7], and the same review reports that smartphone apps showed no effect on quitting: risk ratio 1.00 across five studies [7]. Azat is an app, not a text programme. Its reminders are local notifications, which resemble texts in form and differ in evidence. The paper keeps both halves of that finding in view.

### 3.6 The roadmap

Seven issues are open, all contributor opportunities and all still open at extraction (Appendix F, Figure 3 and Table 6).

The issue the evidence most supports is issue #5, the bridge to real-world help: it would connect the app to NRT at a risk ratio of 1.55 [20] and the text programmes at 1.54 [7]. It also needs real-world partners in Armenia, which a single developer cannot conjure from a repository, so its "good first issue" label is justified only for the content part of the work. Which roadmap items fit the current stack is answered in §4.3. An app-wide general-information notice also belongs on the roadmap, though it has no issue number yet (see §2.2).

## 4. Discussion

### 4.1 What the design gets right

Three choices are easy to defend, and each ties to a number in Table 4 (Appendix G): the user chooses between quitting outright and cutting down gradually, at no expected cost in effect [15]; the app generates if-then plans from the user’s own triggers [21][23]; and the app refuses the scolding register, because high freedom-threatening language raised anger and negative thoughts with correlations near .2 [4]. Fear works when paired with efficacy [6], so the choice is efficacy without fear, not fear avoided out of principle. One limit sits inside the plan mechanism: the generator cycles three canned responses (walk, breath, water) across triggers, so the "then" is less specific than the literature’s if-then plans.

The privacy argument stops at the server. The disclosure risk that matters most is the phone itself: milestone notifications appear on a lock screen where a spouse, parent, or child can read them, the icon and trophies sit on a home screen a family member may pick up, and the SOS tool asks the user to call a support person, telling another human being, in real time, that the user smokes and is craving. Issue #3 would expose smoking status to other users. A shared device has no separate profile, and nothing in the app hides it from someone holding the phone. For a woman who hides her smoking from her household, or a teenager whose parents check the phone, that exposure is the reason not to install the app at all. The paper records it as a limit, not as a solved problem.

### 4.2 Design-rationale map

Table 4 (Appendix G) is the paper's answer to RQ2. It sits with the Discussion in the appendices because it maps other people's effect sizes onto this app's design choices, and that mapping generates hypotheses to test, not findings. The commercial app market is thin on evidence: Haskins and colleagues found that only 2 of the top 50 smoking cessation apps in the app stores had any scientific support [24]. The headline rows are these. No controlling language rests on the reactance meta-analysis of 33 studies [4]. Gain-framed copy rests on a small overall difference (r = .03 across 93 studies) that the review attributes to dental-hygiene messages, with no smoking-specific advantage (12 studies, r = .02, 95% CI -.053 to .092) [5]; framing is retained as a register choice, not as a proven cessation effect. The strongest cessation evidence, NRT at a risk ratio of 1.55 (95% CI 1.49 to 1.61; 133 trials, 64,640 participants) [20], is the one the app cannot yet deliver, because the bridge to real-world help (issue #5) is still open. Design-rationale rows with no effect size claimed are in Table 4, section B.

### 4.3 The cache as an observation, and the stack's ceiling

Four of ten commits fixed the service-worker cache: a lot of a build day for a 2,713-byte file, reported here as the most useful observation from this build, not as a finding. A stale-cache failure identified during initial use of the build-day release cannot support a rule any PWA team can adopt, and the paper does not present it as such. The failure mode is a known pitfall, not a novelty: a PWA’s update path is part of its intervention, and the update only reaches the user when the worker’s own bytes change [16][17][18]. The cross-PWA generalisation belongs in Future Work (§5.1), where a release-discipline study can test whether the failure is common.

The release rule Azat now follows is a proposal, not a verified practice. Bump the cache name on every release. Add every new file to the precache list in the same commit. Delete old caches on activation, which sw.js already does. Verify the update on a real Android phone and a real iPhone, reading the version in the app rather than looking at a desktop browser. The project will adopt one automated guard, a visible version stamp showing the installed cache version (azat-v5); that guard is not implemented yet, and the paper does not claim it is.

The same commits show the stack’s ceiling. The intervention lives in three single files (js/app.js, js/data.js, js/i18n.js), with no modules, no tests, and a manual release checklist. Issue #2 and issue #6 fit as content and timers; issue #5 fits as static links. Issue #1 does not fit: a Web Push backend needs a server and ongoing operation, contradicts "no application server" and "costs nothing to host", and changes the privacy position. Issue #3 does not fit: quit-buddy circles need accounts, messaging, and moderation, which the architecture deliberately lacks. Issue #4 does not fit and is reframed as a long-term research question: no small model has been shown to counsel in Armenian, and no check exists for motivational-interviewing fidelity or unsafe advice. A five-file app with no build step is easy for one person to hold in their head, and it is also a codebase with no tests, no modules, and no second maintainer.

### 4.4 Culture as a hypothesis, not a mechanism

The lore eggs look like decoration. The design predicts they are mechanism, through self-determination theory [11]: autonomy, because the user picks the path, the pace, and the reasons; competence, because small wins, streaks, and trophies build the sense that quitting is something the user can do [12]; and relatedness, because the lore and the Ararat visualisation tie quitting to a shared identity instead of a private shame. The gamification review gives that bet a cautious number: across 19 papers, positive effects in 59% of assessed cases (n = 22 of 37) and neutral or mixed effects in 41% (n = 15 of 37), with mostly moderate or lower quality evidence [26]. The bet is plausible. It is not proven (Appendix G).

The prediction is a hypothesis, and two limits keep it one. First, no Armenian reader, smoker or former smoker, in Armenia or the diaspora, has been quoted, surveyed, or reported as having seen the app; the paper’s data is a commit history and contains no user voice. Second, the combination problem: even if every ingredient worked alone, no evidence exists that they work together, in this order, in this app, for Armenian men who smoke. Future Work adds a community-reading step before any effectiveness claim.

The grandfathers line carries a pride and shame edge. "Our grandfathers crossed mountains, you can cross one craving" also sets a test: your grandfathers endured, so what is wrong with you that you cannot quit? That is a shame frame with a proud face, and for a man who has tried and failed to quit it can cut the other way. The same problem sits in "did the men in your family smoke?", where the answer may be painful; the reflection flow offers a reframe and "Prefer not to say", but neither is a response to grief. Whether the choice to skip them is enough is a question for the community-reading step, not for this paper to settle.

Women who smoke are the users the app speaks to least. The 1.9% figure for Armenian women is an Armenia figure, and no diaspora figure for women is given. No woman is ever addressed as a user; every cultural voice in the app is male. In the community a woman who smokes hides it far more carefully than a man does, and a shame-free tool is arguably most needed by her. As written, the app speaks to her in her grandfather’s voice and never speaks to her at all, and it offers a smoker who must keep her smoking secret from her own household nothing yet: no discreet mode exists. That is recorded here and in §4.5 as a gap.

### 4.5 Limitations, bias by bias

Each paragraph names one bias, the design choice it comes from, and the direction it pushes the result.

**Self-report of the commit record.** Commit messages are the author’s own post-hoc self-report, so the RQ1 record is single-source. The direction is toward a tidy narrative: the build looks more coherent and intentional than it was.

**Single-author coding.** The coder is the author of the commits, with no second coder in either round. The direction is toward the author’s own framing of his work.

**Unobserved pre-commit time.** The paper reports a commit span, not a build time. The direction is toward understating the true build time: "built in a single day" is a fact about the pushes, not about the work.

**Purposive evidence selection.** The mapping in Table 4 is author-selected from the README evidence table plus sources the author already knew. The direction is toward supportive sources: the strongest contrary finding, risk ratio 1.00 for apps, surfaced only because it sat in the same review as a supportive finding.

**The uninterpretable gap.** The 5-hour-54-minute gap between commit clusters is data; no record distinguishes a break from offline drafting, testing, or writing done before the first commit, so the paper does not read it as two sessions.

**Author-position bias.** The author is the builder, the subject, and the analyst. The direction is toward overstating the cache lesson and the design’s coherence.

**No user data.** No user has been studied, no quit rate has been measured, and no usability data exists. Every claim in this paper is about the build, not about quitting, and any reader who takes Table 4 as proof the app works has misread it.

**Language and dialect bias.** The app is written in casual Eastern Armenian, with English and Russian interfaces. The direction is toward excluding Western Armenian speakers and diaspora members who read no Armenian. No diaspora community member has read or tested the app, so the size of that exclusion is unmeasured.

**Publication bias in the cited reviews.** Published reviews skew toward positive results, so the quoted effects, including risk ratio 1.54 for text messaging and odds ratio 1.70 for if-then plans, may be inflated relative to the true effects.

The repository has had no commits since 13 October 2026, so the roadmap in §3.6 is a plan, not progress. The paper describes a cessation tool; it does not advise any reader to quit in any particular way and does not recommend any medication. The app’s link to real-world help is an open issue, not a delivered feature.

### 4.6 Maintenance, support, and distribution

The repository was last pushed 13 October 2026 and has not changed since. The maintainer is the author, sole maintainer, and no successor is named. Support and bug reports go to the issue tracker; no in-app support contact exists. Learn-section links and evidence claims will be re-checked every six months, as a stated plan, not a past practice. The repository is public and MIT-licensed, so anyone can fork it, but no handover is arranged. Hosting costs nothing; the author’s time is the cost, and it is unmeasured. Distribution is a direct link to the GitHub Pages URL: no referral partner, clinic, or community channel distributes the app, and no app store lists it. That adoption gap is left open.

The intended age range is 18 and over, and the app does not enforce it: the teen track (issue #7) is deferred pending safeguarding governance, set out in Appendix F.

## 5. Conclusions

Azat is a small app for a large problem. Half the men in Armenia smoke, and tobacco kills more than 5,500 Armenians a year. The app answers with a tool that costs nothing to host, tracks nothing, works offline, and refuses to scold. It was committed in one day: 10 commits, 15 files, 204,820 bytes, zero dependencies. Its design choices map to real effect sizes: if-then plans raised quit rates from 4.9% to 10.7% in McWilliams and colleagues’ smoking meta-analysis, gradual reduction matched abrupt quitting, and controlling language raised reactance, so the app contains none. In the same paragraph, the limit: the Cochrane review that supports its reminders also reports no effect for smartphone apps as a class, risk ratio 1.00 (95% CI 0.66 to 1.52; 5 studies, 3,079 participants, very low certainty). The ingredients have evidence; the assembled app has none. Design evidence is not effectiveness evidence, and the next study must close that gap with users, not with features.

The most useful observation from this build is the failure. Four of ten commits fixed the service-worker cache, after a device running the initial build kept running the old version. A health app that cannot get an update onto the user's phone is frozen at its first bug, and the fix is a release rule plus a version stamp a user can see. That observation comes from one build, identified during initial use, and the paper claims no more for it.

### 5.1 Future work

Three follow-ups are practical, in this order. First, close issue #5, the bridge to real-world help in Armenia, so the app can point a user to a quitline, a pharmacy, and NRT, the intervention with the strongest trial evidence at a risk ratio of 1.55 [20]. Linkage comes before the user study, because testing an intervention missing its most effective component would measure the wrong thing. Second, a feasibility and usability pilot, not an effectiveness trial, for adults aged 18 and over who smoke, with ethics approval and informed consent first. The sample is 20 to 30 participants, sized for usability and feasibility, not powered for cessation; outcomes are task completion, time to first use, notification receipt by platform, and self-reported usefulness, not quit rates. Follow-up needs an opt-in contact channel chosen at consent, because the app has no accounts; that channel changes the privacy architecture, and the pilot must state that tension in its protocol. A community-reading step runs inside the pilot: named Armenian readers, in both dialects, reacting to the actual copy. Third, a release-discipline study across health PWAs, measuring how many update correctly on a real phone after a content change. Azat’s build-day experience was a stale-cache failure identified during initial use. The field’s rate is unknown, and it should not be.

### 5.2 Implications

A single author can ship a culturally specific, privacy-first cessation tool in a day and document every design choice against the published evidence. That does not show the tool helps anyone quit. Services adopting this pattern should budget for linkage to real-world help and a feasibility pilot with real users before claiming effects.

## Declarations

**Funding.** None. This work received no grant or sponsor support.

**Conflicts of interest.** The author declares no conflicts of interest and no industry affiliations of any kind. The author is an independent researcher.

**Data availability.** Every commit and issue analysed here is public at github.com/rtmalikian/azat-smokefree. The dataset extracted on 11 November 2026 (commit list as week5_commit_dataset.csv, plus the repository API JSON snapshots) and the supporting files deposited with this paper (codebook.md, feature-inventory.md, literature-extraction-sheet.md) accompany the published version. The live app is at https://rtmalikian.github.io/azat-smokefree/.

**Ethics.** This study is not human-subjects research. It used public software records only and involved no patient data. It makes no clinical recommendation to any individual reader.

**AI assistance.** An AI tool was used for literature searching, drafting support, and editing. The author reviewed the full text, verified the counts against the GitHub API extraction of 11 November 2026, and takes full responsibility for the content.

**Pre-submission peer review.** The draft received structured multi-agent pre-submission peer review. The human author reviewed every comment and is accountable for the final text.

**Licences.** The app is released under the MIT licence. The manuscript and the dataset are released under a Creative Commons Attribution 4.0 International (CC BY 4.0) licence.

**Author contributions.** The author designed the study, built the app, extracted and coded the data, and wrote the paper.

**Version history.** Version 3, 30 December 2026, condensed the main text and moved audit detail to appendices after the References; no scientific findings, headline numbers, or conclusions were changed.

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
11. Ryan RM, Deci EL. Self-determination theory and the facilitation of intrinsic motivation, social development, and well-being. Am Psychol. 2000;55(1):68-78. <span style="white-space:nowrap">doi:10.1037/0003-066X.55.1.68.</span>
12. Bandura A. Self-efficacy: toward a unifying theory of behavioral change. Psychol Rev. 1977;84(2):191-215. doi:10.1037/0033-295X.84.2.191.
13. OpenPWA. Web Push on iOS and iPadOS (16.4+). Accessed 11 November 2026. https://openpwa.net/reference/notifications/ios-safari-push/
14. OpenPWA. Periodic Background Sync API. Accessed 11 November 2026. https://www.openpwa.net/reference/service-worker/periodic-background-sync/
15. Lindson N, Klemperer E, Hong B, Ordonez-Mena JM, Aveyard P. Smoking reduction interventions for smoking cessation. Cochrane Database Syst Rev. 2019;(9):CD013183. doi:10.1002/14651858.CD013183.pub2.
16. OpenPWA. Service worker lifecycle. Accessed 11 November 2026. https://www.openpwa.net/reference/service-worker/lifecycle/
17. OpenPWA. skipWaiting() and the update flow. Accessed 11 November 2026. https://www.openpwa.net/reference/service-worker/update-skipwaiting/
18. Nanmu. Why my content served by PWA service worker is not updating? 2020. Accessed 11 November 2026. https://nanmu.me/en/posts/2020/why-my-content-served-by-pwa-service-worker-not-updating/
19. World Health Organization. Tobacco: health benefits of smoking cessation. Geneva: World Health Organization; n.d. Available from: https://www.who.int/news-room/questions-and-answers/item/tobacco-health-benefits-of-smoking-cessation. Accessed 11 November 2026.
20. Hartmann-Boyce J, Chepkin SC, Ye W, Bullen C, Lancaster T. Nicotine replacement therapy versus control for smoking cessation. Cochrane Database Syst Rev. 2018;(5):CD000146. doi:10.1002/14651858.CD000146.pub5.
21. McWilliams L, Bellhouse S, Yorke J, Lloyd K, Armitage CJ. Beyond "planning": a meta-analysis of implementation intentions to support smoking cessation. Health Psychol. 2019;38(12):1059-1068. doi:10.1037/hea0000768.
22. Leonardi-Bee J, Jere ML, Britton J. Exposure to parental and sibling smoking and the risk of smoking uptake in childhood and adolescence: a systematic review and meta-analysis. Thorax. 2011;66(10):847-855. doi:10.1136/thx.2010.153379.
23. Gollwitzer PM, Sheeran P. Implementation intentions and goal achievement: a meta-analysis of effects and processes. Adv Exp Soc Psychol. 2006;38:69-119. doi:10.1016/S0065-2601(06)38002-1.
24. Haskins BL, Lesperance D, Gibbons P, Boudreaux ED. A systematic review of smartphone applications for smoking cessation. Transl Behav Med. 2017;7(2):292-299. doi:10.1007/s13142-017-0492-2.
25. Gollwitzer PM. Implementation intentions: strong effects of simple plans. Am Psychol. 1999;54(7):493-503. doi:10.1037/0003-066X.54.7.493.
26. Johnson D, Deterding S, Kuhn KA, Staneva A, Stoyanov S, Hides L. Gamification for health and wellbeing: a systematic review of the literature. Internet Interv. 2016;6:89-106. doi:10.1016/j.invent.2016.10.002.
27. Sifat M, Hébert ET, Ahluwalia JS, Businelle MS, Waring JJC, Frank-Pearce SG, Bryer C, Benson L, Madison S, Planas LG, Baranskaya I, Kendzor DE. Varenicline combined with oral nicotine replacement therapy and smartphone-based medication reminders for smoking cessation: feasibility randomized controlled trial. JMIR Form Res. 2023;7:e48857. doi:10.2196/48857.
28. Schick RS, Kelsey TW, Marston J, Samson K, Humphris GW. MapMySmoke: feasibility of a new quit cigarette smoking mobile phone application using integrated geo-positioning technology, and motivational messaging within a primary care setting. Pilot Feasibility Stud. 2017;4:19. doi:10.1186/s40814-017-0165-4.
29. Global Youth Tobacco Survey. Armenia (ages 13-15) Global Youth Tobacco Survey (GYTS) fact sheet. 2009. Accessed 20 December 2026.


## Appendix A. Methods detail: installability check, README comparison, Armenian copy, search record

The live app was checked at https://rtmalikian.github.io/azat-smokefree/ on 11 November 2026. That check covered the app loading, the manifest, and the about page; it did not cover completing the quit wizard, running a timer, or triggering an egg. A headless desktop-Chrome installability check was run the same day: the page loaded, the manifest fetched with every installability field present (name, display standalone, start_url, scope, a 192 px icon and a 512 px maskable icon), and sw.js fetched with the azat-v5 cache and a fetch handler. Service-worker registration could not be tested in that run: the sandbox proxy certificate broke the worker script fetch, so no worker registered and no install prompt appeared. That is a limit of the check environment, not a finding about the app. No install steps were tested on a real phone, on Android or iPhone, and the install test on real phones remains open work. The source files were fetched through the contents API on the same day and read in full: js/app.js, js/data.js, js/eggs.js, js/notify.js, js/i18n.js, sw.js, index.html, and manifest.webmanifest. A snapshot of the dataset (commit list as CSV, plus the repository API JSON) is deposited with the published version of this paper; see Declarations.

The three READMEs are not identical translations: the English README has 16 feature bullets, 8 evidence-table rows and 7 roadmap issue links, while the Armenian and Russian READMEs each have 13 feature bullets, 6 evidence-table rows and no roadmap issue links. They share the same 7 top-level sections and the MIT licence line. The Russian text is a translation of the English, not a version adapted for Russian-speaking Armenians: the same feature list and evidence rows appear in Russian with no Russia- or diaspora-specific content added, and no separate Russian-language reviewer is recorded.

The Armenian copy in the app is casual Eastern Armenian. Two lines are exhibited here so the register claim is checkable. The grandfathers line, in English "Our grandfathers crossed mountains without complaining. You can cross one craving", reads in Armenian "Մեր պապերը լեռներ են հաղթահարել առանց բողոքելու։ Դու մի գայթակղությունը կարաս հաղթահարել։" A win message reads in English "That craving lost. You won. Our grandfathers crossed mountains, you just crossed this", and in Armenian "Գայթակղությունը պարտվեց։ Դու հաղթեցիր։ Մեր պապերը լեռներ են հաղթահարել՝ դու հիմա սա հաղթահարեցիր։" The Legends codex explains each lore reference in all three languages, so a reader who does not already know Vahagn, Hayk, or Anania Shirakatsi can read what the reference means.

A contrary-evidence search was run for this revision on 11 November 2026 and is reported here so a reader can repeat it. The searches covered fear appeals, app-based cessation, and local or push notifications for cessation. Two findings resulted. First, Witte and Allen's meta-analysis of fear appeals found that strong fear appeals paired with high-efficacy messages produced the greatest behaviour change, while strong fear appeals paired with low-efficacy messages produced the greatest defensive responses [6]. That finding cuts against a flat "fear always backfires" reading and is cited in §1 and §4.1. Second, no trial isolating local or push notifications as a cessation intervention was found. The nearest work is a feasibility trial of smartphone medication reminders combined with varenicline and nicotine replacement therapy (N = 34) [27], which tested reminders for medication adherence, not notifications for quitting, and a feasibility study of an app that used pushed notifications as one component (n = 8) [28]. Neither supports a notification effect size, and the paper states that no direct evidence for local notifications was found. The full search record, with the exact source location for each quoted effect size, is deposited as literature-extraction-sheet.md.


## Appendix B. Build-day commit table

**Table 2.** All 10 commits to rtmalikian/azat-smokefree, 13 October 2026. Times are the commit timestamps (UTC) in the deposited dataset (commits_azat.json). Primary theme by the first clause of the commit message; see codebook.md.

| No. | Time (UTC) | Commit (short) | Primary theme | Also touched |
|---:|---|---|---|---|
| 1 | 03:29 | Trilingual README (English, Armenian, Russian) | Docs | |
| 2 | 03:30 | Initial PWA: trilingual app, SOS tools, trophies, reminders | Build | |
| 3 | 03:37 | Accessibility: radio/checkbox cards exposed to assistive tech | Accessibility | |
| 4 | 03:41 | Roadmap section linking 7 contributor-opportunity issues | Docs | |
| 5 | 03:52 | 12 Armenian-lore easter eggs, hidden trophies, Legends codex | Content | |
| 6 | 09:46 | About page added, trilingual | Content | |
| 7 | 09:51 | Service-worker cache bump to v2, precache eggs.js | Service worker | |
| 8 | 09:55 | About-page content added; service-worker cache v3 | Content | Service worker |
| 9 | 09:58 | Egg triggers moved to dedicated tap spots; service-worker v4, app self-updates | Content | Service worker |
| 10 | 10:00 | Explorer egg (Anania Shirakatsi lore); service-worker cache v5 | Content | Service worker |

## Appendix C. Platform detail and codebase composition

Azat is a static PWA: one HTML file, one stylesheet, five JavaScript files, a service worker, a manifest, three icons, and three README files. There are no dependencies and no build step. A user opens the live URL and the app installs from the browser. The manifest reports `display` as `standalone`, `start_url` as `./index.html#/home`, `scope` as `./`, and `lang` as `hy`, with icons in any and maskable purposes at 512 px. Install steps were not tested on a real phone in this study, on Android or iPhone, so the paper reports the manifest fields, not a tested install. A headless desktop-Chrome check confirmed the manifest fields and that sw.js is served with the azat-v5 cache, but service-worker registration could not be tested in that sandboxed run (see §2.1), so the desktop check is not an install test either. On Android the app installs from the browser prompt; on iPhone there is no install prompt, and the user must add the app to the Home Screen by hand. iOS Web Push is available only for installed PWAs on iOS and iPadOS 16.4 and later, and only after a user tap [13].

Notifications are local, driven by page timers, the service worker, and Periodic Background Sync, with a Web Push scaffold ready for a later phase. The daily reminders use a `setTimeout` timer in the page, which fires only while the page is open or the browser keeps the timer alive. Periodic Background Sync is attempted only behind feature detection and a permission query, with a silent fallback to the timer. Periodic Background Sync is Chromium-only: it exists in Chrome, Edge, and Samsung Internet, and not in Firefox or Safari [14]. On iOS Safari it does not exist, so an iPhone user gets page-timer reminders only. The paper reconciles "daily local notifications" with roadmap issue #1, which concedes the current reminders are not true background reminders: the reminders are local and scheduled, not delivered by a server, and they cannot reach a user who has not opened the app in days.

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

## Appendix D. Service-worker logic and update steps

The service worker, sw.js, is 2,713 bytes. Its logic, paraphrased from the file fetched on 11 November 2026, is as follows. A constant `CACHE` holds the versioned cache name, currently `azat-v5`. An `ASSETS` list of 12 entries names the files to precache. On `install`, the worker opens the cache, adds every listed asset, then calls `skipWaiting()`. On `activate`, it deletes every cache except the current one, then calls `clients.claim()`. On `fetch`, it serves from the cache first, ignoring the query string, re-fetches from the network when a request is not cached, stores a copy for later, and falls back to `./index.html` when the network fails. A `message` handler shows notifications sent from the page, and a `periodicsync` handler for the tag `azat-daily` asks an open page for a localised message and otherwise shows a fixed bilingual line.

The update mechanism has four separate steps. First, an update check: the browser checks for a new worker on navigation, on `registration.update()`, and on push or sync events, and compares the fetched worker byte for byte with the installed one [16]. The app itself forces that check on every page load: js/app.js calls `r.update()` on boot. The browser also runs the check when a functional event arrives more than 24 hours after the last check, and `registration.update()` triggers the same check on demand [17]. Under the default `updateViaCache` setting, `imports`, the HTTP cache may serve only `importScripts()` dependencies during an update check, and the browser ignores any cached copy older than 24 hours [17]. Azat registers sw.js with no `updateViaCache` option and sw.js contains no `importScripts()` calls, so the main-script check is not served from the HTTP cache under that default. Second, install: a byte-different worker installs and waits. Third, activation: `skipWaiting()` moves the waiting worker to activation, and the `activate` handler deletes the old caches. Fourth, client takeover: `clients.claim()` lets the activated worker take control of existing pages, but a page already open keeps running the old shell until it reloads [16]. Neither `skipWaiting()` nor `clients.claim()` makes the new app shell reach the user "as soon as it installs".

## Appendix E. Evidence verification table

The evidence base for the app's factual claims, checked claim by claim, is summarised in Table 5.

**Table 5.** Evidence base for the factual claims carried in the app, verified against the sources named.

| Claim in the app | Source checked | Verdict |
|---|---|---|
| 24.3% of Armenian adults smoke; 51.7% of men, 1.9% of women (2024) | WHO trends report, 6th edition, 2025 [1] | Confirmed; figures are WHO modelled estimates for 2024 |
| More than 5,500 tobacco deaths a year in Armenia, near 20% of all deaths | UN investment case, November 2021 [2] | Confirmed; also AMD 273.1 billion a year, equivalent to 4.2% of GDP in 2017 |
| Health gains after quitting, 20 minutes to 15 years | WHO questions and answers on the benefits of quitting [19] | Confirmed; heart rate and blood pressure fall within 20 minutes, coronary heart disease risk about halves at 1 year and equals a non-smoker's at 15 years |
| Text-message programmes raise quit rates 50% to 60% | Cochrane, Whittaker and colleagues, 26 studies in the review [7] | Confirmed for text messaging: RR 1.54 (95% CI 1.19 to 2.00; 13 studies, 14,133 participants); the same review found no effect for apps |
| NRT raises quit success 50% to 60% | Cochrane, Hartmann-Boyce and colleagues, 133 trials in the primary comparison [20] | Confirmed; 136 trials identified, 133 contributing to the main comparison |
| If-then plans nearly double quit rates | McWilliams and colleagues, 12 studies [21] | Confirmed in substance: quit rates 10.7% vs 4.9%, a factor of 2.18; pooled OR 1.70. "Nearly double" understates the quit-rate ratio |
| Gradual reduction works as well as abrupt quitting | Cochrane, Lindson and colleagues [15] | Confirmed: RR 1.01 across 22 studies; neither approach superior |
| Parental smoking raises child uptake odds about 1.7 times | Leonardi-Bee and colleagues, 58 studies [22] | Confirmed: OR 1.72 for at least one parent smoking |
| Controlling language increases reactance | Li and Shi, 2026 [4] | Confirmed with a correction: 33 studies, not 53; 53 is the effect-size count for reactance |
| Gain-framed messages are more persuasive than loss-framed messages for disease prevention behaviours | O'Keefe and Jensen [5] | Confirmed only as a small overall difference (r = .03, 0.09% of variance) across 93 studies; the review attributes it to dental-hygiene messages, found no significant difference for other preventive actions, and no smoking-specific advantage (12 studies, r = .02, 95% CI -.053 to .092) |

The duplicated 10.7% vs 4.9% figures need a note, because they look like a copying error. They are not. McWilliams and colleagues' smoking-specific implementation-intentions meta-analysis reports average quit rates of 10.7% vs 4.9% across 12 studies [21], and the txt2stop trial independently reports biochemically verified continuous abstinence of 10.7% vs 4.9% at six months [8]. Both figures were verified against their sources. The literature-extraction sheet deposited with this paper quotes the exact source location for each figure so a reader can check them without re-running the search.


## Appendix F. Roadmap figure and issue table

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

The teen track, issue #7, is kept in the roadmap with a safeguarding paragraph, because removing it would hide a real population. In the Armenia Global Youth Tobacco Survey conducted in 2009, 6.1% of boys aged 13-15 currently smoked cigarettes [29]. Reactance is strongest with adolescents, where fear-based messaging can increase the behaviour it targets. The app has no login and therefore no age gate: a 14-year-old can open it today and walk into adult cessation content with no safeguarding. The intended age range is 18 and over, and the app does not enforce it. Any teen track must stay separate from the adult flow, with consent, age assurance, content governance, a named accountable person, youth co-design, and data separation. Until that governance exists, the teen track is deferred, not delivered, and the disclaimer gap in §2.2 applies to teenagers first.

Which roadmap items fit the current stack, and which need a different architecture, is the question §4.3 answers in full. In short: issue #2 and issue #6 fit as content and timers, issue #5 fits as static links, and issues #1, #3, and #4 do not fit the current stack at all. Issue #2, just-in-time support, is the hardest of the seven in research terms: it needs a model of when a craving is coming, and the app currently has no data to train one on. The roadmap is honest about that. Each issue is framed as an open problem, not an assignment with a solution. One more item belongs on the roadmap though it has no issue number yet: an app-wide general-information notice, since the app carries only the one-line about-page note and no app-wide disclaimer (see §2.2).

## Appendix G. Design-rationale map (Table 4) and cultural-symbol note

**Table 4.** Design-rationale map: what Azat does, what evidence it rests on, and the honest limit. Section A: outcome evidence (effect sizes reported by the source). Section B: design rationale (theory, style, or background context; no effect size claimed).

| Design choice in Azat | Evidence | Effect reported by the source | Honest limit |
|---|---|---|---|
| **A. Outcome evidence** | | | |
| No controlling language; no orders, no shame, no fear | Reactance theory [3]; Li and Shi meta-analysis [4] | High freedom-threatening language raised anger (r = .21), negative cognitions (r = .17), reactance (r = .20) | Effects are small on average and vary by context; the meta-analysis measured reactions right after exposure, not behaviour months later |
| Gain-framed copy throughout; every screen about what the user gains | O'Keefe and Jensen meta-analysis [5] | Gain-framed appeals more persuasive overall (r = .03 across 93 studies), an advantage the review attributes to dental-hygiene messages; no significant difference for other preventive actions, and no smoking-specific advantage (12 studies, r = .02, 95% CI -.053 to .092) | r = .03 explains 0.09% of variance and rests on dental hygiene, not smoking; framing cannot carry a design decision on its own and is retained as a register choice alongside the reactance evidence, not as a proven cessation effect |
| If-then plans auto-generated in the quit wizard | Gollwitzer [25]; Gollwitzer and Sheeran meta-analysis [23]; McWilliams and colleagues [21] | Implementation intentions: d = 0.65 over goal intentions alone (94 tests); smoking cessation OR 1.70, quit rates 10.7% vs 4.9% (McWilliams and colleagues, 12 studies) | McWilliams and colleagues' smoking meta-analysis had 12 studies and substantial heterogeneity; the app's plan generator cycles three canned responses across triggers |
| Quit or cut down gradually, user's choice | Lindson and colleagues, Cochrane [15] | Reduction to quit vs abrupt quitting: RR 1.01 (95% CI 0.87 to 1.17; 22 studies, 9,219 participants); neither approach superior | Moderate certainty, limited by imprecision; the single large trial in the area favoured abrupt quitting |
| Small wins, streaks, 18 trophies, Ararat at 100 days | Bandura, self-efficacy [12]; Johnson and colleagues, gamification review [26] | Self-efficacy from mastery experiences; 19 papers, positive effects in 59% of assessed cases (n = 22 of 37), neutral or mixed effects in 41% (n = 15 of 37) | Gamification evidence is mostly moderate or lower quality; no study compared a gamified version against the same app without game elements |
| Link to real-world help left for the roadmap (issue #5) | Hartmann-Boyce and colleagues, Cochrane [20] | NRT vs control: RR 1.55 (95% CI 1.49 to 1.61; 133 trials, 64,640 participants); quit rates up 50% to 60% | The app does not provide NRT or a quitline; issue #5 is open, so the strongest cessation evidence in the literature is the one the app cannot yet deliver |
| **B. Design rationale** | | | |
| Daily local notifications | Whittaker and colleagues, Cochrane [7]; Free and colleagues, txt2stop [8] | No direct effect size: no trial of local or push notifications for cessation was found | Nearest analogue is text messaging (RR 1.54; 13 studies, 14,133 participants), a different channel that does not transfer directly; the app itself has no outcome data |
| Motivational-interviewing style reflection; user's own reasons, user's pace | Miller and Rollnick [10] | No single effect size reported; style descriptor | The app borrows the style; it is not a counselling session, and no trial of this app exists |
| Generational reflection: did the men in your family smoke? | Leonardi-Bee and colleagues [22] | No effect size: evidence is about uptake in children, not adult quitting; background context only | No evidence links this prompt to adult quitting; the prompt is a design choice, not an evidence claim |
| Cultural pride and lore eggs instead of stigma | Ryan and Deci, self-determination theory [11] | No effect size claimed; theory only | The link from lore eggs to quitting is a design bet, not a tested effect |

Mount Ararat as a progress bar carries a weight the paper should name. Ararat is the most emotionally loaded symbol in Armenian life: a mountain the community can see and cannot reach. Using it as a gamified progress bar that clears of smoke as smoke-free days grow could feel moving, and it could feel trivialising. The paper records the judgement involved in that choice rather than treating the image as decoration.

