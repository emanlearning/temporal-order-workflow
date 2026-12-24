# E-commerce Order Workflow 
 
A small project I made to learn how [Temporal](https://temporal.io/) works with Python.
 
It runs a pretend online order in three steps:
 
1. Reserve the item
2. Process the payment
3. Send a confirmation
 
The payment **fails on purpose** the first time, so I can see Temporal retry it automatically (up to 5 attempts, 1 second apart).
 
Nothing real happens here. No money is charged and no email is sent.

I also added the graphify here to make the graph of whole project.
 
## Files
 
| File | What it does |
|---|---|
| `activities.py` | The three steps |
| `workflow.py` | Runs the steps in order and sets the retry rules |
| `main.py` | Starts the worker and runs one order |
 
## How to run
 
You need Python and the [Temporal CLI](https://docs.temporal.io/cli).
 
Install the library:
 
```bash
pip install temporalio
```
 
Start the Temporal server and keep it running:
 
```bash
temporal server start-dev
```
 
In a second terminal:
 
```bash
python main.py
```
 
You can watch the workflow and its history at http://localhost:8233.
 
## What I learned
 
- The difference between a workflow and an activity
- How retries work
- How a worker picks up tasks from a task queue
 
## Ideas for later
 
- Take order details as input instead of writing them in the code
- Release the reserved item if payment keeps failing
