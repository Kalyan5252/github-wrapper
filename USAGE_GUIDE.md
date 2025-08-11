# GitHub Models Wrapper Usage Guide

This comprehensive guide explains how to use the enhanced GitHub Models wrapper for LangChain applications. The wrapper provides seamless integration with GitHub's Models API, including structured output functionality.

## 🚀 What is GitHub Models API?

GitHub Models API is a service that provides access to AI models through GitHub's infrastructure. It uses the endpoint `https://models.inference.ai.azure.com/` and requires a GitHub personal access token for authentication.

## ✨ New Features

- **Structured Output**: Use Pydantic models for structured responses
- **Streaming Support**: Real-time response streaming
- **Batch Processing**: Handle multiple prompts efficiently
- **Parameter Binding**: Bind additional parameters to models
- **Token Counting**: Estimate token usage
- **Model Management**: Easy model switching and configuration

## 📋 Prerequisites

1. **GitHub Personal Access Token**: You need a GitHub token with appropriate permissions
2. **Python Environment**: Python 3.8+ with required dependencies
3. **Internet Connection**: For API calls to GitHub's servers

## ⚡ Quick Start

```python
from github_models_wrapper import GitHubModelsChat

# Initialize the wrapper
model = GitHubModelsChat(
    api_key="your_github_token_here",
    model="gpt-4o",
    temperature=0.5,
    max_tokens=300
)

# Use it
response = model.invoke("Hello, world!")
print(response.content)
```

## 🔐 Using with Environment Variables (Recommended)

### Step 1: Create .env file
Create a `.env` file in your project root:
```
GITHUB_TOKEN=ghp_your_actual_token_here
```

### Step 2: Use in your code
```python
from github_models_wrapper import GitHubModelsChat
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize with environment variable
model = GitHubModelsChat(
    api_key=os.getenv("GITHUB_TOKEN"),
    model="gpt-4o",
    temperature=0.7,
    max_tokens=500
)

# Test the connection
try:
    response = model.invoke("Hello! Test message.")
    print(f"✅ Success: {response.content}")
except Exception as e:
    print(f"❌ Error: {e}")
```

### Why Use Environment Variables?
- **Security**: Keeps your API key out of source code
- **Flexibility**: Easy to change tokens without code changes
- **Production Ready**: Standard practice for deployment

## 🔗 Using with LangGraph (Detailed Example)

The wrapper is designed to work seamlessly with LangGraph workflows. Here's a complete example:

```python
from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from github_models_wrapper import GitHubModelsChat
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize model
model = GitHubModelsChat(
    api_key=os.getenv("GITHUB_TOKEN"),
    model="gpt-4o",
    temperature=0.7
)

# Define state structure
class ConversationState(TypedDict):
    user_input: str
    ai_response: str
    processed_output: str

# Define workflow functions
def generate_response(state: ConversationState) -> ConversationState:
    """Generate AI response based on user input"""
    prompt = f"User asked: {state['user_input']}\nProvide a helpful response:"
    
    try:
        response = model.invoke(prompt)
        state['ai_response'] = response.content
        return state
    except Exception as e:
        state['ai_response'] = f"Error: {e}"
        return state

def process_output(state: ConversationState) -> ConversationState:
    """Process the AI response for final output"""
    processed = f"AI Response: {state['ai_response']}\n\nProcessed at: {state['user_input']}"
    state['processed_output'] = processed
    return state

# Create workflow graph
graph = StateGraph(ConversationState)
graph.add_node('generate', generate_response)
graph.add_node('process', process_output)

# Define the flow
graph.add_edge(START, 'generate')
graph.add_edge('generate', 'process')
graph.add_edge('process', END)

# Compile the workflow
workflow = graph.compile()

# Use the workflow
initial_state = {
    'user_input': 'What is machine learning?',
    'ai_response': '',
    'processed_output': ''
}

try:
    result = workflow.invoke(initial_state)
    print("Final Result:")
    print(result['processed_output'])
except Exception as e:
    print(f"Workflow error: {e}")
```

## 🤖 Available Models (Tested & Verified)

Based on comprehensive testing, these are the **only models currently available** in GitHub Models API:

### ✅ Working Models:
1. **`gpt-4o`** - OpenAI's latest and most capable model
   - Best for: Complex reasoning, analysis, creative tasks
   - Performance: Highest quality responses
   - Speed: Moderate (high quality takes time)

2. **`gpt-4o-mini`** - Smaller, faster version of GPT-4o
   - Best for: Quick responses, simple tasks, cost-effective usage
   - Performance: Good quality, faster than gpt-4o
   - Speed: Fast

3. **`phi-3-mini-4k-instruct`** - Microsoft's Phi-3 mini model
   - Best for: Specialized tasks, efficient processing
   - Performance: Good for specific use cases
   - Speed: Fast

4. **`phi-3-medium-4k-instruct`** - Microsoft's Phi-3 medium model
   - Best for: Balanced performance and capabilities
   - Performance: Better than mini, good balance
   - Speed: Moderate

### ❌ Models NOT Available:
- `gpt-4` (previous generation)
- `gpt-3.5-turbo` (not supported by GitHub Models)
- `claude-3-opus`, `claude-3-sonnet`, `claude-3-haiku` (Claude models not available)
- `claude-4`, `claude-3.5`, `claude-3.7` (Claude models not available)
- `gemini-pro`, `llama-2-70b`, `mistral-large` (Third-party models not available)

### 🎯 Model Selection Guide:
```python
# For best quality (recommended for most use cases)
model = GitHubModelsChat(model="gpt-4o")

# For faster responses and cost-effectiveness
model = GitHubModelsChat(model="gpt-4o-mini")

# For specialized Microsoft model usage
model = GitHubModelsChat(model="phi-3-medium-4k-instruct")
```

## 🛠️ Methods & Configuration

### Core Methods:
```python
# Initialize the wrapper
model = GitHubModelsChat(
    api_key="your_github_token",
    model="gpt-4o",
    temperature=0.7,
    max_tokens=500
)

# Send prompt and get response
response = model.invoke("Your prompt here")
print(response.content)

# Change model dynamically
model.set_model("gpt-4o-mini")

# Adjust temperature (0.0 = deterministic, 1.0 = creative)
model.set_temperature(0.3)

# Change max tokens
model.set_max_tokens(1000)

# Get list of available models
available = model.available_models()
print(available)  # ['gpt-4o', 'gpt-4o-mini', 'phi-3-mini-4k-instruct', 'phi-3-medium-4k-instruct']

# Get current model info
print(f"Current model: {model.model}")
print(f"Temperature: {model.temperature}")
print(f"Max tokens: {model.max_tokens}")
```

### Parameter Explanations:

**Temperature**: Controls randomness in responses
- `0.0`: Deterministic, consistent responses
- `0.3-0.7`: Balanced creativity and consistency (recommended)
- `1.0`: Maximum creativity, more random responses

**Max Tokens**: Controls response length
- `100-300`: Short responses
- `500-1000`: Medium responses (recommended)
- `1500+`: Long responses

**Model Selection**:
- Use `gpt-4o` for best quality
- Use `gpt-4o-mini` for speed and efficiency
- Use `phi-3-medium-4k-instruct` for specialized tasks

## 🚨 Error Handling & Troubleshooting

### Comprehensive Error Handling:
```python
from github_models_wrapper import GitHubModelsChat
import os
from dotenv import load_dotenv

load_dotenv()

try:
    # Initialize the wrapper
    model = GitHubModelsChat(
        api_key=os.getenv("GITHUB_TOKEN"),
        model="gpt-4o",
        temperature=0.7,
        max_tokens=500
    )
    
    # Test connection
    response = model.invoke("Hello, are you working?")
    print(f"✅ Success: {response.content}")
    
except ValueError as e:
    print(f"❌ Configuration Error: {e}")
    print("💡 Check your GitHub token and model name")
    
except Exception as e:
    error_msg = str(e)
    if "unknown_model" in error_msg:
        print(f"❌ Model Error: The model is not available")
        print(f"💡 Available models: {model.available_models()}")
    elif "401" in error_msg:
        print(f"❌ Authentication Error: Invalid GitHub token")
        print("💡 Check your GITHUB_TOKEN environment variable")
    elif "400" in error_msg:
        print(f"❌ Request Error: {error_msg}")
        print("💡 Check your request parameters")
    else:
        print(f"❌ Unexpected Error: {e}")
```

### Common Issues & Solutions:

1. **Invalid Token Error**:
   ```
   Error: Authentication failed
   Solution: Check your GitHub token permissions and validity
   ```

2. **Unknown Model Error**:
   ```
   Error: unknown_model
   Solution: Use only available models: gpt-4o, gpt-4o-mini, phi-3-mini-4k-instruct, phi-3-medium-4k-instruct
   ```

3. **Connection Timeout**:
   ```
   Error: Connection timeout
   Solution: Check internet connection, try again
   ```

4. **Rate Limiting**:
   ```
   Error: Rate limit exceeded
   Solution: Wait a moment and try again, or reduce request frequency
   ```

## 🎯 Model Recommendations & Use Cases

### Production Recommendations:

**For Most Applications:**
```python
model = GitHubModelsChat(
    api_key=os.getenv("GITHUB_TOKEN"),
    model="gpt-4o",
    temperature=0.7,
    max_tokens=500
)
```

**For High-Volume/Cost-Sensitive Applications:**
```python
model = GitHubModelsChat(
    api_key=os.getenv("GITHUB_TOKEN"),
    model="gpt-4o-mini",
    temperature=0.5,
    max_tokens=300
)
```

### Use Case Examples:

#### 1. Content Generation:
```python
content_model = GitHubModelsChat(model="gpt-4o", temperature=0.8)
response = content_model.invoke("Write a blog post about AI in healthcare")
```

#### 2. Code Analysis:
```python
code_model = GitHubModelsChat(model="gpt-4o", temperature=0.3)
response = code_model.invoke("Review this Python code for bugs: [your code]")
```

#### 3. Quick Q&A:
```python
qa_model = GitHubModelsChat(model="gpt-4o-mini", temperature=0.5)
response = qa_model.invoke("What is machine learning?")
```

#### 4. Data Analysis:
```python
analysis_model = GitHubModelsChat(model="gpt-4o", temperature=0.4)
response = analysis_model.invoke("Analyze this dataset: [your data]")
```

### Model Comparison:
| Model | Best For | Speed | Quality | Cost |
|-------|----------|-------|---------|------|
| gpt-4o | Complex tasks, analysis | Moderate | Highest | Higher |
| gpt-4o-mini | Quick responses, simple tasks | Fast | Good | Lower |
| phi-3-medium-4k-instruct | Specialized tasks | Moderate | Good | Moderate |
| phi-3-mini-4k-instruct | Efficient processing | Fast | Moderate | Lower |

## 💡 Best Practices & Tips

### 1. Security Best Practices:
```python
# ✅ DO: Use environment variables
from dotenv import load_dotenv
import os
load_dotenv()
model = GitHubModelsChat(api_key=os.getenv("GITHUB_TOKEN"))

# ❌ DON'T: Hardcode tokens in source code
model = GitHubModelsChat(api_key="ghp_hardcoded_token")
```

### 2. Production Deployment:
```python
# ✅ DO: Handle errors gracefully
try:
    response = model.invoke(prompt)
    return response.content
except Exception as e:
    logger.error(f"AI request failed: {e}")
    return "Sorry, I couldn't process your request."

# ✅ DO: Use appropriate timeout and retry logic
import time
def invoke_with_retry(model, prompt, max_retries=3):
    for attempt in range(max_retries):
        try:
            return model.invoke(prompt)
        except Exception as e:
            if attempt == max_retries - 1:
                raise e
            time.sleep(2 ** attempt)  # Exponential backoff
```

### 3. Performance Optimization:
```python
# ✅ DO: Choose appropriate model for task
quick_model = GitHubModelsChat(model="gpt-4o-mini")  # For simple tasks
quality_model = GitHubModelsChat(model="gpt-4o")     # For complex tasks

# ✅ DO: Set appropriate parameters
model.set_temperature(0.3)    # For consistent results
model.set_max_tokens(300)     # For controlled response length
```

### 4. Cost Management:
- Use `gpt-4o-mini` for high-volume applications
- Set reasonable `max_tokens` limits
- Use appropriate temperature settings
- Cache responses when possible

### 5. Development Tips:
- Test with different models to find the best fit
- Monitor API response times and errors
- Keep your GitHub token secure and rotate regularly
- Use logging to track usage and performance

## 🔄 Integration with Your Existing Projects

### Seamless Replacement for ChatOpenAI:
The wrapper is designed to be a drop-in replacement for `ChatOpenAI`:

**Before (using OpenAI):**
```python
from langchain_openai import ChatOpenAI

model = ChatOpenAI(
    api_key="sk-your-openai-key",
    model="gpt-3.5-turbo",
    temperature=0.7
)
```

**After (using GitHub Models):**
```python
from github_models_wrapper import GitHubModelsChat

model = GitHubModelsChat(
    api_key="ghp_your-github-token",
    model="gpt-4o-mini",  # Better alternative to gpt-3.5-turbo
    temperature=0.7
)
```

### Integration Examples:

#### 1. Replace in LangChain Chains:
```python
# Old code with OpenAI
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

# New code with GitHub Models
from github_models_wrapper import GitHubModelsChat
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

# Just change the model initialization
model = GitHubModelsChat(api_key=os.getenv("GITHUB_TOKEN"), model="gpt-4o")
prompt = PromptTemplate.from_template("Answer this question: {question}")
chain = LLMChain(llm=model, prompt=prompt)
```

#### 2. Integration with Existing LangGraph Workflows:
```python
# Your existing workflow works unchanged
from langgraph.graph import StateGraph, START, END
from github_models_wrapper import GitHubModelsChat

# Replace ChatOpenAI with GitHubModelsChat
model = GitHubModelsChat(api_key=os.getenv("GITHUB_TOKEN"))

# Rest of your workflow remains the same
def process_node(state):
    response = model.invoke(state['input'])
    state['output'] = response.content
    return state

graph = StateGraph(YourState)
graph.add_node('process', process_node)
# ... rest of your workflow
```

### Migration Checklist:
- [ ] Replace `ChatOpenAI` imports with `GitHubModelsChat`
- [ ] Update model names to available GitHub Models
- [ ] Change API key from OpenAI to GitHub token
- [ ] Update environment variables
- [ ] Test with your existing workflows
- [ ] Update error handling if needed

### API Compatibility:
The wrapper maintains full compatibility with:
- ✅ `invoke()` method
- ✅ `with_structured_output()` method *(NEW)*
- ✅ `stream()` method *(NEW)*
- ✅ `batch()` method *(NEW)*
- ✅ `bind()` method *(NEW)*
- ✅ `temperature` parameter
- ✅ `max_tokens` parameter
- ✅ Response format (`.content` attribute)
- ✅ Error handling patterns
- ✅ LangChain integration
- ✅ LangGraph workflows

## 🎯 Structured Output (NEW FEATURE)

The enhanced wrapper now supports structured output using Pydantic models, just like the original ChatOpenAI:

### Basic Example:
```python
from pydantic import BaseModel, Field
from github_models_wrapper import GitHubModelsChat
import os

class PersonInfo(BaseModel):
    name: str = Field(description="Person's full name")
    age: int = Field(description="Age in years", ge=0, le=150)
    occupation: str = Field(description="Job or profession")
    skills: list[str] = Field(description="List of skills")

# Initialize model
model = GitHubModelsChat(
    api_key=os.getenv("GITHUB_TOKEN"),
    model="gpt-4o"
)

# Create structured output model
structured_model = model.with_structured_output(PersonInfo)

# Use it
result = structured_model.invoke("Generate info about a software engineer named Sarah")
print(f"Name: {result.name}")
print(f"Age: {result.age}")
print(f"Occupation: {result.occupation}")
print(f"Skills: {', '.join(result.skills)}")
```

### UPSC Essay Evaluation Example:
```python
from pydantic import BaseModel, Field

class EssayEvaluation(BaseModel):
    feedback: str = Field(description="Detailed feedback")
    score: int = Field(description="Score out of 10", ge=0, le=10)
    strengths: list[str] = Field(description="Essay strengths")
    improvements: list[str] = Field(description="Areas for improvement")

# Your existing code works without changes!
structured_model = model.with_structured_output(EssayEvaluation)
evaluation = structured_model.invoke(f"Evaluate this essay: {essay}")

print(f"Score: {evaluation.score}/10")
print(f"Feedback: {evaluation.feedback}")
```

### Advanced Usage:
```python
# Streaming responses
for chunk in model.stream("Tell me a story"):
    print(chunk.content, end="")

# Batch processing
prompts = ["What is AI?", "Explain ML", "Define NLP"]
responses = model.batch(prompts)

# Parameter binding
bound_model = model.bind(temperature=0.8)
response = bound_model.invoke("Creative writing prompt")

# Token counting
token_count = model.get_token_count("This is a test message")
print(f"Estimated tokens: {token_count}")

# Model info
print(model.get_model_info())
```

## 🚀 Ready to Use!

Your enhanced GitHub Models wrapper is now production-ready with:
- ✅ Correct endpoint: `https://models.inference.ai.azure.com/`
- ✅ Working models: `gpt-4o`, `gpt-4o-mini`, `phi-3-mini-4k-instruct`, `phi-3-medium-4k-instruct`
- ✅ Environment variable support
- ✅ Full LangChain/LangGraph compatibility
- ✅ **Structured output support** *(NEW)*
- ✅ **Streaming capabilities** *(NEW)*
- ✅ **Batch processing** *(NEW)*
- ✅ **Parameter binding** *(NEW)*
- ✅ **Token counting utilities** *(NEW)*
- ✅ Comprehensive error handling
- ✅ Production-ready configuration

**Start using it in your projects today with all ChatOpenAI features!**
