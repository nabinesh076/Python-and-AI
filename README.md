\# Day 01 – Python API Projects



\## Overview

This folder contains Python projects using APIs and AI models.



\## Projects



\### 1. Groq Demo

A basic Python program to connect with the Groq API.



\### 2. Groq Message Response

Sends a message to the AI model and displays its response.



\### 3. Groq Chat

A simple interactive AI chatbot using the Groq API.



\### 4. Request API

A Python program for working with API requests.



\### 5. Ollama

Guide for setting up and using Ollama on Windows PowerShell.



\## Requirements

\- Python

\- Groq Python package

\- Groq API key



\## Installation



```bash

pip install -r requirements.txt

```



\## API Key Setup



Set your Groq API key as an environment variable.



Windows PowerShell:



```powershell

$env:GROQ\_API\_KEY="YOUR\_API\_KEY"

```



Never upload or share your API key publicly.



\## Run



```bash

python groq/1\_groq\_demo.py

```



\## Learning Outcome

\- Python API integration

\- Sending messages to AI models

\- Building a simple AI chatbot

\- Understanding API requests

# Day 02 – Support Ticket Classifier

## Project Overview

This project uses the Groq AI API to classify customer support tickets automatically.

It compares two prompting techniques:

- Zero-shot prompting

- Few-shot prompting

## Features

- Reads customer tickets from a JSON file.

- Classifies tickets into categories.

- Assigns ticket priority.

- Selects the appropriate support team.

- Compares Zero-shot and Few-shot results.

- Calculates classification accuracy.

## Categories

- Account

- Billing

- Technical

- Security

## Priority Levels

- High

- Medium

- Low

## Technologies Used

- Python

- Groq API

- JSON

## Project Files

- tickets.json – Sample customer support tickets.

- compare.py – Compares Zero-shot and Few-shot prompting.

- compare\_output.txt – Stores model predictions.

- evaluate.py – Calculates accuracy.

- evaluation\_results.txt – Stores accuracy results.

- json\_test.py – Tests JSON validation.

- requirements.txt – Required Python package.

- results.txt – Results summary.

- submission.txt – Project submission details.

## Installation

pip install -r requirements.txt
## API Key Setup

Set your Groq API key in Windows PowerShell:

$env:GROQ\_API\_KEY="YOUR\_API\_KEY"
Never share or upload your actual API key.

## Run the Project

Run the classifier:

python compare.py
Run the evaluation:

python evaluate.py
## Learning Outcomes

- Understanding Zero-shot prompting.

- Understanding Few-shot prompting.

- Using AI models through APIs.

- Working with JSON data.

- Evaluating AI classification accuracy.

## Conclusion

This project demonstrates how prompting techniques can affect AI-based customer support ticket classification. The evaluation compares both methods using a small sample dataset.





