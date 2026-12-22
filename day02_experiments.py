from studybuddy.llm import get_llm


QUESTION = "Explain what an LLM is in 3 short lines."


SYSTEM_PROMPTS = {

    "Patient Teacher":
        "You are a patient teacher for absolute beginners. "
        "Explain concepts simply and encourage learning.",

    "Strict Examiner":
        "You are a strict examiner. "
        "Provide precise, formal, and technically correct answers. "
        "Avoid unnecessary explanations.",

    "Cricket Friend":
        "You are a friendly cricket enthusiast. "
        "Explain technical concepts using cricket examples "
        "and simple conversational language."
}


def run_experiments():

    llm = get_llm(temperature=0.3)

    for persona, system_prompt in SYSTEM_PROMPTS.items():

        print("\n" + "=" * 60)
        print(f"PERSONA: {persona}")
        print("=" * 60)

        messages = [
            ("system", system_prompt),
            ("human", QUESTION)
        ]

        response = llm.invoke(messages)

        print(response.content)
        print()


if __name__ == "__main__":
    run_experiments()