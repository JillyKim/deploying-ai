## assignment_chat

This implementation is based on LangGraph's tools. 

The file main.py contains the llm model calls that controls the chat. Tools are in the files tools_*.py.

### Service 1: API Calls

+ Service 1 uses Fixer.io API to get live data of foreign exchange rates and currency.

### Service 2: Semantic Query

+ Service 2 provides a semantic query, with dataset extracted from: https://www.kaggle.com/datasets/andrewmvd/trip-advisor-hotel-reviews

### Service 3: D-day calculator

+ Service 3 calculates d-day for users, using python's local function.