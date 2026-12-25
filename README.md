![Naman AU • The Codebound Chronicles. An engineer looks out over a ruined server city.](docs/art/cover.jpg)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/art/boot1.svg">
  <img src="docs/art/boot0.svg" alt="Bengaluru, India • Building. Learning. Evolving.">
</picture>

> “In a world of broken systems, someone has to build better ones.”

I'm **Naman AU**, a software engineer in Bengaluru and former AI Engineer Intern at **Zenera Labs**. I build the backend between a model and the person using it. I led backend development and system design for [ModelHunter](#modelhunter) and built [VoxStream](#voxstream), a Hindi–English transcription studio.

[**LinkedIn**](https://www.linkedin.com/in/namanau) · [Email](mailto:Namanau9@gmail.com) · [Work experience](#guild-history) · [Open source](#impact-report) · [Try the studio](https://voxstream-hazel.vercel.app/)

[![Play the adventure • Explore Bengaluru’s Outer Ring](docs/art/play.svg)](https://namanau9.github.io/Namanau9/)

## Start adventure

[▶ START ADVENTURE](#start-adventure) / [CHARACTER PROFILE](#character-profile) / [WORLD MAP](#world-map) / [QUEST LOG](#quest-log) / [SKILL TREE](#skill-tree)<br>
[INVENTORY](#inventory) / [BOSS BATTLES](#boss-battles) / [IMPACT REPORT](#impact-report) / [HALL OF FAME](#hall-of-fame) / [CONTACT PLAYER](#contact-player)

The Outer Ring has gone quiet. Seven stations still hold a fragment of the last transmission. In the [game](https://namanau9.github.io/Namanau9/), recover all seven to power the rooftop relay. Here, every door is open.

## Character profile

<img align="right" width="28%" src="docs/art/print8.jpg" alt="Naman’s game avatar with an orange visor">

**AU–09** / Software Engineer · AI Artificer<br>
**Subclass** AI/ML Engineer · Backend & Intelligent Systems<br>
**Faction** Independent Builders · Chaotic Curious

I study B.E. Computer Science and Engineering (AI & ML) at **Global Academy of Technology**, Visvesvaraya Technological University, Bengaluru. **9.45 CGPA** · 2023–2027.

Give me a sketchbook and I’ll draw a city. Give me a terminal and I’ll start wondering what happens to the last sentence somebody spoke if the city loses power halfway through a database write.

**Passive** Turning ideas into working systems.<br>
**Weakness** “One more feature before deployment.”

<br clear="right">

<details>
<summary>Inspect eight attributes</summary>

| Attribute | Field evidence |
|---|---|
| Problem-solving | Separate tentative speech from saved text in VoxStream. |
| Backend engineering | Connect a model registry to repeatable evaluations. |
| Artificial intelligence | Compare predictions before and after input changes. |
| System design | Define when a client can safely say “saved”. |
| Full-stack development | Carry a dataset from a FastAPI endpoint to a React chart. |
| Adaptability | Switch between live audio, webcam frames and tabular data. |
| Creativity | Teach simulated cars to drive by evolving their controllers. |
| Debugging | Inspect confidence history when predictions flicker. |

</details>

## World map

![The Outer Ring. Follow the top road east from the Citadel, then west from the Frontier.](docs/art/ring.svg)

| Eastbound | Westbound |
|---|---|
| [01 Academy Citadel](#character-profile) · Education | [06 Deployment Frontier](#deployment-engineer) · DevOps |
| [02 Python Forest](#code-warrior) · Programming | [07 Zenera Guild](#guild-history) · Internship |
| [03 Neural Wastelands](#face-emotion-detector-v2) · Machine learning | [08 ModelHunter Arena](#modelhunter) · ML evaluation |
| [04 Backend Fortress](#system-architect) · Backend | [09 Research Archives](#parkinsons-voice-analyser) · Voice research |
| [05 Database Mines](#database-alchemist) · Data | [10 Uncharted Territory](#quest-journal) · Next steps |

## Quest log

### ModelHunter

<img align="left" width="24%" src="docs/art/print1.jpg" alt="The bounty on a bad prediction • mission 1">

**01 / The bounty on a bad prediction** · Backend lead · runnable with Docker

*A model can look excellent on clean inputs. What happens when the input changes just enough to fool it?*

I led backend development and system design for an autonomous adversarial ML evaluation platform. A FastAPI registry connects PyTorch checkpoints to datasets and evaluation runs. SQLAlchemy stores the history in SQLite.

Compare clean and adversarial accuracy, inspect confidence shifts and export the same run as PDF, HTML or CSV. The registry supports CNN, ResNet18 and MobileNetV2.

[Repository](https://github.com/Namanau9/Model_Hunter)

<br clear="left">

### Parkinson’s Voice Analyser

<img align="left" width="24%" src="docs/art/print2.jpg" alt="The Silent Signal • mission 2">

**02 / The Silent Signal** · Research prototype · ICITEEB 2026 acceptance

*What can a sustained vowel tell us once we trim the silence?*

I built a Flask pipeline to clean recordings, extract 22 acoustic features including jitter and shimmer, and classify them with a scikit-learn Random Forest. I evaluated discrimination with ROC-AUC.

The interface returns a prediction and confidence. Microphone conditions and population differences limit interpretation. This is a research prototype with no claim of clinical validation.

[Repository](https://github.com/Namanau9/Parkinsons-Voice-Analyser)

<br clear="left">

### Face Emotion Detector V2

<img align="left" width="24%" src="docs/art/print3.jpg" alt="The Face Protocol • mission 3">

**03 / The Face Protocol** · Render frontend

*The camera sees a new face every frame. The person sitting there hasn’t moved.*

I connected webcam frames from Next.js to an OpenCV and FastAPI pipeline. TensorFlow training supports EfficientNetB0 and MobileNetV2 for seven expression classes.

A rolling average steadies the display. A history graph and CSV export let you inspect the predictions. Labels describe visible expressions, not someone’s inner state.

[Repository](https://github.com/Namanau9/Face-Emo-Detector-V2) / [Open app](https://face-emotion-frontend.onrender.com/)

<br clear="left">

### Nuclear Insights

<img align="left" width="24%" src="docs/art/print4.jpg" alt="Nuclear Frontier • mission 4">

**04 / Nuclear Frontier** · Educational dashboard · Render deployment documented

*A policy statistic means little without a date and a story.*

I built REST endpoints over local CSV and JSON datasets, then connected them to a React and Vite dashboard. FastAPI also serves an educational chat endpoint.

Readers can move from charts to historical events and test their understanding with a quiz. The data is a snapshot.

[Repository](https://github.com/Namanau9/nuclear-insights-dashboard)

<br clear="left">

### CloakTalk

<img align="left" width="24%" src="docs/art/print5.jpg" alt="Ghost Network • mission 5">

**05 / Ghost Network** · Runnable chat app

*Signing in and unlocking a conversation are two different events.*

I paired Google OAuth with a six-digit session lock in a React and Vite client. Express and SQLite support the app, while Socket.IO handles real-time events over transports including WebSockets.

People can exchange messages, see who’s online and watch typing indicators. The repo documents its browser cryptography design. I make no independent security guarantee.

[Repository](https://github.com/Namanau9/CloakTalk)

<br clear="left">

### HealthOS

<img align="left" width="24%" src="docs/art/print6.jpg" alt="The Living Database • mission 6">

**06 / The Living Database** · Zenera Labs · internship complete

*A schema change can ripple through every service that reads it.*

At Zenera Labs I contributed database schema changes and CI testing, working with the team through pull requests.

The checks gave reviewers a way to catch database regressions before integration. Employer code, records and internal review links stay private.

[Guild record](#guild-history)

<br clear="left">

### VoxStream

<img align="left" width="24%" src="docs/art/print7.jpg" alt="Echo Protocol • mission 7">

**07 / Echo Protocol** · Vercel studio

*Hindi and English can share a sentence. A live transcript has to leave room to change its mind.*

I streamed 16 kHz microphone audio over a WebSocket to FastAPI. The local path uses Silero voice activity detection and Faster-Whisper. React replaces provisional words and appends final segments in order.

PostgreSQL commits the recording before the app confirms completion. The speaker can reopen and edit the transcript in a personal library.

[Repository](https://github.com/Namanau9/real_time_Transcription) / [Open app](https://voxstream-hazel.vercel.app/)

<br clear="left">

### Side contracts

- [EvoDrive](https://github.com/Namanau9/Evo-Drive) · Wire raycast sensors to small neural networks. Let selection and mutation decide who gets another lap.
- [Natural language to SQL](https://github.com/Namanau9/nl_to_sql) · Take a question from schema discovery through SQL validation to a read-only result and an explanation.
- [AI Workforce Simulator](https://github.com/Namanau9/ai-workforce-simulator) · Visit another experiment from my time working on AI applications.

## Guild history

![August to October 2026 • Zenera Labs](docs/art/guild.svg)

**Zenera Labs · AI Engineer Intern · Bengaluru · August–October 2026 · Completed**

I worked with the team on AI applications including natural-language analytics, contract analysis and agent management. On [HealthOS](#healthos), I worked on database schemas and CI tests. The hard part was thinking beyond the table I was changing to the code that depended on it.

My takeaway from review was practical. When proposing a database change, show the reviewer which behaviour the tests protect. The [analytics assistant](https://github.com/Namanau9/nl_to_sql) shows a related decision in public code. It puts validation and a read-only database role between generated SQL and execution.

## Skill tree

![Six connected paths from AU–09 to programming, APIs, ML, databases, UI and deployment](docs/art/tree.svg)

#### Code Warrior

Python · Java · C · JS · TypeScript · DSA — [Field record](#side-contracts)

#### System Architect

FastAPI · Flask · REST · Auth · WebSockets — [Field record](#modelhunter)

#### Neural Mage

PyTorch · TensorFlow · CNNs · scikit-learn — [Field record](#parkinsons-voice-analyser)

#### Database Alchemist

SQL · PostgreSQL · SQLite · SQLAlchemy — [Field record](#voxstream)

#### Interface Crafter

React · Next.js · Vite · Tailwind CSS — [Field record](#nuclear-insights)

#### Deployment Engineer

Git · Docker · Actions · Render · Vercel — [Field record](#voxstream)

**Developing** NLP and adversarial ML through [coursework](https://github.com/Namanau9/nlp) and [ModelHunter](#modelhunter).<br>
**Next unlocks** Load testing, distributed systems and failure recovery.

## Inventory

![Twelve illustrated equipment slots, from the Python Blade to a pocket sketchbook](docs/art/gear.svg)

<details>
<summary>Open the equipment manual · 12 items</summary>

- **Python Blade** · Cuts a notebook down to a repeatable pipeline.
- **Java Hammer** · For data structures that need a firm contract.
- **FastAPI Staff** · Casts a typed request. Returns a very specific complaint.
- **Postgres Shield** · Blocks half-written recordings with a transaction.
- **Docker Crate** · Carries the studio and its dependencies together.
- **Git Rewinder** · Replays history. Does not undo the meeting.
- **Neural Gauntlet** · Equips a PyTorch checkpoint for the arena.
- **React Rig** · Swaps a tentative word without losing the whole transcript.
- **Debug Terminal** · Reveals the stack trace you scrolled past.
- **Coffee Potion** · Night owl buff. Sleep debt stacks.
- **Docs Scroll** · Lets tomorrow’s me boot the project.
- **Sketchbook** · Spawns a new world in the margin.

</details>

## Boss battles

![Three pixel bosses • Flicker, the Echo and the False Oracle](docs/art/boss.svg)

**01 / Flicker** · [Face Protocol](#face-emotion-detector-v2)<br>
Even adjacent frames can disagree. The confidence history makes the jumps visible. I smoothed predictions over a rolling window so a single frame has less sway. The cost is a little lag when the expression really changes.

**02 / The Echo** · [VoxStream](#voxstream)<br>
“Meet me at” becomes “meet me at five.” Append both and you’ve invented a stutter. Trace the events and you’ll find two different promises. I replace partial text, append sequenced finals and wait for the database commit before reporting a save. A finished sentence and a saved recording need different signals.

**03 / The False Oracle** · [ModelHunter](#modelhunter)<br>
A clean accuracy score hides how a model responds to changed inputs. I built the evaluation flow around comparing runs, keeping confidence shifts alongside accuracy and retaining the results for inspection. A score only makes sense with the conditions that produced it.

## Impact report

![Activity dungeon and language chart. Text equivalent and scoring below.](docs/art/xp.svg)

**2026-12-25 UTC** · 28 public repositories (22 non-forks) · 322 indexed commits · 15 public PRs opened · 8 merged

**Level 6** · 512 XP · 88 to next level. Fictional game points only. Each indexed public commit earns 1, each non-fork public repository 5 and each merged public PR 10. Levels start at 1 and advance every 100 XP.

The dungeon starts 2025-12-21. Read down each week, then across. GitHub’s public calendar shows **39 active days**. Brighter rooms mark more activity. The chart counts primary languages across non-forks.

Python × 14 · Jupyter Notebook × 3 · TypeScript × 3 · JavaScript × 2

**Latest public pull requests**

- **open** · [repowise #7746](https://github.com/repowise-dev/repowise/pull/7746) · fix(savings): honor the exact saved --since cutoff
- **merged** · [repowise #7745](https://github.com/repowise-dev/repowise/pull/7745) · fix(events): handle UTC cutoffs and oversized relative windows
- **merged** · [register #66592](https://github.com/is-a-dev/register/pull/66592) · Prepare Vercel DNS records for namanau.is-a.dev
- **merged** · [Namanau9 #3](https://github.com/Namanau9/Namanau9/pull/3) · Catch browser exceptions and verify puzzle retries on desktop and mobile
- **merged** · [Namanau9 #1](https://github.com/Namanau9/Namanau9/pull/1) · The Codebound Chronicles • illustrated profile and playable Outer Ring

**Recently pushed repositories** · [rift-runner](https://github.com/Namanau9/rift-runner) (2026-12-22) · [real_time_Transcription](https://github.com/Namanau9/real_time_Transcription) (2026-12-09) · [dl](https://github.com/Namanau9/dl) (2026-11-01)

[Activity and scoring notes](MAINTENANCE.md)

**What changed for the person at the keyboard**

| System | What the user can do |
|---|---|
| ModelHunter | Compare results across three supported model families and take the evidence away in three report formats. |
| VoxStream | Speak in two languages, see revisions arrive, then reopen the saved text for corrections. |
| Face Protocol | Review seven expression classes over time and take the history into a spreadsheet. |
| HealthOS | Review schema work alongside automated checks. |

**Open source** · I proposed [keeping task changes and history together](https://github.com/walidboulanouar/freefall/pull/241), [reporting malformed replay events by line](https://github.com/walidboulanouar/freefall/pull/218) and [clarifying contributor setup for Rope](https://github.com/python-rope/rope/pull/1021). Follow each review for its current status.

## Hall of fame

![Six trophies for competition results, academics, internship, research and merged work](docs/art/trophies.svg)

| Unlock | Record |
|---|---|
| Arena Champion | **1st place** · GAT Departmental Project Competition · October 2026 |
| Returning Challenger | **2nd place** · GAT Departmental Project Competition · November 2025 |
| Academic Ascension | **9.45 CGPA** · Computer Science and Engineering (AI & ML) |
| Guild Graduate | Completed the Zenera Labs internship · October 2026 |
| Research Explorer | “Early Detection of Parkinson’s Disease Using Machine Learning on Voice Biomarkers” · **Accepted at ICITEEB 2026** |
| Relentless Builder | [Merged public pull requests](https://github.com/pulls?q=is%3Apr+author%3ANamanau9+is%3Amerged) · see the live count above |

**Certifications** · Infosys Springboard — Machine Learning Foundation · Google Cloud — Introduction to Generative AI and Introduction to Large Language Models · Scaler — Computer Networking

## Quest journal

- **Completed** · Zenera Labs internship, competition entries and the VoxStream recording workflow.
- **Active trail** · Latest public work appears in the [review queue](#impact-report). repowise is the most recent submission in this snapshot.
- **Upcoming** · Practice load testing and learn which parts of a backend fail first under pressure.
- **Legendary** · Build production systems that recover gracefully, explore AI security and keep contributing upstream.

![Off duty • Save point 09](docs/art/off.svg)

I play games to explore somebody else’s world and draw when I want to make my own. Gym days are for physical XP. Jogging clears the mental cache. Then I get back to the desk and try one small AI experiment. “Small” has a poor track record.

<details>
<summary>▧ A loose panel behind the terminal</summary>

> A lost compiler at Deployment Frontier says “The map is cached. The weather is not.”

**Secret boss** · The Last Tiny Change<br>
**Cheat code** · Write down the idea. Close the laptop.<br>
**Gravestone** · Here lies a bug that only lived on my machine. It took the machine with it.

Patch 01 · The old Neural Battlemage left a sketchbook at the west gate. Visit the unknown district before collecting a signal to find it.

</details>

## Contact player

![Communications terminal online](docs/art/contact.svg)

> Every legendary campaign begins with a conversation.

I’m interested in software engineering roles, backend and AI collaborations, and open-source projects. Send me a problem you’re working on or a repo I can run.

[**Namanau9@gmail.com**](mailto:Namanau9@gmail.com) · [LinkedIn](https://www.linkedin.com/in/namanau) · [GitHub](https://github.com/Namanau9) · [VoxStream](https://voxstream-hazel.vercel.app/) · [Face Protocol](https://face-emotion-frontend.onrender.com/)

<img src="docs/art/print9.jpg" width="220" alt="AU–09 watches the signal return to the city at sunset">

**END OF TRANSMISSION. THE NEXT QUEST AWAITS.** [↟ Respawn](#start-adventure)
