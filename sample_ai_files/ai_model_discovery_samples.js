// Sample JavaScript files for testing AI Model Discovery scanning
// These files contain various AI SDK usage patterns that our enhanced Semgrep rules should detect

// OpenAI Examples - JavaScript
import OpenAI from 'openai';

const openai = new OpenAI({
  apiKey: process.env.OPENAI_API_KEY
});

// Static model name detection
const response = await openai.chat.completions.create({
  model: "gpt-4",
  messages: [{ role: "user", content: "Hello" }]
});

// Dynamic model name detection
const modelName = "gpt-3.5-turbo";
const dynamicResponse = await openai.chat.completions.create({
  model: modelName,
  messages: [{ role: "user", content: "Hello" }]
});

// Anthropic Examples - JavaScript
import Anthropic from '@anthropic-ai/sdk';

const anthropic = new Anthropic({
  apiKey: process.env.ANTHROPIC_API_KEY
});

const message = await anthropic.messages.create({
  model: "claude-3-sonnet-20240229",
  max_tokens: 1000,
  messages: [{ role: "user", content: "Hello" }]
});

// Google Generative AI Examples - JavaScript
import { GoogleGenerativeAI } from '@google/generative-ai';

const genAI = new GoogleGenerativeAI(process.env.GOOGLE_API_KEY);
const model = genAI.getGenerativeModel({ model: "gemini-pro" });
const result = await model.generateContent("Hello");

// Cohere Examples - JavaScript
import { CohereClient } from 'cohere-ai';

const cohere = new CohereClient({
  token: process.env.COHERE_API_KEY
});

const response = await cohere.chat({
  model: "command",
  message: "Hello world"
});

// Together AI Examples - JavaScript
import Together from 'together-ai';

const together = new Together({
  apiKey: process.env.TOGETHER_API_KEY
});

const togetherResponse = await together.chat.completions.create({
  model: "meta-llama/Llama-2-70b-chat-hf",
  messages: [{ role: "user", content: "Hello" }]
});

// Replicate Examples - JavaScript
import Replicate from 'replicate';

const replicate = new Replicate({
  auth: process.env.REPLICATE_API_TOKEN
});

const output = await replicate.run(
  "meta/meta-llama-3-70b-instruct",
  { input: { prompt: "Hello" } }
);

// Perplexity AI Examples - JavaScript
const perplexityResponse = await fetch('https://api.perplexity.ai/chat/completions', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${process.env.PERPLEXITY_API_KEY}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    model: 'llama-3-sonar-small-32k-online',
    messages: [{ role: 'user', content: 'Hello' }]
  })
});

// AWS Bedrock Examples - JavaScript
import { BedrockRuntimeClient, InvokeModelCommand } from '@aws-sdk/client-bedrock-runtime';

const client = new BedrockRuntimeClient({ region: 'us-east-1' });
const command = new InvokeModelCommand({
  modelId: 'anthropic.claude-3-sonnet-20240229-v1:0',
  body: JSON.stringify({ prompt: 'Hello', max_tokens: 1000 })
});

const bedrockResponse = await client.send(command);

// Hugging Face Examples - JavaScript
import { HfInference } from '@huggingface/inference';

const hf = new HfInference(process.env.HUGGINGFACE_API_KEY);
const hfResponse = await hf.textGeneration({
  model: 'meta-llama/Llama-2-7b-chat-hf',
  inputs: 'Hello'
});

// LangChain Examples - JavaScript
import { ChatOpenAI } from 'langchain/chat_models/openai';
import { ChatAnthropic } from 'langchain/chat_models/anthropic';

const openaiChat = new ChatOpenAI({
  modelName: 'gpt-3.5-turbo',
  openAIApiKey: process.env.OPENAI_API_KEY
});

const anthropicChat = new ChatAnthropic({
  modelName: 'claude-3-sonnet-20240229',
  anthropicApiKey: process.env.ANTHROPIC_API_KEY
});

// Mistral AI Examples - JavaScript
import MistralClient from '@mistralai/mistralai';

const mistral = new MistralClient(process.env.MISTRAL_API_KEY);
const mistralResponse = await mistral.chat({
  model: 'mistral-large-latest',
  messages: [{ role: 'user', content: 'Hello' }]
});
