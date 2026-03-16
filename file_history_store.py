import json
import os
from typing import Sequence
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage, message_to_dict, messages_from_dict


def get_history(session_id):
    return FileChatMessageHistory(session_id, "./chat_history")


class FileChatMessageHistory(BaseChatMessageHistory):
    def __init__(self, session_id, storage_path):
        self.session_id = session_id        # Session ID
        self.storage_path = storage_path    # Folder path used to store files for different session IDs
        # Full file path
        self.file_path = os.path.join(self.storage_path, self.session_id)

        # Make sure the folder exists
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

    def add_messages(self, messages: Sequence[BaseMessage]) -> None:
        # Sequence is similar to list or tuple
        all_messages = list(self.messages)      # Existing message list
        all_messages.extend(messages)           # Merge new messages with existing ones into one list

        # Write the updated data back to the local file
        # Writing class objects directly will result in binary data
        # To make storage easier, convert BaseMessage objects to dictionaries
        # and save them as JSON strings with the json module
        # Official helper: message_to_dict converts a single BaseMessage object into a dictionary
        # new_messages = []
        # for message in all_messages:
        #     d = message_to_dict(message)
        #     new_messages.append(d)

        new_messages = [message_to_dict(message) for message in all_messages]
        # Write data into the file
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(new_messages, f)

    @property       # @property turns the messages method into a member attribute
    def messages(self) -> list[BaseMessage]:
        # Current file content: list[dict]
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                messages_data = json.load(f)    # Returned value: list[dict]
                return messages_from_dict(messages_data)
        except FileNotFoundError:
            return []

    def clear(self) -> None:
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump([], f)
