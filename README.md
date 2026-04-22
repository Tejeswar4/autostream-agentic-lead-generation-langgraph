Submitted for: ServiceHive – Inflx Social-to-Lead Agentic Workflow Assignment
Candidate Name: Gv Tejeswar Reddy
# AutoStream LangGraph Conversational Agent

This project implements a LangGraph-based conversational AI workflow that converts social media queries into qualified SaaS leads.

## Features

- Intent detection node
- RAG pricing retrieval node
- Conditional routing workflow
- Multi-turn lead capture
- Tool execution after full data collection

## Run Instructions

pip install -r requirements.txt
python main.py

## Architecture

This system uses LangGraph StateGraph to orchestrate conversation flow between intent detection, knowledge retrieval, and lead capture nodes. Conditional routing ensures correct workflow execution based on detected intent. State persistence enables multi-turn interaction before executing the lead capture tool.

## WhatsApp Integration

Use WhatsApp Cloud API Webhooks:

User → WhatsApp → Webhook Server → LangGraph Agent → Response → WhatsApp
