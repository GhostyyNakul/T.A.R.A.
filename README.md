# T.A.R.A. — Task Automation & Response Assistant

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6)
![Status](https://img.shields.io/badge/Status-Active%20Development-brightgreen)

## Overview

T.A.R.A. (Task Automation & Response Assistant) is a modular, Python-based desktop voice assistant designed to simplify and automate everyday interactions with the Windows operating system.

The project combines speech recognition, offline neural text-to-speech, dynamic application discovery, and system-level automation to provide a hands-free computing experience.

The long-term objective is to develop an intelligent desktop assistant capable of natural language understanding, contextual awareness, and multi-step task execution.

## Key Features

### Voice Interaction
- Two-stage voice activation mechanism.
- Google Speech Recognition with Indian English support.
- Offline neural text-to-speech using Piper TTS.
- Persistent voice model loading to reduce response latency.
- Rule-based command normalization.

### Dynamic Application Discovery
- Automatic discovery of installed Windows applications.
- Start Menu, Desktop, and System32 directory scanning.
- Registered Windows application discovery using PowerShell.
- Exact and partial application name matching.
- Google search fallback for applications not found locally.
- Application discovery without predefined mappings for individual applications.

### System Control
- Retrieve, set, increase, and decrease system volume.
- Mute and unmute system audio.
- Retrieve and adjust display brightness.
- Monitor battery percentage and charging status.
- Retrieve estimated remaining battery time.

### Window Management
- Minimize and maximize application windows.
- Restore minimized or maximized windows.
- Switch between active applications.
- Close application windows gracefully.
- Minimize all windows.
- Dynamic window matching through normalized application names.

### Screenshot Automation
- Voice-activated screenshot capture.
- Automatic timestamp-based file naming.
- Automatic screenshot directory creation.
- Local screenshot storage and preview.

## System Architecture

T.A.R.A. uses a modular architecture that separates voice interaction, command processing, application discovery, and system automation.

```mermaid
flowchart TD
    A[User Voice Input] --> B[Speech Recognition]
    B --> C[Wake Phrase Detection]
    C --> D[Command Recognition]
    D --> E[Command Normalization]
    E --> F[Command Dispatcher]
    F --> G[Application Discovery]
    F --> H[System Control]
    F --> I[Window Management]
    F --> J[Screenshot Automation]
    G --> K[Execution Feedback]
    H --> K
    I --> K
    J --> K
    K --> L[Piper Text-to-Speech]
```

## Project Structure

```text
T.A.R.A/
│
├── Main.py
├── app_finder.py
├── command_parser.py
├── sys_control.py
├── requirements.txt
├── .gitignore
└── README.md
```

| Module | Responsibility |
|---|---|
| Main.py | Voice recognition, speech synthesis, and command dispatch |
| app_finder.py | Dynamic application discovery and launching |
| command_parser.py | Command and application name normalization |
| sys_control.py | System control, window management, and screenshots |
| requirements.txt | Project dependencies |

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| SpeechRecognition | Speech-to-text processing |
| PyAudio | Microphone input |
| Piper TTS | Offline neural speech synthesis |
| Pycaw | Windows audio control |
| Psutil | Battery and system information |
| Screen Brightness Control | Display brightness management |
| PyGetWindow | Application window management |
| PyAutoGUI | Desktop automation |
| Pillow & PyScreeze | Screenshot capture |
| PowerShell | Registered Windows application discovery |

## Installation

### Prerequisites

- Windows operating system
- Python 3.12
- Working microphone and audio output
- Internet connection for speech recognition
- Git (optional, for cloning the repository)

### 1. Get the Repository

Download or clone this repository and open the project directory in your terminal.

### 2. Create a Virtual Environment

```powershell
py -3.12 -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Download the Piper Voice Model

T.A.R.A. uses the Piper `en_GB-alba-medium` voice model.

Download both files from the following repository:

[Piper Alba Voice Model](https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/alba/medium)

Required files:

- `en_GB-alba-medium.onnx`
- `en_GB-alba-medium.onnx.json`

Place both files in the root project directory alongside `Main.py`.

The model files are not included in this repository and are maintained separately.

### 5. Run T.A.R.A.

```powershell
python Main.py
```

## Usage

T.A.R.A. follows a two-stage voice activation mechanism.

### Stage 1 — Wake Up

Say:

> Wake up Tara

T.A.R.A. activates and enters its command-waiting state.

### Stage 2 — Command Activation

Say any of the following:

- Tara
- Hey Tara
- OK Tara

After receiving an acknowledgement, speak your command.

## Supported Voice Commands

| Command | Action |
|---|---|
| Open Notepad | Launch Notepad |
| Open Spotify | Find and launch Spotify or search online |
| Set volume to 50 | Set system volume to 50% |
| Increase volume by 10 | Increase volume by 10 percentage points |
| Decrease volume by 20 | Decrease volume by 20 percentage points |
| Mute volume | Mute system audio |
| Unmute volume | Unmute system audio |
| Get current volume | Retrieve current volume |
| Set brightness to 70 | Adjust display brightness |
| Increase brightness by 10 | Increase display brightness |
| Get current brightness | Retrieve current brightness |
| Battery status | Retrieve battery information |
| Minimize Notepad | Minimize the application window |
| Maximize Notepad | Maximize the application window |
| Restore Notepad | Restore the application window |
| Switch to Notepad | Activate the application window |
| Close Notepad | Request graceful window closure |
| Minimize all windows | Minimize desktop windows |
| Take a screenshot | Capture and save a screenshot |
| Goodbye | Terminate the assistant |

Screenshots are saved locally in:

```text
%USERPROFILE%\Pictures\TARA Screenshots\
```

## Engineering Highlights

- **Modular Architecture:** Independent modules for different automation responsibilities.

- **Dynamic Application Discovery:** Searches operating system directories and registered applications rather than relying on hardcoded application mappings.

- **Dictionary-Based Command Dispatch:** Maps window actions directly to corresponding Python functions.

- **Command Normalization:** Handles capitalization, whitespace variations, and selected spelling differences.

- **Persistent Model Loading:** Initializes the speech synthesis model once instead of loading it for every response.

- **Code Reusability:** Shared utility functions reduce redundant implementation across system operations.

- **Dynamic Path Generation:** Uses environment variables and user directories instead of machine-specific absolute paths.

## Development Roadmap

### Phase 1 — Core Voice Assistant
- [x] Wake phrase detection
- [x] Speech recognition
- [x] Text-to-speech integration
- [x] Dynamic application discovery
- [x] Browser search fallback

### Phase 2 — System Automation
- [x] System volume control
- [x] Display brightness control
- [x] Battery monitoring
- [x] Window management
- [x] Application window closing
- [x] Screenshot automation

### Phase 3 — File & Internet Automation
- [ ] Dynamic file and folder discovery
- [ ] Voice-controlled file operations
- [ ] Website discovery
- [ ] Web-based information retrieval

### Phase 4 — AI Integration
- [ ] Natural language understanding
- [ ] Intent classification
- [ ] Context-aware command processing
- [ ] Large language model integration

### Phase 5 — Memory & Context
- [ ] Conversation history
- [ ] Persistent memory
- [ ] User preferences

### Phase 6 — Agentic Automation
- [ ] Multi-step task execution
- [ ] Intelligent task planning
- [ ] Workflow automation

### Phase 7 — Graphical User Interface
- [ ] Desktop interface
- [ ] Interactive assistant dashboard
- [ ] Real-time assistant status

## Privacy & Current Limitations

- Speech recognition uses Google's online recognition service and sends captured speech for processing.
- Text-to-speech processing is performed locally using Piper.
- Screenshots are stored locally on the user's computer.
- The assistant is currently designed for Windows.
- Command interpretation is rule-based.
- Application and window matching may be ambiguous when multiple results exist.
- Hardware-dependent features may behave differently across devices.
- Robust error handling and action confirmation are areas of ongoing development.
- Natural language reasoning, persistent memory, and agentic capabilities are planned features and are not yet implemented.

## Acknowledgements

This project makes use of several third-party Python libraries and tools, including Piper TTS, SpeechRecognition, Pycaw, PyAutoGUI, PyGetWindow, and Psutil.

The Alba voice model is provided through the Piper Voices repository. Its dataset is identified as CC BY 4.0 in the associated model card.

[Alba Model Card](https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_GB/alba/medium/MODEL_CARD)

## Project Status

**Currently under active development.**

Core voice interaction and desktop automation functionalities have been implemented. Future development focuses on intelligent task execution, contextual understanding, and extending the assistant's automation capabilities.

---

**T.A.R.A. — Making everyday computing more intuitive through voice-driven automation.**
