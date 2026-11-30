import numpy as np
import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()


# FUNCTION 1: Get User Data
def get_user_data():
    print("\n===== NUMPY STATISTICS ANALYZER =====")

    values = []

    for i in range(10):
        number = float(input(f"Enter number {i + 1}: "))
        values.append(number)

    data = np.array(values)

    return data


# FUNCTION 2: Calculate Statistics
def calculate_statistics(data):

    mean = np.mean(data)
    median = np.median(data)
    maximum = np.max(data)
    minimum = np.min(data)
    total = np.sum(data)

    print("\n===== STATISTICAL RESULTS =====")
    print("Mean:", mean)
    print("Median:", median)
    print("Maximum:", maximum)
    print("Minimum:", minimum)
    print("Sum:", total)

    return mean, median, maximum, minimum, total


# FUNCTION 3: Perform Array Operations
def filter_data(data, mean):

    sorted_data = np.sort(data)

    greater_values = data[data > mean]

    print("\n===== ARRAY OPERATIONS =====")
    print("Sorted Numbers:", sorted_data)
    print("Numbers Greater Than Mean:", greater_values)

    return sorted_data, greater_values


# FUNCTION 4: Generate AI Explanation
def get_ai_explanation(mean, median, maximum, minimum, total):

    api_key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

    if not api_key:
        print("Error: GROQ_API_KEY is missing from .env file.")
        return None

    client = Groq(api_key=api_key)

    prompt = f"""
    Explain these statistical results in simple English:

    Mean: {mean}
    Median: {median}
    Maximum: {maximum}
    Minimum: {minimum}
    Sum: {total}

    Give a short and easy-to-understand explanation.
    """

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        explanation = response.choices[0].message.content

        print("\n===== AI GENERATED EXPLANATION =====")
        print(explanation)

        return explanation

    except Exception as e:
        print("\nGroq API Error:", e)
        return None


# MAIN FUNCTION
def main():

    data = get_user_data()

    results = calculate_statistics(data)

    mean, median, maximum, minimum, total = results

    filter_data(data, mean)

    get_ai_explanation(mean, median, maximum, minimum, total)


# PROGRAM EXECUTION
if __name__ == "__main__":
    main()