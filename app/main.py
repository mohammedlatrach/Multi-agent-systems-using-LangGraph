from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage

from workflows.portfolio_workflow import build_portfolio_workflow

MODEL_NAME = "gemini-3.5-flash-lite"
MODEL_PROVIDER = "google_genai"

REPORT_FILE_NAME = "report.md"
USER_QUESTION = "Analyze the portfolio in portfolio.json and write a full report."


def save_report_to_file(final_messages: list):
    for message in final_messages:
        if message.name == "doc_writer_agent":
            with open(REPORT_FILE_NAME, "w", encoding="utf-8") as report_file:
                report_file.write(message.text)
            print(f"Report saved in {REPORT_FILE_NAME}")


def main():
    # 1. Load the API keys from the .env file
    load_dotenv()

    # 2. Create the LLM once: all agents will share it
    llm = init_chat_model(MODEL_NAME, model_provider=MODEL_PROVIDER, temperature=0)

    # 3. Build the workflow
    portfolio_workflow = build_portfolio_workflow(llm)

    # 4. Run it with the user's question
    first_message = HumanMessage(USER_QUESTION)
    final_state = portfolio_workflow.invoke({"messages": [first_message]})

    # 5. Save the report and show the last message
    save_report_to_file(final_state["messages"])
    print(final_state["messages"][-1].text)


if __name__ == "__main__":
    main()