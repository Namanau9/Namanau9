const world = {
  "projects": [
    {
      "name": "ModelHunter",
      "title": "The bounty on a bad prediction",
      "status": "Backend lead · runnable with Docker",
      "problem": "A model can look excellent on clean inputs. What happens when the input changes just enough to fool it?",
      "work": "I led backend development and system design for an autonomous adversarial ML evaluation platform. A FastAPI registry connects PyTorch checkpoints to datasets and evaluation runs. SQLAlchemy stores the history in SQLite.",
      "result": "Compare clean and adversarial accuracy, inspect confidence shifts and export the same run as PDF, HTML or CSV. The registry supports CNN, ResNet18 and MobileNetV2.",
      "repo": "Model_Hunter",
      "demo": null
    },
    {
      "name": "Parkinson’s Voice Analyser",
      "title": "The Silent Signal",
      "status": "Research prototype · ICITEEB 2026 acceptance",
      "problem": "What can a sustained vowel tell us once we trim the silence?",
      "work": "I built a Flask pipeline to clean recordings, extract 22 acoustic features including jitter and shimmer, and classify them with a scikit-learn Random Forest. I evaluated discrimination with ROC-AUC.",
      "result": "The interface returns a prediction and confidence. Microphone conditions and population differences limit interpretation. This is a research prototype with no claim of clinical validation.",
      "repo": "Parkinsons-Voice-Analyser",
      "demo": null
    },
    {
      "name": "Face Emotion Detector V2",
      "title": "The Face Protocol",
      "status": "Render frontend",
      "problem": "The camera sees a new face every frame. The person sitting there hasn’t moved.",
      "work": "I connected webcam frames from Next.js to an OpenCV and FastAPI pipeline. TensorFlow training supports EfficientNetB0 and MobileNetV2 for seven expression classes.",
      "result": "A rolling average steadies the display. A history graph and CSV export let you inspect the predictions. Labels describe visible expressions, not someone’s inner state.",
      "repo": "Face-Emo-Detector-V2",
      "demo": "https://face-emotion-frontend.onrender.com/"
    },
    {
      "name": "Nuclear Insights",
      "title": "Nuclear Frontier",
      "status": "Educational dashboard · Render deployment documented",
      "problem": "A policy statistic means little without a date and a story.",
      "work": "I built REST endpoints over local CSV and JSON datasets, then connected them to a React and Vite dashboard. FastAPI also serves an educational chat endpoint.",
      "result": "Readers can move from charts to historical events and test their understanding with a quiz. The data is a snapshot.",
      "repo": "nuclear-insights-dashboard",
      "demo": null
    },
    {
      "name": "CloakTalk",
      "title": "Ghost Network",
      "status": "Runnable chat app",
      "problem": "Signing in and unlocking a conversation are two different events.",
      "work": "I paired Google OAuth with a six-digit session lock in a React and Vite client. Express and SQLite support the app, while Socket.IO handles real-time events over transports including WebSockets.",
      "result": "People can exchange messages, see who’s online and watch typing indicators. The repo documents its browser cryptography design. I make no independent security guarantee.",
      "repo": "CloakTalk",
      "demo": null
    },
    {
      "name": "HealthOS",
      "title": "The Living Database",
      "status": "Zenera Labs · internship complete",
      "problem": "A schema change can ripple through every service that reads it.",
      "work": "At Zenera Labs I contributed database schema changes and CI testing, working with the team through pull requests.",
      "result": "The checks gave reviewers a way to catch database regressions before integration. Employer code, records and internal review links stay private.",
      "repo": null,
      "demo": null
    },
    {
      "name": "VoxStream",
      "title": "Echo Protocol",
      "status": "Vercel studio",
      "problem": "Hindi and English can share a sentence. A live transcript has to leave room to change its mind.",
      "work": "I streamed 16 kHz microphone audio over a WebSocket to FastAPI. The local path uses Silero voice activity detection and Faster-Whisper. React replaces provisional words and appends final segments in order.",
      "result": "PostgreSQL commits the recording before the app confirms completion. The speaker can reopen and edit the transcript in a personal library.",
      "repo": "real_time_Transcription",
      "demo": "https://voxstream-hazel.vercel.app/"
    }
  ],
  "skills": [
    [
      "Code Warrior",
      "Python · Java · C",
      "JS · TypeScript · DSA"
    ],
    [
      "System Architect",
      "FastAPI · Flask · REST",
      "Auth · WebSockets"
    ],
    [
      "Neural Mage",
      "PyTorch · TensorFlow",
      "CNNs · scikit-learn"
    ],
    [
      "Database Alchemist",
      "SQL · PostgreSQL",
      "SQLite · SQLAlchemy"
    ],
    [
      "Interface Crafter",
      "React · Next.js",
      "Vite · Tailwind CSS"
    ],
    [
      "Deployment Engineer",
      "Git · Docker · Actions",
      "Render · Vercel"
    ]
  ],
  "items": [
    [
      "Python Blade",
      "Cuts a notebook down to a repeatable pipeline."
    ],
    [
      "Java Hammer",
      "For data structures that need a firm contract."
    ],
    [
      "FastAPI Staff",
      "Casts a typed request. Returns a very specific complaint."
    ],
    [
      "Postgres Shield",
      "Blocks half-written recordings with a transaction."
    ],
    [
      "Docker Crate",
      "Carries the studio and its dependencies together."
    ],
    [
      "Git Rewinder",
      "Replays history. Does not undo the meeting."
    ],
    [
      "Neural Gauntlet",
      "Equips a PyTorch checkpoint for the arena."
    ],
    [
      "React Rig",
      "Swaps a tentative word without losing the whole transcript."
    ],
    [
      "Debug Terminal",
      "Reveals the stack trace you scrolled past."
    ],
    [
      "Coffee Potion",
      "Night owl buff. Sleep debt stacks."
    ],
    [
      "Docs Scroll",
      "Lets tomorrow’s me boot the project."
    ],
    [
      "Sketchbook",
      "Spawns a new world in the margin."
    ]
  ],
  "places": [
    "Academy Citadel",
    "Python Forest",
    "Neural Wastelands",
    "Backend Fortress",
    "Database Mines",
    "Deployment Frontier",
    "Zenera Guild",
    "ModelHunter Arena",
    "Research Archives",
    "Uncharted Territory"
  ],
  "links": [
    "character-profile",
    "code-warrior",
    "face-emotion-detector-v2",
    "system-architect",
    "database-alchemist",
    "deployment-engineer",
    "guild-history",
    "modelhunter",
    "parkinsons-voice-analyser",
    "quest-journal"
  ],
  "email": "Namanau9@gmail.com",
  "linkedin": "https://www.linkedin.com/in/namanau",
  "github": "https://github.com/Namanau9",
  "coords": [
    [
      100,
      140
    ],
    [
      300,
      140
    ],
    [
      500,
      140
    ],
    [
      700,
      140
    ],
    [
      900,
      140
    ],
    [
      900,
      410
    ],
    [
      700,
      410
    ],
    [
      500,
      410
    ],
    [
      300,
      410
    ],
    [
      100,
      410
    ]
  ]
}
