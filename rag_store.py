# # rag_store.py

# DATA = [
#     {
#         "error": "ZeroDivisionError",
#         "root_cause": "Division by zero",
#         "explanation": "Occurs when a number is divided by zero",
#         "fix": "Ensure denominator is not zero before division"
#     },
#     {
#         "error": "IndexError",
#         "root_cause": "Index out of range",
#         "explanation": "Accessing an index that does not exist",
#         "fix": "Validate index before accessing list"
#     },
#     {
#         "error": "KeyError",
#         "root_cause": "Key not found",
#         "explanation": "Dictionary key does not exist",
#         "fix": "Check if key exists before accessing"
#     },
#     {
#         "error": "TypeError",
#         "root_cause": "Invalid data type",
#         "explanation": "Operation performed on incompatible data types",
#         "fix": "Ensure correct data types are used"
#     }
# ]

# def retrieve_error_solution(query: str):
#     query = query.lower()

#     for item in DATA:
#         if item["error"].lower() in query:
#             return item

#     return None



# rag_store.py

# from sentence_transformers import SentenceTransformer
# from sklearn.metrics.pairwise import cosine_similarity
# import numpy as np

# # ✅ Load embedding model once
# model = SentenceTransformer("all-MiniLM-L6-v2")

# # ✅ Knowledge base (can expand later)
# data = [
#     {
#         "text": "ZeroDivisionError occurs when a number is divided by zero",
#         "root_cause": "Division by zero",
#         "explanation": "Occurs when denominator becomes zero",
#         "fix": "Ensure denominator is not zero before division"
#     },
#     {
#         "text": "IndexError occurs when accessing list index out of range",
#         "root_cause": "Index out of range",
#         "explanation": "Accessing an index that does not exist",
#         "fix": "Validate index before accessing list"
#     },
#     {
#         "text": "KeyError occurs when accessing a missing dictionary key",
#         "root_cause": "Missing key in dictionary",
#         "explanation": "Trying to access a key that does not exist",
#         "fix": "Check if key exists before accessing"
#     }
# ]

# # ✅ Precompute embeddings
# texts = [item["text"] for item in data]
# embeddings = model.encode(texts)


# def retrieve_error_solution(query, threshold=0.5):
#     # Encode query
#     query_embedding = model.encode([query])

#     # Compute similarity
#     scores = cosine_similarity(query_embedding, embeddings)[0]

#     # Get best match
#     best_idx = np.argmax(scores)
#     best_score = scores[best_idx]

#     # ✅ If similarity is strong → return result
#     if best_score >= threshold:
#         return data[best_idx]

#     return None


# # rag_store.py

# from sentence_transformers import SentenceTransformer
# from sklearn.metrics.pairwise import cosine_similarity
# import numpy as np

# # -------------------------
# # Load embedding model (once)
# # -------------------------
# model = SentenceTransformer("all-MiniLM-L6-v2")

# # -------------------------
# # Knowledge base
# # -------------------------
# data = [
#     {
#         "text": "ZeroDivisionError occurs when a number is divided by zero",
#         "root_cause": "Division by zero",
#         "explanation": "Occurs when denominator becomes zero",
#         "fix": "Ensure denominator is not zero before division"
#     },
#     {
#         "text": "IndexError occurs when accessing list index out of range",
#         "root_cause": "Index out of range",
#         "explanation": "Accessing an index that does not exist",
#         "fix": "Validate index before accessing list"
#     },
#     {
#         "text": "KeyError occurs when accessing a missing dictionary key",
#         "root_cause": "Missing key in dictionary",
#         "explanation": "Trying to access a key that does not exist",
#         "fix": "Check if key exists before accessing"
#     }
# ]

# # -------------------------
# # Precompute embeddings
# # -------------------------
# texts = [item["text"] for item in data]
# embeddings = model.encode(texts, convert_to_numpy=True)


# # -------------------------
# # Retrieval function (IMPROVED)
# # -------------------------
# def retrieve_error_solution(query: str, threshold: float = 0.3, gap: float = 0.1):
    
#     # Encode query
#     query_embedding = model.encode([query], convert_to_numpy=True)

#     # Compute similarity
#     scores = cosine_similarity(query_embedding, embeddings)[0]

#     # Sort scores (descending)
#     top_indices = np.argsort(scores)[::-1]

#     best_idx = top_indices[0]
#     best_score = scores[best_idx]

#     # Handle case where only one item exists
#     if len(top_indices) > 1:
#         second_score = scores[top_indices[1]]
#     else:
#         second_score = 0

#     # -------------------------
#     # Debug logs (optional)
#     # -------------------------
#     print("Query:", query)
#     print("Scores:", scores)
#     print("Best score:", best_score)

#     # -------------------------
#     # Strong filtering logic
#     # -------------------------
#     if best_score >= threshold and (best_score - second_score) > gap:
#         return data[best_idx]

#     return None


# rag_store.py

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# -------------------------
# Load embedding model (once)
# -------------------------
model = SentenceTransformer("all-MiniLM-L6-v2")

# -------------------------
# Knowledge base (EXPANDED)
# -------------------------
data = [
    {
        "text": "ZeroDivisionError occurs when a number is divided by zero",
        "root_cause": "Division by zero",
        "explanation": "Occurs when denominator becomes zero",
        "fix": "Ensure denominator is not zero before division"
    },
    {
        "text": "IndexError occurs when accessing list index out of range",
        "root_cause": "Index out of range",
        "explanation": "Accessing an index that does not exist",
        "fix": "Validate index before accessing list"
    },
    {
        "text": "KeyError occurs when accessing a missing dictionary key",
        "root_cause": "Missing key in dictionary",
        "explanation": "Trying to access a key that does not exist",
        "fix": "Check if key exists before accessing"
    },
    {
        "text": "TypeError occurs when incompatible data types are used together",
        "root_cause": "Type mismatch",
        "explanation": "Operation performed on incompatible data types",
        "fix": "Ensure operands are of compatible types"
    },
    {
        "text": "ValueError occurs when a function receives an invalid value",
        "root_cause": "Invalid value provided",
        "explanation": "Input value is not acceptable for the operation",
        "fix": "Validate input before processing"
    },
    {
        "text": "FileNotFoundError occurs when file path does not exist",
        "root_cause": "File not found",
        "explanation": "Specified file path is incorrect or file is missing",
        "fix": "Check file path and ensure file exists"
    },
    {
        "text": "ConnectionRefusedError occurs when connection is refused by server",
        "root_cause": "Connection refused",
        "explanation": "Target server is not accepting connections",
        "fix": "Check server status and network connectivity"
    }
]

# -------------------------
# Precompute embeddings
# -------------------------
texts = [item["text"] for item in data]
embeddings = model.encode(texts, convert_to_numpy=True)


# -------------------------
# Retrieval function (FINAL)
# -------------------------
def retrieve_error_solution(query: str, threshold: float = 0.3, gap: float = 0.1):

    # Encode query
    query_embedding = model.encode([query], convert_to_numpy=True)

    # Compute similarity
    scores = cosine_similarity(query_embedding, embeddings)[0]

    # Sort scores (descending)
    top_indices = np.argsort(scores)[::-1]

    best_idx = top_indices[0]
    best_score = float(scores[best_idx])

    # Handle second best score
    second_score = float(scores[top_indices[1]]) if len(top_indices) > 1 else 0.0

    # -------------------------
    # Strong filtering logic
    # -------------------------
    if best_score >= threshold:
    #if best_score >= threshold and (best_score - second_score) > gap:
        result = data[best_idx].copy()

        # ✅ Add confidence score
        result["confidence"] = round(best_score, 2)

        # ✅ Optional: include matched context
        result["context"] = result["text"]

        return result

    return None