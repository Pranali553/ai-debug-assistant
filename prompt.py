

# # prompt.py


# def build_prompt(error: str, context: str):
#     return f"""
# You are a senior software engineer.

# Your task is to debug errors.

# IMPORTANT RULES:
# - Output ONLY the final answer
# - Do NOT repeat instructions
# - Do NOT include examples
# - Do NOT include the question
# - Each field must be ONE line only

# Examples:

# Error: ZeroDivisionError: division by zero
# Root Cause: Division by zero
# Explanation: A number is divided by zero.
# Fix: Check denominator before division.

# Error: IndexError: list index out of range
# Root Cause: Invalid index access
# Explanation: Index is outside valid range.
# Fix: Validate index before access.

# Now analyze:

# Error: {error}

# Context: {context}

# Respond EXACTLY in this format:

# Root Cause: <text>
# Explanation: <text>
# Fix: <text>
# """


# def build_prompt(error: str, context: str):
#     return f"""
# Analyze the error.

# Example:
# Error: ZeroDivisionError
# Root Cause: Division by zero
# Explanation: A number is divided by zero.
# Fix: Check denominator before division.

# Now analyze:

# Error: {error}

# # Context: {context}

# Answer:

# Root Cause:
# Explanation:
# Fix:
# """


def build_prompt(error: str, context: str):
    return f"""
You are a senior software engineer.

Analyze the error and give:
- Root Cause
- Explanation
- Fix

Error: {error}
Context: {context}

Respond EXACTLY like this:

Root Cause:
Explanation:
Fix:
"""