# # from rag_store import retrieve_error_solution
# # from prompt import build_prompt
# # from semantic_fallback import semantic_fallback
# # import re


# # # -------------------------
# # # Extract structured output safely
# # # -------------------------
# # def extract_sections(text):
# #     text = text.replace("\n", " ")  # normalize to single line

# #     root = re.search(r"Root Cause:\s*(.*?)\s*(Explanation:|Fix:|$)", text, re.IGNORECASE)
# #     exp = re.search(r"Explanation:\s*(.*?)\s*(Fix:|$)", text, re.IGNORECASE)
# #     fix = re.search(r"Fix:\s*(.*)", text, re.IGNORECASE)

# #     return {
# #         "root_cause": root.group(1).strip() if root else "",
# #         "explanation": exp.group(1).strip() if exp else "",
# #         "fix": fix.group(1).strip() if fix else ""
# #     }


# # # -------------------------
# # # Detect bad LLM output
# # # -------------------------
# # def is_invalid(text: str):
# #     if not text:
# #         return True

# #     bad_patterns = [
# #         "<text>", "<root>", "<fix>",
# #         "Root Cause: <",
# #         "Explanation: <",
# #         "Fix: <",
# #         "Root Cause: Root Cause",
# #         "Explanation: Explanation",
# #         "Fix: Fix"
# #     ]

# #     return any(p.lower() in text.lower() for p in bad_patterns)


# # # -------------------------
# # # SMART FALLBACK (NEW)
# # # -------------------------
# # def smart_fallback(error: str):
# #     e = error.lower()

# #     if "timeout" in e:
# #         return {
# #             "root_cause": "Timeout in external service or API call",
# #             "explanation": "The request exceeded allowed time limit or external service is slow.",
# #             "fix": "Increase timeout, retry request, or check service health.",
# #             "source": "smart_fallback"
# #         }

# #     if "connection" in e or "refused" in e:
# #         return {
# #             "root_cause": "Network or service connection failure",
# #             "explanation": "Application failed to connect to a required service or database.",
# #             "fix": "Check network, service status, and firewall rules.",
# #             "source": "smart_fallback"
# #         }

# #     if "index" in e:
# #         return {
# #             "root_cause": "Invalid index access",
# #             "explanation": "Code is trying to access an index outside valid range.",
# #             "fix": "Validate index before accessing arrays or lists.",
# #             "source": "smart_fallback"
# #         }

# #     if "null" in e or "undefined" in e:
# #         return {
# #             "root_cause": "Null or undefined reference",
# #             "explanation": "A variable is not initialized before usage.",
# #             "fix": "Add null checks and proper initialization.",
# #             "source": "smart_fallback"
# #         }

# #     return {
# #         "root_cause": "Unrecognized runtime error",
# #         "explanation": "The system could not confidently classify this error.",
# #         "fix": "Check logs, stack trace, and add debugging context.",
# #         "source": "smart_fallback"
# #     }


# # class DebugService:

# #     def __init__(self, generator):
# #         self.generator = generator

# #     def analyze(self, error: str):

# #         # -------------------------
# #         # 1. RAG Layer
# #         # -------------------------
# #         result = retrieve_error_solution(error)

# #         if result:
# #             return {
# #                 "root_cause": result["root_cause"],
# #                 "explanation": result["explanation"],
# #                 "fix": result["fix"],
# #                 "source": "knowledge_base"
# #             }

# #         # -------------------------
# #         # 2. LLM fallback
# #         # -------------------------
# #         prompt = build_prompt(error, "No relevant context found")

# #         response = self.generator(
# #             prompt,
# #             max_new_tokens=150,
# #             do_sample=False
# #         )

# #         output = response[0]["generated_text"].strip()

# #         # -------------------------
# #         # 3. Remove prompt leakage
# #         # -------------------------
# #         if "Root Cause:" in output:
# #             output = output.split("Root Cause:")[-1]
# #             output = "Root Cause:" + output

# #         # -------------------------
# #         # 4. Parse output
# #         # -------------------------
# #         parsed = extract_sections(output)

# #         # -------------------------
# #         # 5. STRICT VALIDATION
# #         # -------------------------
# #         if (
# #             not parsed["root_cause"]
# #             or not parsed["explanation"]
# #             or not parsed["fix"]
# #             or is_invalid(parsed["explanation"])
# #         ):
# #             return semantic_fallback(error)
         
            
        
# #         # -------------------------
# #         # 6. Clean success response
# #         # -------------------------
# #         return {
# #             "root_cause": parsed["root_cause"],
# #             "explanation": parsed["explanation"],
# #             "fix": parsed["fix"],
# #             "source": "llm"
# #         }

# from rag_store import retrieve_error_solution
# from prompt import build_prompt
# from semantic_fallback import semantic_fallback
# import re


# # -------------------------
# # Extract structured output safely
# # -------------------------
# def extract_sections(text):
#     text = text.replace("\n", " ")  # normalize to single line

#     root = re.search(r"Root Cause:\s*(.*?)\s*(Explanation:|Fix:|$)", text, re.IGNORECASE)
#     exp = re.search(r"Explanation:\s*(.*?)\s*(Fix:|$)", text, re.IGNORECASE)
#     fix = re.search(r"Fix:\s*(.*)", text, re.IGNORECASE)

#     return {
#         "root_cause": root.group(1).strip() if root else "",
#         "explanation": exp.group(1).strip() if exp else "",
#         "fix": fix.group(1).strip() if fix else ""
#     }


# class DebugService:

#     def __init__(self, generator):
#         self.generator = generator

#     def analyze(self, error: str):

#         # -------------------------
#         # 1. RAG Layer
#         # -------------------------
#         result = retrieve_error_solution(error)

#         if result:
#             return {
#                 "root_cause": result["root_cause"],
#                 "explanation": result["explanation"],
#                 "fix": result["fix"],
#                 "source": "knowledge_base"
#             }

#         # -------------------------
#         # 2. LLM fallback
#         # -------------------------
#         prompt = build_prompt(error, "No relevant context found")

#         response = self.generator(
#             prompt,
#             max_new_tokens=150,
#             do_sample=False
#         )

#         output = response[0]["generated_text"].strip()

#         # -------------------------
#         # 3. Remove prompt leakage
#         # -------------------------
#         if "Root Cause:" in output:
#             output = output.split("Root Cause:")[-1]
#             output = "Root Cause:" + output

#         # -------------------------
#         # 4. Parse output
#         # -------------------------
#         parsed = extract_sections(output)

#         # -------------------------
#         # 5. RELAXED VALIDATION (FIXED)
#         # -------------------------
#         # Only fallback if BOTH root and explanation are missing
#         if not parsed["root_cause"] and not parsed["explanation"]:
#             return semantic_fallback(error)

#         # Fill missing fields instead of rejecting
#         if not parsed["root_cause"]:
#             parsed["root_cause"] = "Unknown issue"

#         if not parsed["explanation"]:
#             parsed["explanation"] = "Generated by AI based on error pattern"

#         if not parsed["fix"]:
#             parsed["fix"] = "Review code and validate inputs"

#         # -------------------------
#         # 6. Final response
#         # -------------------------
#         return {
#             "root_cause": parsed["root_cause"],
#             "explanation": parsed["explanation"],
#             "fix": parsed["fix"],
#             "source": "llm"
#         }


from rag_store import retrieve_error_solution
from prompt import build_prompt
from semantic_fallback import semantic_fallback
from history_store import add_history
import re


# -------------------------
# Extract structured output
# -------------------------
def extract_sections(text):
    text = text.replace("\n", " ")

    root = re.search(r"Root Cause:\s*(.*?)\s*(Explanation:|Fix:|$)", text, re.IGNORECASE)
    exp = re.search(r"Explanation:\s*(.*?)\s*(Fix:|$)", text, re.IGNORECASE)
    fix = re.search(r"Fix:\s*(.*)", text, re.IGNORECASE)

    return {
        "root_cause": root.group(1).strip() if root else "",
        "explanation": exp.group(1).strip() if exp else "",
        "fix": fix.group(1).strip() if fix else ""
    }


class DebugService:

    def __init__(self, generator):
        self.generator = generator

    def analyze(self, error: str):

        # -------------------------
        # 1. RAG (Knowledge Base)
        # -------------------------
        result = retrieve_error_solution(error)

        if result:
            result_data = {
                "root_cause": result["root_cause"],
                "explanation": result["explanation"],
                "fix": result["fix"],
                "source": "knowledge_base",
                "confidence": result.get("confidence", 1.0),
                "context": result.get("context", "")
            }

            add_history({"error": error, "result": result_data})
            return result_data


        # -------------------------
        # 2. LLM (validated)
        # -------------------------
        prompt = build_prompt(error, "No relevant context found")

        response = self.generator(
            prompt,
            max_new_tokens=100,
            do_sample=False
        )

        output = response[0]["generated_text"].strip()

        # Try parsing
        if "Root Cause:" in output and "Explanation:" in output:
            parsed = extract_sections(output)

            # Clean garbage
            parsed["root_cause"] = parsed["root_cause"].split("Now analyze")[0].strip()
            parsed["explanation"] = parsed["explanation"].split("Now analyze")[0].strip()
            parsed["fix"] = parsed["fix"].split("Now analyze")[0].strip()

            # ❌ Reject weak LLM output
            if (
                not parsed["root_cause"]
                or parsed["root_cause"].lower() in ["unknown", "unknown issue"]
            ):
                result_data = semantic_fallback(error)
                result_data["confidence"] = 0.6

                add_history({"error": error, "result": result_data})
                return result_data

            # ✅ Accept LLM output
            result_data = {
                "root_cause": parsed["root_cause"],
                "explanation": parsed["explanation"] or "Generated by AI",
                "fix": parsed["fix"] or "Review code and validate inputs",
                "source": "llm",
                "confidence": 0.7
            }

            add_history({"error": error, "result": result_data})
            return result_data


        # -------------------------
        # 3. FINAL fallback
        # -------------------------
        result_data = semantic_fallback(error)
        result_data["confidence"] = 0.6

        add_history({"error": error, "result": result_data})
        return result_data