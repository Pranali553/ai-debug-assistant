# from sentence_transformers import SentenceTransformer, util

# # lightweight + fast model
# model = SentenceTransformer("all-MiniLM-L6-v2")

# # -------------------------
# # Known error patterns
# # -------------------------
# ERROR_DB = [
#     {
#         "text": "timeout request took too long api delay slow response",
#         "root_cause": "Timeout in external service or API call",
#         "explanation": "The request exceeded allowed time limit or service is slow.",
#         "fix": "Increase timeout, retry request, or check service health."
#     },
#     {
#         "text": "connection refused database server unreachable network error",
#         "root_cause": "Network or service connection failure",
#         "explanation": "System failed to connect to required service.",
#         "fix": "Check network, firewall, and service status."
#     },
#     {
#         "text": "null pointer undefined reference object not initialized",
#         "root_cause": "Null or undefined reference error",
#         "explanation": "Code is accessing an uninitialized value.",
#         "fix": "Add null checks and initialize variables properly."
#     },
#     {
#         "text": "index out of range list array index error",
#         "root_cause": "Invalid index access",
#         "explanation": "Index is outside valid range.",
#         "fix": "Validate index before accessing list or array."
#     }
# ]

# # Precompute embeddings
# texts = [item["text"] for item in ERROR_DB]
# embeddings = model.encode(texts, convert_to_tensor=True)


# def semantic_fallback(error: str):
#     query_embedding = model.encode(error, convert_to_tensor=True)

#     scores = util.cos_sim(query_embedding, embeddings)[0]
#     best_idx = int(scores.argmax())

#     best = ERROR_DB[best_idx]

#     return {
#         "root_cause": best["root_cause"],
#         "explanation": best["explanation"],
#         "fix": best["fix"],
#         "source": "semantic_fallback"
#     }

from sentence_transformers import SentenceTransformer, util

# -------------------------
# AI model
# -------------------------
model = SentenceTransformer("all-MiniLM-L6-v2")


# -------------------------
# AI ERROR KNOWLEDGE BASE (semantic templates)
# -------------------------
ERROR_TEMPLATES = [
    {
        "text": "timeout api request slow response delay network latency",
        "root_cause": "Timeout in external service or API call",
        "explanation": "The system could not get response in time due to delay or slow service.",
        "fix": "Increase timeout, retry request, or optimize API performance."
    },
    {
        "text": "authentication login jwt token expired invalid unauthorized access",
        "root_cause": "Authentication or authorization failure",
        "explanation": "User authentication failed due to invalid or expired credentials.",
        "fix": "Refresh token or re-authenticate user."
    },
    {
        "text": "connection refused database server unreachable network failure",
        "root_cause": "Network or service connection failure",
        "explanation": "System failed to connect to external service or database.",
        "fix": "Check network, firewall, and service status."
    },
    {
        "text": "null undefined reference object not initialized variable empty",
        "root_cause": "Null or undefined reference error",
        "explanation": "Code is accessing a variable that is not initialized.",
        "fix": "Add null checks and initialize variables properly."
    },
    {
        "text": "index out of range list array index error overflow bounds",
        "root_cause": "Invalid index access",
        "explanation": "Code is trying to access index outside valid range.",
        "fix": "Validate index before accessing list or array."
    },
    {
        "text": "value error invalid type conversion parsing string integer",
        "root_cause": "Invalid value or type conversion error",
        "explanation": "Input value is not compatible with expected type.",
        "fix": "Validate input before conversion."
    },
    {
    "text": "dns failure service unreachable cluster node network routing failure service discovery failed load balancer error",
    "root_cause": "Service discovery or DNS resolution failure",
    "explanation": "The system could not resolve or reach the target service due to DNS or network routing issues.",
    "fix": "Check DNS configuration, cluster networking, and service registry health."
}
]


# -------------------------
# Precompute embeddings
# -------------------------
template_texts = [t["text"] for t in ERROR_TEMPLATES]
template_embeddings = model.encode(template_texts, convert_to_tensor=True)


# -------------------------
# AI semantic fallback
# -------------------------
def semantic_fallback(error: str):
    query_embedding = model.encode(error, convert_to_tensor=True)

    scores = util.cos_sim(query_embedding, template_embeddings)[0]

    best_idx = int(scores.argmax())
    best_score = float(scores[best_idx])

    best = ERROR_TEMPLATES[best_idx]

    # optional safety threshold (AI behavior control)
    if best_score < 0.4:
        return {
            "root_cause": "Unrecognized runtime error",
            "explanation": "The system could not confidently classify this error.",
            "fix": "Check logs and provide more debugging context.",
            "source": "semantic_fallback"
        }

    return {
        "root_cause": best["root_cause"],
        "explanation": best["explanation"],
        "fix": best["fix"],
        "source": "semantic_fallback"
    }