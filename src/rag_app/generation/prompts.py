RETURN_RULE_PROMPT = """Read the return policy given as input.
Reply with only a JSON object, no other text, with these keys:
"returnable" (true or false),
"window_days" (number, or null if not applicable),
"conditions" (list of strings, requirements the item must meet),
"exceptions" (list of strings).
Use only what the policy says."""