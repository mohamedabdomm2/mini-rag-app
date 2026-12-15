from enum import Enum

class LLMEnums(Enum):

    #Enum class for LLMs (Large Language Models).
    OPENAI = "openai"
    COHERE = "cohere"

class OpenAIEnums(Enum):

    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"

class CohereEnums(Enum):

    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
    DOCUMENT = "search_document"
    QUERY = "search_query"

class DocumentTypesEnums(Enum):

    DOCUMENT = "document"
    QUERY = "query"
    