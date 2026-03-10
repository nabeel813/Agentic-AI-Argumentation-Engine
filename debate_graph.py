import os
from groq import Groq
from langgraph.graph import StateGraph, END
from typing import TypedDict


client = Groq(api_key="Your groq api key")


def ask_pro_model(prompt):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


def ask_con_model(prompt):

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content



class DebateState(TypedDict):

    topic: str

    pro_round1: str
    con_round1: str

    pro_round2: str
    con_round2: str

    pro_round3: str
    con_round3: str

    judgement: str



# ROUND 1


def pro_round1_agent(state):

    topic = state["topic"]
    prompt = f"""
You are a professional debate champion.

Topic: {topic}

You support the PRO side.

Give 3 strong arguments supporting your side.

Rules:
- Bullet points
- Each point ONE sentence
- Evidence or reasoning must be included
- Be confident and persuasive
"""
    

    return {"pro_round1": ask_pro_model(prompt)}


def con_round1_agent(state):

    topic = state["topic"]
    pro = state["pro_round1"]
    prompt = f"""
Topic: {topic}

PRO arguments:
{pro}

You are the CON debater.

Your job is to ATTACK their arguments.

Rules:
- Quote the specific argument you are attacking
- Explain why it is weak or incorrect
- Provide a stronger counter-argument
- Maximum 3 responses
""" 
    

    return {"con_round1": ask_con_model(prompt)}



# ROUND 2


def pro_round2_agent(state):

    con = state["con_round1"]
    prompt = f"""
Opponent response:
{con}

You are PRO.

Your task:

1. Identify the weakest claim from CON
2. Explain why their criticism fails
3. Reinforce your original argument

Rules:
- Directly reference their statements
- Maximum 3 short responses
"""
    

    return {"pro_round2": ask_pro_model(prompt)}


def con_round2_agent(state):

    pro = state["pro_round2"]
    prompt = f"""
Opponent rebuttal:
{pro}

You are CON.

Your task:

1. Identify the flaw in PRO's defense
2. Show why their reasoning fails
3. Strengthen your counter argument

Rules:
- Directly attack their claims
- Maximum 3 responses
"""
    
    return {"con_round2": ask_con_model(prompt)}


# ROUND 3


def pro_round3_agent(state):

    topic = state["topic"]

    prompt = f"""
Topic: {topic}

You are PRO.

Give a powerful closing statement summarizing why your side wins.

Rules:
- Maximum 2 sentences
- Do NOT repeat earlier points
- Focus on strongest advantage
"""

    return {"pro_round3": ask_pro_model(prompt)}


def con_round3_agent(state):

    topic = state["topic"]

    prompt = f"""
Topic: {topic}

You are CON.

Give a powerful closing statement summarizing why your side wins.

Rules:
- Maximum 2 sentences
- Focus on defeating PRO's strongest claim
"""
    return {"con_round3": ask_con_model(prompt)}


# JUDGE

def judge_agent(state):

    prompt = f"""
You are a professional debate judge.

Topic:
{state["topic"]}

PRO SIDE ARGUMENTS:
{state["pro_round1"]}
{state["pro_round2"]}
{state["pro_round3"]}

CON SIDE ARGUMENTS:
{state["con_round1"]}
{state["con_round2"]}
{state["con_round3"]}

Evaluate the debate strictly.

Score both sides from 1 to 10 for:

1. Argument Strength
2. Logic
3. Rebuttal Quality
4. Persuasiveness

Return the result EXACTLY in this format:

PRO SIDE
Argument Strength: X/10
Logic: X/10
Rebuttal Quality: X/10
Persuasiveness: X/10
TOTAL: X/40

CON SIDE
Argument Strength: X/10
Logic: X/10
Rebuttal Quality: X/10
Persuasiveness: X/10
TOTAL: X/40

WINNER: PRO or CON

Explain briefly why the winner won (2 sentences).
"""

    

    return {"judgement": ask_pro_model(prompt)}



# BUILD GRAPH


builder = StateGraph(DebateState)

builder.add_node("pro_round1", pro_round1_agent)
builder.add_node("con_round1", con_round1_agent)

builder.add_node("pro_round2", pro_round2_agent)
builder.add_node("con_round2", con_round2_agent)

builder.add_node("pro_round3", pro_round3_agent)
builder.add_node("con_round3", con_round3_agent)

builder.add_node("judge", judge_agent)

builder.set_entry_point("pro_round1")

builder.add_edge("pro_round1", "con_round1")
builder.add_edge("con_round1", "pro_round2")
builder.add_edge("pro_round2", "con_round2")
builder.add_edge("con_round2", "pro_round3")
builder.add_edge("pro_round3", "con_round3")
builder.add_edge("con_round3", "judge")
builder.add_edge("judge", END)

graph = builder.compile()




def run_debate(topic):

    initial_state = {"topic": topic}

    final_state = {
        "topic": topic,
        "pro_round1": "",
        "con_round1": "",
        "pro_round2": "",
        "con_round2": "",
        "pro_round3": "",
        "con_round3": "",
        "judgement": ""
    }

    for step in graph.stream(initial_state):

        for node_output in step.values():

            for key, value in node_output.items():
                final_state[key] = value

    return final_state