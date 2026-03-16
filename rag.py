from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableWithMessageHistory, RunnableLambda
from file_history_store import get_history
from vector_stores import VectorStoreService
from langchain_openai import OpenAIEmbeddings
import config_data as config
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI


def print_prompt(prompt):
    print("=" * 20)
    print(prompt.to_string())
    print("=" * 20)

    return prompt


class RagService(object):
    def __init__(self):

        self.vector_service = VectorStoreService(
            embedding=OpenAIEmbeddings(
                        model=config.embedding_model_name,
                        api_key=config.api_key,
                        base_url=config.base_url
                        )
        )

        self.prompt_template = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "Answer the user's question mainly based on the reference materials I provide. "
                    "Keep the response concise and professional. Reference materials: {context}."
                ),
                ("system", "I will also provide the user's conversation history below:"),
                MessagesPlaceholder("history"),
                ("user", "Please answer the user's question: {input}")
            ]
        )

        self.chat_model = ChatOpenAI(
                                model=config.chat_model_name,
                                api_key=config.api_key,
                                base_url=config.base_url)

        self.chain = self.__get_chain()

    def __get_chain(self):
        """Get the final execution chain."""
        retriever = self.vector_service.get_retriever()

        def format_document(docs: list[Document]):
            if not docs:
                return "No relevant reference materials found."

            formatted_str = ""
            for doc in docs:
                formatted_str += f"Document chunk: {doc.page_content}\nDocument metadata: {doc.metadata}\n\n"

            return formatted_str

        def format_for_retriever(value: dict) -> str:
            return value["input"]

        def format_for_prompt_template(value):
            # {input, context, history}
            new_value = {}
            new_value["input"] = value["input"]["input"]
            new_value["context"] = value["context"]
            new_value["history"] = value["input"]["history"]
            return new_value

        chain = (
            {
                "input": RunnablePassthrough(),
                "context": RunnableLambda(format_for_retriever) | retriever | format_document
            } | RunnableLambda(format_for_prompt_template) | self.prompt_template | print_prompt | self.chat_model | StrOutputParser()
        )

        conversation_chain = RunnableWithMessageHistory(
            chain,
            get_history,
            input_messages_key="input",
            history_messages_key="history",
        )

        return conversation_chain


if __name__ == '__main__':
    # Session ID configuration
    session_config = {
        "configurable": {
            "session_id": "user_001",
        }
    }

    res = RagService().chain.invoke({"input": "Weight: 130-150 jin, Recommended size"}, session_config)
    print(res)
