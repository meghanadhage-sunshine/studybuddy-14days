from studybuddy.llm import get_llm


def main():

    llm = get_llm()

    messages = [
        (
            "system",
            "You are a patient teacher for absolute beginners."
        ),
        (
            "human",
            "Explain what an LLM is in 3 short lines."
        )
    ]

    response = llm.invoke(messages)

    print("\n=== First LLM Response ===\n")
    print(response.content)


if __name__ == "__main__":
    main()