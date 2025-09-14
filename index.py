import re

def classify_question(question: str) -> str:
    """
    Classifies a user question as 'factual', 'opinion', or 'math'.

    Args:
        question: The user's question as a string.

    Returns:
        A string representing the classification ('factual', 'opinion', or 'math').
    """
    question_lower = question.lower()

    # Heuristic-based classification
    if any(word in question_lower for word in ['what is', 'when was', 'who is', 'where is', 'how many', 'define', 'list']):
        return "factual"
    elif any(word in question_lower for word in ['do you think', 'in your opinion', 'best way to', 'should', 'is it good']):
        return "opinion"
    elif any(char.isdigit() and any(op in question_lower for op in ['+', '-', '*', '/', 'x', 'plus', 'minus', 'times', 'divided by', 'equal']) for char in question_lower):
        return "math"
    else:
        # Default to factual if no clear keywords are found
        return "factual"

def LLM_support(question: str) -> str:
    """
    This function demonstrates how an LLM could provide a more robust
    classification by sending the question to an LLM API.
    
    In a real-world scenario, the LLM would be called here.
    The example below simulates the response for demonstration purposes.

    Args:
        question: The user's question as a string.

    Returns:
        A more nuanced classification from an LLM.
    """
    # Placeholder for a real LLM API call
    # Example using a hypothetical LLM service
    # import requests
    # api_url = "https://your-llm-api-endpoint.com/classify"
    # payload = {"text": question}
    # response = requests.post(api_url, json=payload)
    # return response.json().get("classification")

    # This is a hardcoded example to show the concept
    if "is the best movie" in question.lower():
        return "LLM_opinion (nuanced)"
    elif "calculate the area" in question.lower():
        return "LLM_math (nuanced)"
    else:
        return "LLM_factual (nuanced)"

def main():
    """
    Main function to test the question classifier.
    """
    questions = [
        "What is the capital of France?",  # Factual
        "What is the best way to learn Python?", # Opinion
        "Calculate 5 times 6.",             # Math
        "Do you think artificial intelligence is good?", # Opinion
        "Who wrote 'Romeo and Juliet'?",      # Factual
        "What is the sum of 10 and 15?",      # Math
        "How do you feel about the weather today?", # Opinion
        "What's the capital of China?", # Factual - a tricky one for the current code.
    ]

    print("--- Heuristic-based Classification ---")
    for q in questions:
        classification = classify_question(q)
        print(f'Question: "{q}" -> Classification: {classification}')

    print("\n--- LLM-based Classification (Simulated) ---")
    for q in questions:
        classification = LLM_support(q)
        print(f'Question: "{q}" -> Classification: {classification}')

if __name__ == "__main__":
    main()
