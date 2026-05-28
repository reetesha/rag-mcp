This demo mirrors the architecture used in enterprise copilots, where a routing layer orchestrates retrieval, tools, and LLM inference.
In large organizations this routing layer is often implemented using agent frameworks or orchestration layers like LangGraph or Semantic Kernel.

RAG works well for static knowledge but is not suitable for:

I built a GenAI assistant that routes user queries between a retrieval pipeline and backend tools.
The system uses embeddings and a vector database for knowledge retrieval and a tool layer for real-time operations.
This pattern is commonly used in enterprise copilots to balance accuracy, latency, and cost.

real-time data
transactional workflows
operational systems

That’s why tool integration is essential in enterprise GenAI systems.


**Steps to run the app:**

1. pip3 install -r requirements.txt
2. Run the app
   
**streamlit run src/app.py**

Step 1 — Problem Statement

I built a small enterprise assistant to demonstrate how modern GenAI systems combine retrieval and tools.

Step 2 — High-Level Flow

A user asks a question in a Streamlit UI.
The request goes through a routing layer that decides whether the query should be answered from documents using RAG or from live systems using tools.

Step 3 — RAG Path Explanation

If the question is knowledge-based, the system retrieves relevant chunks from a vector database and sends them to the LLM to generate a grounded answer.

Step 4 — Tool / MCP Path

If the question requires real-time or structured data, the router calls a backend tool or API.
This pattern is similar to MCP-style architectures where tools are registered and invoked dynamically.

Step 5 — Why This Matters

This architecture is commonly used in enterprise copilots because:

RAG handles unstructured knowledge

Tools handle transactional or live data

The routing layer controls latency and cost

**Sample Input Questions to Try**
**Easy queries (direct match)**

How many sick leaves are allowed?

How many annual leaves do employees get?

Is remote work allowed?

Medium queries (semantic retrieval)

These test embeddings better:

What is the leave policy?

Can employees work from home?

What benefits do employees receive?

Hard queries (multi-line retrieval)
Tell me about company policies related to employees.

What rules should employees follow regarding expenses?


These test chunk retrieval and context joining.


**Architecture Diagram — RAG + MCP Enterprise Assistant**

How to Scale a GenAI (RAG + Tools) System to Millions of Users

When scaling, you solve four real bottlenecks:

1. Latency
2. Cost
3. Throughput
4. Reliability

The solution is:

- caching
- streaming
- async pipelines
- distributed services

What Changes When Scaling

At small scale:
UI → RAG → LLM

At enterprise scale:
UI → Gateway → Router → Cache → Async Services → LLM


1. Caching (Huge Impact)
Caching reduces:

- latency
- cost
- load on LLM

There are 3 important caches:

Query Cache
Same question → same answer

Example:
"What is leave policy?"

Store:
query → response


Tools:
- Redis
- DynamoDB
- Memcached

Embedding Cache

Avoid recomputing embeddings.
text → embedding


This saves:
- time
- API cost

Retrieval Cache

Store:
query → retrieved chunks


In large-scale systems, caching reduces LLM calls by 40–70%, which directly impacts cost and latency.

2. Streaming Responses

Without streaming:
User waits 5–10 seconds.

With streaming:
User sees response in <1 second.

Implementation:

Server-Sent Events (SSE)
- WebSockets
- LLM returns tokens progressively.

Architecture:
LLM → Token Stream → Gateway → UI


Streaming improves perceived latency even when model inference time remains constant.

This shows product thinking.

3. Async Pipelines

Some operations should NOT block the user.

Examples:

indexing documents

large retrieval jobs

tool workflows

analytics logging

Use:

Kafka

RabbitMQ

SQS

Flow:

User Query
   ↓
Router
   ↓
Queue
   ↓
Workers process asynchronously


Async pipelines decouple ingestion, retrieval, and inference, allowing horizontal scaling.

4. Distributed Vector DB

At small scale:
FAISS local

At scale:

Pinecone
Weaviate
Milvus

Reasons:

sharding

replication

distributed search

5. Horizontal Scaling of LLM Layer

Use:

multiple inference workers

load balancer

autoscaling

Load Balancer
   ↓
LLM Worker 1
LLM Worker 2
LLM Worker 3

6. Observability (Critical at Scale)

Monitor:

latency
token usage
hallucination rate
retrieval quality

Tools:
Prometheus
Grafana
LangSmith

7. Guardrails and Safety

At scale:

- prompt injection protection
- PII filtering
- output moderation

8. Cost Control Layer

Enterprises implement:

- token budgets
- caching thresholds
- fallback models

Example:

cheap model → expensive model fallback

9. Reliability Patterns

Use:

- circuit breakers
- retries
- fallback responses


I would introduce a routing and caching layer to reduce LLM calls, use streaming to improve latency, and decouple ingestion and retrieval using async pipelines.
The vector store and inference layers would be horizontally scalable and monitored using observability tooling.


To scale a GenAI system, I would separate the system into independently scalable components.
The first step is introducing caching at the query, embedding, and retrieval layers to reduce model calls and latency.
Then I would implement streaming responses so users receive tokens progressively.
For heavy workloads like indexing and ingestion, I would use async pipelines with message queues to decouple processing.
Finally, I would scale vector search and inference horizontally behind load balancers and add observability and cost monitoring.

**App Output :**
From Reetesh Agrawal









