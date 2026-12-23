# Feature inventory: Azat (rtmalikian/azat-smokefree), counted from source code

**Paper:** Week 5, Azat single-case design report (Round 2 revision)
**Date counted:** 11 November 2026
**Method:** source files fetched from the GitHub REST API (contents endpoint) on 11 November 2026 and read in full. Files are deposited in `source-files/` in this folder. Counts below are counts of objects and entries in the code, not claims from the README. Where the README and the code disagree, the code wins and the disagreement is noted.

## Files read

| File | Bytes | What it holds |
|---|---|---|
| js/data.js | 43,529 | Content: triggers, trophies, health milestones, Learn cards, extra strings |
| js/app.js | 43,341 | Application logic: state, routing, plan wizard, SOS, trophies, settings |
| js/i18n.js | 41,515 | Interface strings in English, Russian, casual Eastern Armenian |
| js/eggs.js | 22,297 | Lore registry, egg triggers, Legends codex |
| js/notify.js | 5,333 | Local notification scheduling, Periodic Background Sync registration, Web Push scaffold |
| sw.js | 2,713 | Service worker: precache, fetch, notifications, periodic sync |
| index.html | 2,841 | App shell, manifest and icon links, service-worker registration |
| manifest.webmanifest | 675 | Install metadata (see below) |

## Feature counts from code

### Trophies and lore eggs

- `TROPHIES` array in js/data.js: **31 objects**.
  - Visible achievements: **18** (plan, why, day1, day3, week, month, ararat, halfyear, year, save10k, save50k, save100k, crave1, crave10, crave50, ex1, ex10, streak7).
  - Hidden lore trophies: **13** (egg_ark, egg_vishap, egg_hayk, egg_proverb, egg_mashtots, egg_lusin, egg_sevan, egg_duduk, egg_sasun, egg_ara, egg_nuri, egg_aragats, egg_explorer).
- `LORE` registry in js/eggs.js: **13 entries** (ark, vishap, hayk, proverbs, mashtots, lusin, sevan, duduk, sasun, ara, nuri, aragats, explorer). Twelve are lore figures and stories; the thirteenth is the explorer egg for visiting all sections.
- Reconciliation: 12 lore eggs plus 1 explorer egg equals 13 hidden trophies; 18 visible plus 13 hidden equals **31 rewards in all**. Each lore entry carries a title, an explanatory text and a hint in all three languages, so the Legends codex explains each reference for a reader who does not already know it.
- Rule used: an egg counts as a lore egg when it has an entry in the `LORE` registry; the explorer egg counts as a hidden trophy because it has an `egg_explorer` entry in `TROPHIES`, not because the README says so.

### Triggers and plans

- `TRIGGERS` array in js/data.js: **8 entries** (coffee, alcohol, friends, meal, stress, work, boredom, driving). Each has a name and a coping strategy in all three languages.
- The quit wizard in js/app.js generates if-then plans from the user's chosen triggers: `S.ifthen = (S.plan.triggers||[]).map((id,i)=>({trigger:id, response:["walk","breath","water"][i%3]}))`. The plan generator cycles three coping responses (walk, breath, water) across the chosen triggers. The wizard itself was not executed in this study, so the plans are verified as code, not as tested behaviour.

### Craving SOS and exercises

- SOS routes in js/app.js: `sos-big`, `sos-breath` (4-7-8 breathing), `sos-urge` (three-minute urge surfing, `URGE_PHASES`), `sos-water`, `sos-delay`, `sos-buddy` (call to a support person, from the `buddy` field in state).
- The 4 Ds (delay, deep breathe, drink water, do something else) are present as SOS options.
- Exercises section: reasons, money calculator (`moneySaved()` in app.js), values affirmation, support buddy. All four are implemented as routes and functions in app.js, not only listed in the README.

### Learn section

- Learn cards in js/data.js: **8 cards**, each with a title, body text and a `sources` list of linked URLs (WHO, UN, Cochrane and others). Every factual claim in the cards carries a source URL in the code.

### Reflection

- "Why do I smoke?" flow in js/data.js (`EXTRA` strings) asks age started, who the user was with, what a cigarette gives, and "Did the men in your family smoke, father, grandfather, uncles?" with answers "Yes, most of them", "Some of them", "No", and "Prefer not to say". A user who answers yes is shown: "Many of us learned smoking at the family table. Your father and grandfather didn't have what you have now, today's knowledge, and a choice. Breaking the pattern isn't against them. It's for the ones who come after you."

### Notifications (js/notify.js and sw.js)

- Daily reminders use a `setTimeout` timer in the page (`scheduleTimer`, `nextFire`), which fires only while the page is open or the browser keeps the timer alive. They are local, not server-sent.
- The service worker shows notifications via `postMessage` (`azat-notify`) and a `periodicsync` handler for the `azat-daily` tag, which asks the open page for a localised message and otherwise shows a fixed bilingual line.
- Periodic Background Sync registration is attempted only behind feature detection (`"periodicSync" in reg`) and a permission query, with a silent fallback to the timer path. The code does not assume the API exists.
- Web Push is scaffold only: `VAPID_PUBLIC_KEY` is `null`, and `subscribePush()` throws unless a key is set. No push subscription can be created as shipped.
- Notification strings exist in all three languages (`notifs` arrays in i18n.js).

### Languages

- `STRINGS` in js/i18n.js holds three language objects: `en`, `ru`, `hy`.
- The `about_story` text exists in all three languages.
- The Armenian copy is casual Eastern Armenian. Two lines exhibited in the paper: "Մեր պապերը լեռներ են հաղթահարել առանց բողոքելու։ Դու մի գայթակղությունը կարաս հաղթահարել։" ("Our grandfathers crossed mountains without complaining. You can cross one craving.") and "Գայթակղությունը պարտվեց։ Դու հաղթեցիր։ Մեր պապերը լեռներ են հաղթահարել՝ դու հիմա սա հաղթահարեցիր։" ("That craving lost. You won. Our grandfathers crossed mountains, you just crossed this.")
- No Western Armenian strings exist in the code. A Western Armenian speaker gets the English or Russian interface, or Eastern Armenian copy they may read with effort; a diaspora member who reads no Armenian gets the English or Russian interface and misses the Armenian lore text unless they read the English version.

### Manifest (installability)

- `manifest.webmanifest`: `display` is `standalone`, `start_url` is `./index.html#/home`, `scope` is `./`, `lang` is `hy`. Icons: `icon.svg` (any), `icon-192.png` (any), `icon-512.png` (any maskable). No `id` field.
- Install steps were not tested on a real phone in this study, on Android or iPhone. The manifest fields above are reported from the file, not from a test. A headless desktop-Chrome check on 11 November 2026 confirmed the manifest fields and that sw.js is served with the azat-v5 cache; service-worker registration could not be tested in that sandboxed run (the sandbox proxy certificate broke the worker script fetch). Full record: installability-check-20261111.json.

### Privacy audit (code-level, 11 November 2026)

- Files read: index.html, js/app.js, js/data.js, js/notify.js, js/eggs.js, js/i18n.js, sw.js.
- **Network calls made by the app:** none, except the service worker's runtime fetch of same-origin requests (cache-first fetch handler in sw.js, which re-fetches a request from the network when it is not in the cache and stores a copy). No `fetch()` to an external host, no `XMLHttpRequest`, no analytics or telemetry call, no beacon.
- **External assets:** none. All scripts, styles, icons and the manifest are same-origin files. The Learn cards carry source URLs as links the user can tap; the app does not fetch them.
- **Storage:** two localStorage keys (`azat-v1` for app state, `azat-notify` for notification settings). `azat-v1` holds the whole app state as JSON (plan, triggers, if-then plans, reasons, values, support-person name, check-ins, trophies). Nothing is stored anywhere else.
- **Data deletion and export:** the settings screen offers "Delete all my data and start fresh?" (`se_reset_q`), which calls `localStorage.removeItem` on the state key and reloads; and "Export my data", which downloads the state as a file. Import is also offered.
- **Hosting:** the app is served from GitHub Pages (rtmalikian.github.io/azat-smokefree). GitHub Pages is a server and logs requests. The "no server" claim is therefore corrected in the paper to "no application server (hosted on GitHub Pages)".
- **Disclaimer in the app:** the about page carries one line, "A personal story, for medical guidance, please talk to your doctor." (`about_note` in i18n.js, in all three languages). There is no app-wide "general information, not medical advice" notice. Adding one is on the roadmap.

## README claims checked against code

- "18 trophies, 13 hidden trophies": confirmed (31 objects in `TROPHIES`).
- "8 triggers": confirmed (8 entries in `TRIGGERS`).
- "12 lore eggs": confirmed as 12 lore entries plus 1 explorer egg in `LORE`.
- "Daily local notifications": confirmed as local scheduling (page timer plus Periodic Background Sync where supported); not true background reminders when the app has not been opened, as roadmap issue #1 states.
- "Capacitor port touches one file, js/notify.js": **not confirmed as code**. The README documents Capacitor install commands, but no Capacitor code, `package.json`, or native configuration exists in the tree. Treated in the paper as a README-described plan, not a feature.
- "Web Push scaffold": confirmed as scaffold only (`VAPID_PUBLIC_KEY` is null; `subscribePush()` throws).
- "Add a language by adding one object to js/i18n.js": the code is structured so a language is one object in `STRINGS`, but no language has been added since launch, so the claim is untested. Stated as structure, not as a verified fact.
- The three READMEs are **not** identical translations: the English README has 16 feature bullets, 8 evidence-table rows and 7 roadmap issue links; the Armenian and Russian READMEs each have 13 feature bullets, 6 evidence-table rows and no roadmap issue links. They share the same 7 top-level sections and the MIT licence line. The paper states this plainly rather than calling them translations of the same content.
- The Russian text is a translation of the English, not a version adapted for Russian-speaking Armenians: the same feature list and evidence rows appear in Russian with no Russia- or diaspora-specific content added. The translator is the author; no separate Russian-language reviewer is recorded.

## Limits of this inventory

- Existence in code is not proof a feature works. No test suite exists and no feature was executed in this study. The quit wizard's plan generator, the timers and the egg triggers are reported as code, not as tested behaviour.
- The live app was not re-checked in this revision loop beyond the fetched source files; the files fetched are the deployed commit (last push 13 October 2026).
