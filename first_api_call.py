import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    raise SystemExit('Missing OPENAI_API_KEY in .env')

MODEL = 'gpt-6-luna'
# Assignment price estimates, dated 24 October 2026.
INPUT_PRICE = 0.10
OUTPUT_PRICE = 0.50
client = OpenAI(api_key=api_key)

messages = [
    {'role': 'system', 'content': 'You are an AI teaching assistant. Explain artificial intelligence concepts to first-year university students using simple English and practical examples.'},
    {'role': 'user', 'content': 'Explain the difference between informed and uninformed search in artificial intelligence, with one example of each.'}
]

def run_call(label, prompt_messages):
    response = client.chat.completions.create(model=MODEL, messages=prompt_messages)
    print(f'\n=== {label} ===')
    print(response.choices[0].message.content)
    print(f'Model: {response.model}')
    if response.usage is None:
        print('Token usage unavailable; cost cannot be estimated.')
        return None
    usage = response.usage
    cost = (usage.prompt_tokens * INPUT_PRICE + usage.completion_tokens * OUTPUT_PRICE) / 1_000_000
    print(f'Input tokens: {usage.prompt_tokens}')
    print(f'Output tokens: {usage.completion_tokens}')
    print(f'Total tokens: {usage.total_tokens}')
    print(f'Estimated cost: ${cost:.8f}')
    print(f'Estimated cost per 1,000 calls: ${cost * 1000:.6f}')
    return cost

if __name__ == '__main__':
    first = run_call('Original request', messages)
    # Compare a different output-length instruction (prompt setting).
    short_messages = [dict(message) for message in messages]
    short_messages[0]['content'] += ' Limit your answer to 40 words.'
    second = run_call('Concise response setting', short_messages)
    if first is not None and second is not None:
        print(f'\nCost difference (original minus concise): ${first - second:.8f}')
