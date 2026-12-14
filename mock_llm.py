
import re
import random

class MockLLM:

    def __init__(self):
        self.model_name = "Mock-LLM"
        self.responses = {
            "billing": "Please check your billing statement and payment history.",
            "refund": "Your refund request can be reviewed by our support team.",
            "subscription": "You can manage your subscription from your account settings.",
            "technical": "Please restart your application and try again.",
            "support": "Our customer support team is available to assist you."
        }

    def generate(self, prompt):

        prompt = str(prompt).lower()

        for keyword, response in self.responses.items():
            if keyword in prompt:
                return response

        return (
            "Thank you for contacting customer support. "
            "Your request has been received and will be reviewed."
        )

    def __call__(self, prompt):
        return self.generate(prompt)


def generate_response(prompt):
    llm = MockLLM()
    return llm.generate(prompt)


if __name__ == "__main__":

    llm = MockLLM()

    test_prompts = [
        "I have a billing problem",
        "I want a refund",
        "How can I manage my subscription?",
        "My application has a technical problem",
        "I need customer support"
    ]

    for prompt in test_prompts:
        print("\nPrompt:", prompt)
        print("Response:", llm.generate(prompt))
