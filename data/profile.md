![Naman AU • The Codebound Chronicles. An engineer looks out over a ruined server city.](docs/art/cover.jpg)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/art/boot1.svg">
  <img src="docs/art/boot0.svg" alt="Bengaluru, India • Building. Learning. Evolving.">
</picture>

> “In a world of broken systems, someone has to build better ones.”

I'm **Naman AU**, a software engineer in Bengaluru and former AI Engineer Intern at **Zenera Labs**. I build the backend between a model and the person using it. I led backend development and system design for [ModelHunter](#modelhunter) and built [VoxStream](#voxstream), a Hindi–English transcription studio.

[**LinkedIn**](@linkedin) · [Email](mailto:@email) · [Work experience](#guild-history) · [Open source](#impact-report) · [Try the studio](@studio)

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

@legend

## Quest log

@missions

### Side contracts

- [EvoDrive](@github/Evo-Drive) · Wire raycast sensors to small neural networks. Let selection and mutation decide who gets another lap.
- [Natural language to SQL](@github/nl_to_sql) · Take a question from schema discovery through SQL validation to a read-only result and an explanation.
- [AI Workforce Simulator](@github/ai-workforce-simulator) · Visit another experiment from my time working on AI applications.

## Guild history

![August to October 2026 • Zenera Labs](docs/art/guild.svg)

**Zenera Labs · AI Engineer Intern · Bengaluru · August–October 2026 · Completed**

I worked with the team on AI applications including natural-language analytics, contract analysis and agent management. On [HealthOS](#healthos), I worked on database schemas and CI tests. The hard part was thinking beyond the table I was changing to the code that depended on it.

My takeaway from review was practical. When proposing a database change, show the reviewer which behaviour the tests protect. The [analytics assistant](@github/nl_to_sql) shows a related decision in public code. It puts validation and a read-only database role between generated SQL and execution.

## Skill tree

![Six connected paths from AU–09 to programming, APIs, ML, databases, UI and deployment](docs/art/tree.svg)

@skills

**Developing** NLP and adversarial ML through [coursework](@github/nlp) and [ModelHunter](#modelhunter).<br>
**Next unlocks** Load testing, distributed systems and failure recovery.

## Inventory

![Twelve illustrated equipment slots, from the Python Blade to a pocket sketchbook](docs/art/gear.svg)

<details>
<summary>Open the equipment manual · 12 items</summary>

@items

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

@activity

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
- **Active trail** · @trail
- **Upcoming** · Practice load testing and learn which parts of a backend fail first under pressure.
- **Legendary** · Build production systems that recover gracefully, explore AI security and keep contributing upstream.

![Off duty • Save point 09](docs/art/off.svg)

I play games to explore somebody else’s world and draw when I want to make my own. Gym days are for physical XP. Jogging clears the mental cache. Then I get back to the desk and try one small AI experiment. “Small” has a poor track record.

<details>
<summary>▧ A loose panel behind the terminal</summary>

> @npc

**Secret boss** · The Last Tiny Change<br>
**Cheat code** · Write down the idea. Close the laptop.<br>
**Gravestone** · Here lies a bug that only lived on my machine. It took the machine with it.

Patch 01 · The old Neural Battlemage left a sketchbook at the west gate. Visit the unknown district before collecting a signal to find it.

</details>

## Contact player

![Communications terminal online](docs/art/contact.svg)

> Every legendary campaign begins with a conversation.

I’m interested in software engineering roles, backend and AI collaborations, and open-source projects. Send me a problem you’re working on or a repo I can run.

[**@email**](mailto:@email) · [LinkedIn](@linkedin) · [GitHub](@github) · [VoxStream](@studio) · [Face Protocol](@face)

<img src="docs/art/print9.jpg" width="220" alt="AU–09 watches the signal return to the city at sunset">

**END OF TRANSMISSION. THE NEXT QUEST AWAITS.** [↟ Respawn](#start-adventure)
