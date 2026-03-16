
md5_path = "./md5.text"


# Chroma
collection_name = "rag"
persist_directory = "./chroma_db"


# spliter
chunk_size = 1000
chunk_overlap = 100
separators = ["\n\n", "\n", ".", "!", "?", "。", "！", "？", " ", ""]
max_split_char_number = 1000

#
similarity_threshold = 1

# model configuration
embedding_model_name = "text-embedding-3-small"
chat_model_name = "gpt-4o-mini"
api_key = ""  # input your api key here
base_url = "https://aihubmix.com/v1"


session_config = {
        "configurable": {
            "session_id": "user_001",
        }
    }
