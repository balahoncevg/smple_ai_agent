# smple_ai_agent

## Description:

An example of a super simple AI agent for reading and analizing python files

## Technologies:

Langchain, Ollama(in the example)

## Usage:

To use this ai agent, you must have a local LLM installed on your computer.

You can vary parameters YOUR_MODEL (the name of your LLM model) and MODEL_URL (a basic url for your LLM, started at the localhost).
These parameters described in the file app/constants.py

### Clone repository to your local computer

### Create virtual envirement:
```python -m venv venv```

### Acivate venv:
```source venv/Scripts/activate```

### Install requirements:
```pip install langchain langchain_community ollama```
or
```pip install requirements.txt```

### Put the file, you need to ask LLM about in the project
for example to the root of the project

### Use your IDLE to start the app/agent.py file
this will open the dialoge

### Ask about the file
by using its name or path to it

### Type to exit the dialog:
```quit```
or
```exit```
