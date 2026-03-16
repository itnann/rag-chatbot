from langchain_chroma import Chroma
import config_data as config


class VectorStoreService(object):
    def __init__(self, embedding):
        """
        Initialize the vector store service.

        Args:
            embedding: The embedding model used by Chroma
                to convert text into vector representations.
        """
        self.embedding = embedding

        # Initialize the persistent Chroma vector store
        self.vector_store = Chroma(
            collection_name=config.collection_name,
            embedding_function=self.embedding,
            persist_directory=config.persist_directory,
        )

    def get_retriever(self):
        """
        Return a retriever object for similarity-based search.

        This retriever can be directly integrated into a chain
        for downstream retrieval-augmented generation (RAG).
        """
        return self.vector_store.as_retriever(
            search_kwargs={"k": config.similarity_threshold}
        )


if __name__ == '__main__':
    from langchain_openai import OpenAIEmbeddings

    # Create a retriever using the configured embedding model
    retriever = VectorStoreService(
        OpenAIEmbeddings(
            model=config.embedding_model_name,
            api_key=config.api_key,
            base_url=config.base_url
        )
    ).get_retriever()

    # Run a simple retrieval test query
    res = retriever.invoke("Weight: 130-150 jin, Recommended size")
    print(res)