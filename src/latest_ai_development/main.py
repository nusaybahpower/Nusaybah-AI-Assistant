import sys
import warnings

from datetime import datetime

from latest_ai_development.crew import LatestAiDevelopment

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew using agents loaded from YAML.
    """
    inputs = {
        'topic': 'Nusayba Power and Stich',
        'current_year': str(datetime.now().year)
    }
    try:
        # Optionally, you can pass agents to LatestAiDevelopment if needed
        LatestAiDevelopment().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")
    

def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        'topic': 'Nusayba Power and Stich',
        'current_year': str(datetime.now().year)
    }
    try:
        # Optionally, you can pass agents to LatestAiDevelopment if needed
        LatestAiDevelopment().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        LatestAiDevelopment().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "Nusayba Power and Stich",
        "current_year": str(datetime.now().year)
    }
    
    try:
        LatestAiDevelopment().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

if __name__ == "__main__":
    run()
