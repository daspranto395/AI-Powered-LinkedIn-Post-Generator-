import os
from typing import Literal

from dotenv import load_dotenv
from pydantic import BaseModel, Field

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableBranch,
    RunnableLambda,
    RunnablePassthrough,
)

# Load API key and model configuration from .env
load_dotenv()


# -----------------------------------------------
# 1. Define the topic classification structure
# -----------------------------------------------

class TopicRoute(BaseModel):
    """Classification result used by the conditional router."""

    category: Literal["Tech", "General"] = Field(
        description=(
            "Use Tech for technology-related topics. "
            "Otherwise, use General."
        )
    )


# -----------------------------------------------
# 2. Build the AI Agent
# -----------------------------------------------

def build_agent():

    # Get Groq API key
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is missing. "
            "Add your Groq API key to the .env file."
        )

    # Select Groq model
    model_name = os.getenv(
        "GROQ_MODEL",
        "llama-3.3-70b-versatile"
    )

    # Initialize Groq LLM
    llm = ChatGroq(
        model=model_name,
        api_key=api_key,
        temperature=0.7
    )

    # -------------------------------------------
    # 3. Conditional Routing Agent
    # -------------------------------------------

    router_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are a topic classification agent.

            Analyze the user's topic and classify it
            into exactly one of these categories:

            1. Tech
            2. General

            Tech includes:
            - Artificial Intelligence
            - Software development
            - Healthcare technology
            - Cybersecurity
            - Data science
            - Robotics
            - Cloud computing
            - Technology-related subjects

            General includes:
            - Leadership
            - Career development
            - Remote work productivity
            - Communication
            - Teamwork
            - Education
            - Personal development
            - Other non-technical subjects

            Return only the structured classification.
            """
        ),
        (
            "human",
            "Topic: {topic}"
        )
    ])

    # Router returns a validated Tech or General category
    router = (
        router_prompt
        | llm.with_structured_output(TopicRoute)
    )

    # -------------------------------------------
    # 4. Tech Writer Agent
    # -------------------------------------------

    tech_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are the Tech Writer Agent.

            Your job is to write professional LinkedIn
            posts about technology-related topics.

            Requirements:

            - Write in the user's selected language.
            - Write 2 to 4 short paragraphs.
            - Use a professional and engaging tone.
            - Make the content informative and valuable.
            - Explain technical ideas clearly.
            - Avoid unsupported claims.
            - Avoid excessive technical jargon.
            - End with a thoughtful question or
              a clear call-to-action.

            Return only the LinkedIn post.
            Do not include a title or explanation.
            """
        ),
        (
            "human",
            "Topic: {topic}\nLanguage: {language}"
        )
    ])

    tech_writer = (
        tech_prompt
        | llm
        | StrOutputParser()
    )

    # -------------------------------------------
    # 5. General Writer Agent
    # -------------------------------------------

    general_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are the General Writer Agent.

            Your job is to write professional LinkedIn
            posts about non-technology-related topics.

            Requirements:

            - Write in the user's selected language.
            - Write 2 to 4 short paragraphs.
            - Use a professional and engaging tone.
            - Make the content useful and relatable.
            - Avoid generic filler.
            - End with a thoughtful question or
              a clear call-to-action.

            Return only the LinkedIn post.
            Do not include a title or explanation.
            """
        ),
        (
            "human",
            "Topic: {topic}\nLanguage: {language}"
        )
    ])

    general_writer = (
        general_prompt
        | llm
        | StrOutputParser()
    )

    # -------------------------------------------
    # 6. Conditional Handover
    # -------------------------------------------

    # If category is Tech, use the Tech Writer Agent
    tech_branch = RunnablePassthrough.assign(
        writer=RunnableLambda(
            lambda state: "Tech Writer Agent"
        ),
        post=tech_writer
    )

    # Otherwise, use the General Writer Agent
    general_branch = RunnablePassthrough.assign(
        writer=RunnableLambda(
            lambda state: "General Writer Agent"
        ),
        post=general_writer
    )

    # The router classifies the topic first.
    # RunnableBranch selects the appropriate writer.
    classify_and_route = (
        RunnablePassthrough.assign(
            route=router
        )
        | RunnableBranch(
            (
                lambda state:
                    state["route"].category == "Tech",
                tech_branch
            ),
            general_branch
        )
    )

    return classify_and_route


# -----------------------------------------------
# 7. Generate LinkedIn Post
# -----------------------------------------------

def generate_post(topic: str, language: str):

    topic = topic.strip()
    language = language.strip()

    if not topic:
        raise ValueError("Topic cannot be empty.")

    if not language:
        raise ValueError("Language cannot be empty.")

    agent = build_agent()

    result = agent.invoke({
        "topic": topic,
        "language": language
    })

    return result


# -----------------------------------------------
# 8. Main Application
# -----------------------------------------------

def main():

    print("\nAI-Powered LinkedIn Post Generator")
    print("----------------------------------")

    topic = input(
        "Enter topic: "
    ).strip()

    language = input(
        "Enter language (e.g., English, Spanish, Bengali): "
    ).strip()

    try:

        result = generate_post(
            topic,
            language
        )

        print("\nTopic category:")
        print(result["route"].category)

        print("\nSelected agent:")
        print(result["writer"])

        print("\nGenerated LinkedIn post:\n")
        print(result["post"])

    except Exception as exc:

        print(
            f"\nCould not generate the post: {exc}"
        )


# -----------------------------------------------
# 9. Run Application
# -----------------------------------------------

if __name__ == "__main__":
    main()