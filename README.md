# Conversational CLI Web Cloning Agent

A conversational CLI tool built in Python that acts as an autonomous orchestrating agent, similar to Cursor or Windsurf. The agent operates directly within the terminal, accepting instructions from the user to clone websites and generate fully working output files.

## Project Objective

The primary objective of this project is to build an agent capable of taking a user's instruction and cloning the Scaler Academy website, generating a fully working webpage using HTML, CSS, and JavaScript. 

The output specifically targets and includes:
- **Header**
- **Hero Section**
- **Footer**

The generated files must open perfectly in a browser and visually resemble the original Scaler website.

## Features & Expectations

- **Conversational CLI Interface**: Runs completely within the terminal, allowing users to enter natural language questions and instructions.
- **Agentic Reasoning Loop**: The agent reasons through the given task, taking iterative actions in a loop rather than attempting to complete everything in a single, opaque step.
- **Real File Generation**: Produces real, working `.html`, `.css`, and `.js` output files locally.
- **High-Fidelity Cloning**: The final output is a working webpage that looks identical to the target website (Scaler).

## Setup & Installation

Ensure you have Python installed, then install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Start the CLI orchestrator by running:

```bash
python main.py
```

1. You will be prompted to enter a URL or an instruction.
2. The agent will iteratively orchestrate its internal sub-processes (HTML extraction, CSS styling, JS functionality, Asset gathering).
3. The cloned files will be constructed and saved to the `clones/` directory.
