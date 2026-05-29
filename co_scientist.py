import g4f
import json

def call_ai(prompt):
    """Helper to call a free AI model using g4f."""
    try:
        response = g4f.ChatCompletion.create(
            model=g4f.models.default,
            messages=[{"role": "user", "content": prompt}],
        )
        return response
    except Exception as e:
        return f"Error calling AI: {e}"

def generation_agent(topic):
    """Proposes initial focus areas and novel hypotheses grounded in scientific literature and data."""
    prompt = f"Act as a Generation Agent. Propose 3 novel and diverse scientific hypotheses related to this topic: '{topic}'. Format your response as a numbered list of hypotheses, with a brief explanation for each."
    return call_ai(prompt)

def proximity_agent(hypotheses_text):
    """Maps and clusters generated hypotheses to help ensure a diverse, comprehensive exploration of the research space."""
    prompt = f"Act as a Proximity Agent. Here are some scientific hypotheses:\n{hypotheses_text}\n\nGroup these hypotheses into distinct categories or clusters based on their core ideas. Summarize each cluster to ensure we have a diverse exploration of the research space."
    return call_ai(prompt)

def reflection_agent(hypothesis):
    """Acts as a virtual peer reviewer, critically evaluating hypotheses for correctness, quality, and novelty."""
    prompt = f"Act as a Reflection Agent (peer reviewer). Critically evaluate the following hypothesis for correctness, scientific quality, novelty, and testability. Point out any potential flaws or assumptions:\n{hypothesis}"
    return call_ai(prompt)

def ranking_agent(debated_ideas):
    """Orchestrates an idea tournament, using pairwise comparisons and simulated scientific debates to prioritize the most promising paths and hypotheses."""
    prompt = f"Act as a Ranking Agent. Here are some hypotheses along with their peer reviews:\n{debated_ideas}\n\nRank these hypotheses from most promising to least promising. Explain your ranking based on their novelty, testability, and potential impact."
    return call_ai(prompt)

def evolution_agent(ranked_hypotheses):
    """Continuously refines, combines, and builds upon the top-ranked hypotheses in the tournament to help iteratively improve their quality."""
    prompt = f"Act as an Evolution Agent. Here are the top-ranked hypotheses:\n{ranked_hypotheses}\n\nRefine, combine, and build upon these ideas to create one improved, highly robust, and testable master hypothesis. Detail the specific experiments needed to test it."
    return call_ai(prompt)

def meta_review_agent(evolved_hypothesis):
    """Synthesizes insights from the debates and idea tournament to continuously optimize the system and generates the final research proposal for the scientist to review."""
    prompt = f"Act as a Meta-Review Agent. Based on this evolved master hypothesis:\n{evolved_hypothesis}\n\nSynthesize a final, concise research proposal. Include: 1) Title, 2) Background/Rationale, 3) The Hypothesis, 4) Proposed Methodology/Experiments, 5) Potential Impact."
    return call_ai(prompt)

def supervisor_agent(topic):
    """Acts as an adaptive planner orchestrating the agent coalition."""
    print(f"--- Starting Co-Scientist Run for Topic: {topic} ---\n")

    print("1. Generation Agent running...")
    hypotheses = generation_agent(topic)
    print(f"Generated Hypotheses:\n{hypotheses}\n")

    print("2. Proximity Agent running...")
    clusters = proximity_agent(hypotheses)
    print(f"Clustered Space:\n{clusters}\n")

    # Simulate extracting individual hypotheses for review
    print("3. Reflection Agent running...")
    # Since we're dealing with text, we'll ask the reflection agent to review the clusters directly for simplicity in this demo
    critiques = reflection_agent(clusters)
    print(f"Critiques:\n{critiques}\n")

    print("4. Ranking Agent running...")
    ranked = ranking_agent(f"Clusters and Hypotheses:\n{clusters}\n\nCritiques:\n{critiques}")
    print(f"Ranked Ideas:\n{ranked}\n")

    print("5. Evolution Agent running...")
    evolved = evolution_agent(ranked)
    print(f"Evolved Master Hypothesis:\n{evolved}\n")

    print("6. Meta-Review Agent running...")
    proposal = meta_review_agent(evolved)
    print(f"--- Final Research Proposal ---\n{proposal}\n")

    return proposal

if __name__ == "__main__":
    topic = "New approaches to combatting antimicrobial resistance (AMR)"
    supervisor_agent(topic)
