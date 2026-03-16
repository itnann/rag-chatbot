"""
Knowledge base utilities for local document ingestion.
"""
import os
import config_data as config
import hashlib
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime


def check_md5(md5_str: str):
    """Check whether the given MD5 hash has already been processed.

    Returns:
        False: the content is new and has not been indexed before.
        True: the content already exists in the registry.
    """
    if not os.path.exists(config.md5_path):
        # If the registry file does not exist yet, create an empty one.
        # In this case, the current content is definitely new.
        open(config.md5_path, 'w', encoding='utf-8').close()
        return False
    else:
        for line in open(config.md5_path, 'r', encoding='utf-8').readlines():
            line = line.strip()     # Remove surrounding spaces and line breaks.
            if line == md5_str:
                return True         # The same content has already been indexed.

        return False


def save_md5(md5_str: str):
    """Append the given MD5 hash to the local registry file."""
    with open(config.md5_path, 'a', encoding="utf-8") as f:
        f.write(md5_str + '\n')


def get_string_md5(input_str: str, encoding='utf-8'):
    """Convert the input string into its MD5 hash representation."""

    # Encode the input string as a byte sequence.
    str_bytes = input_str.encode(encoding=encoding)

    # Create an MD5 object and update it with the byte content.
    md5_obj = hashlib.md5()     # Create the MD5 hash object.
    md5_obj.update(str_bytes)   # Feed the byte sequence into the hash object.
    md5_hex = md5_obj.hexdigest()       # Generate the hexadecimal digest string.

    return md5_hex


class KnowledgeBaseService(object):
    def __init__(self):
        # Create the local persistence directory if it does not exist.
        os.makedirs(config.persist_directory, exist_ok=True)

        self.chroma = Chroma(
            collection_name=config.collection_name,     # Name of the vector collection.
            embedding_function=OpenAIEmbeddings(
                model=config.embedding_model_name,
                api_key=config.api_key,
                base_url=config.base_url
            ),  # Embedding model used to convert text into vectors.
            persist_directory=config.persist_directory,     # Local folder used to persist the vector database.
        )     # Chroma vector store instance.

        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,       # Maximum length of each text chunk after splitting.
            chunk_overlap=config.chunk_overlap,     # Number of overlapping characters between adjacent chunks.
            separators=config.separators,       # Natural separators used to split long text.
            length_function=len,                # Use Python's built-in len() to measure text length.
        )     # Text splitter instance.

    def upload_by_str(self, data: str, filename):
        """Vectorize the input string and store it in the vector database."""
        # First, generate the MD5 hash of the incoming text.
        md5_hex = get_string_md5(data)

        if check_md5(md5_hex):
            return "[Skipped] The content already exists in the knowledge base."

        if len(data) > config.max_split_char_number:
            knowledge_chunks: list[str] = self.spliter.split_text(data)
        else:
            knowledge_chunks = [data]

        metadata = {
            "source": filename,
            # Example timestamp format: 2025-01-01 10:00:00
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator": "itnan",
        }

        self.chroma.add_texts(      # Add the chunked content into the vector store.
            # iterable -> list / tuple
            knowledge_chunks,
            metadatas=[metadata for _ in knowledge_chunks],
        )

        # Record the MD5 hash after the content has been successfully indexed.
        save_md5(md5_hex)

        return "[Success] The content has been indexed into the vector store."


if __name__ == '__main__':
    service = KnowledgeBaseService()
    r = service.upload_by_str("Have a good day!", "testfile")
    print(r)
