from rag_app.generation.llm_client import ask_claude
from rag_app.generation.prompts import RETURN_RULE_PROMPT
from rag_app.retrieval.retriever import get_return_policy
from rag_app.schemas.return_rule import ReturnRule


def extract_rule(product_id: str) -> ReturnRule | None:
    policy = get_return_policy(product_id)
    if policy is None:
        return None
    answer = ask_claude(RETURN_RULE_PROMPT, policy)
    start, end = answer.find("{"), answer.rfind("}") + 1
    return ReturnRule.model_validate_json(answer[start:end])


if __name__ == "__main__":
    for product_id in ["P101", "P301", "P999"]:
        print(product_id, extract_rule(product_id))