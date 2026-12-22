from studybuddy.llm import get_llm


SYSTEM_PROMPT = (
    "You are a creative teacher who explains AI concepts "
    "using simple real-world examples."
)

QUESTION = (
    "Explain what an LLM is using a creative analogy "
    "in 3 short lines."
)


def test_temperature(temperature):

    print("\n" + "=" * 60)
    print(f"TEMPERATURE: {temperature}")
    print("=" * 60)

    llm = get_llm(temperature=temperature)

    response = llm.invoke([
        ("system", SYSTEM_PROMPT),
        ("human", QUESTION)
    ])

    print(response.content)

if __name__ == "__main__":

    test_temperature(0)

    test_temperature(1)