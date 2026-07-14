"""
Sample Python files for testing AI Model Discovery scanning
These files contain various AI SDK usage patterns that our enhanced Semgrep rules should detect
"""

# OpenAI Examples - Python
import openai

# Static model name detection
client = openai.OpenAI(api_key="sk-...")
response = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "Hello"}]
)

# Dynamic model name detection
model_name = "gpt-3.5-turbo"
response = client.chat.completions.create(
    model=model_name,
    messages=[{"role": "user", "content": "Hello"}]
)

# Anthropic Examples - Python
import anthropic

client = anthropic.Anthropic(api_key="sk-ant-...")
message = client.messages.create(
    model="claude-3-sonnet-20240229",
    max_tokens=1000,
    messages=[{"role": "user", "content": "Hello"}]
)

# Google Generative AI Examples - Python
import google.generativeai as genai

genai.configure(api_key="...")
model = genai.GenerativeModel('gemini-pro')
response = model.generate_content("Hello")

# Cohere Examples - Python
import cohere

co = cohere.Client(api_key="...")
response = co.chat(
    model="command",
    message="Hello world"
)

# Together AI Examples - Python
import together

client = together.Together(api_key="...")
response = client.chat.completions.create(
    model="meta-llama/Llama-2-70b-chat-hf",
    messages=[{"role": "user", "content": "Hello"}]
)

# Replicate Examples - Python
import replicate

client = replicate.Client(api_token="...")
output = client.run(
    "meta/meta-llama-3-70b-instruct",
    input={"prompt": "Hello"}
)

# Perplexity AI Examples - Python
import requests

headers = {
    "Authorization": "Bearer pplx-...",
    "Content-Type": "application/json"
}
response = requests.post(
    "https://api.perplexity.ai/chat/completions",
    json={
        "model": "llama-3-sonar-small-32k-online",
        "messages": [{"role": "user", "content": "Hello"}]
    },
    headers=headers
)

# AWS Bedrock Examples - Python
import boto3

client = boto3.client('bedrock-runtime')
response = client.invoke_model(
    modelId='anthropic.claude-3-sonnet-20240229-v1:0',
    body='{"prompt": "Hello", "max_tokens": 1000}'
)

# Hugging Face Examples - Python
from transformers import AutoTokenizer, AutoModelForCausalLM

tokenizer = AutoTokenizer.from_pretrained("meta-llama/Llama-2-7b-chat-hf")
model = AutoModelForCausalLM.from_pretrained("meta-llama/Llama-2-7b-chat-hf")

# LangChain Examples - Python
from langchain.llms import OpenAI
from langchain.chat_models import ChatAnthropic

llm = OpenAI(model_name="gpt-3.5-turbo")
chat = ChatAnthropic(model="claude-3-sonnet-20240229")
