import os
from langchain_openai import ChatOpenAI
from typing import Any, Dict, List, Optional, Union
from pydantic import BaseModel

class GitHubModelsChat:
    """
    Enhanced wrapper for GitHub Models API using LangChain's ChatOpenAI interface.
    This uses the inference.ai.azure.com endpoint that works with GitHub tokens.
    
    Features:
    - Standard invoke() method for chat completions
    - with_structured_output() for Pydantic model responses
    - stream() for streaming responses
    - batch() for processing multiple prompts
    - bind() for parameter binding
    - Token counting utilities
    """
    
    def __init__(self, 
                 api_key=None, 
                 model="gpt-4o-mini", 
                 temperature=0.5, 
                 max_tokens=300):
        """
        Initialize the GitHub Models wrapper.
        
        Args:
            api_key: GitHub personal access token (ghp_...)
            model: Model name (gpt-4o, gpt-4, etc.)
            temperature: Sampling temperature (0.0 to 1.0)
            max_tokens: Maximum tokens in response
        """
        self.api_key = api_key or os.getenv("GITHUB_TOKEN")
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        
        if not self.api_key:
            raise ValueError("GitHub token is required. Set GITHUB_TOKEN environment variable or pass api_key parameter.")
        
        # Initialize the ChatOpenAI client with GitHub Models endpoint
        self.client = ChatOpenAI(
            base_url="https://models.inference.ai.azure.com/",
            api_key=self.api_key,
            model=self.model,
            temperature=self.temperature,
            max_tokens=self.max_tokens
        )
    
    def invoke(self, prompt):
        """
        Send a prompt to the GitHub Models API.
        
        Args:
            prompt: The text prompt to send
            
        Returns:
            Response object with .content attribute containing the generated text
        """
        try:
            response = self.client.invoke(prompt)
            return response
        except Exception as e:
            raise Exception(f"Error calling GitHub Models API: {str(e)}")
    
    def with_structured_output(self, schema, **kwargs):
        """
        Create a structured output version of the model.
        
        Args:
            schema: Pydantic model class or dict schema for structured output
            **kwargs: Additional arguments passed to with_structured_output
            
        Returns:
            Structured output model that can be invoked with prompts
        """
        try:
            structured_client = self.client.with_structured_output(schema, **kwargs)
            return structured_client
        except Exception as e:
            raise Exception(f"Error creating structured output model: {str(e)}")
    
    def stream(self, prompt, **kwargs):
        """
        Stream response from the GitHub Models API.
        
        Args:
            prompt: The text prompt to send
            **kwargs: Additional streaming arguments
            
        Returns:
            Generator yielding response chunks
        """
        try:
            return self.client.stream(prompt, **kwargs)
        except Exception as e:
            raise Exception(f"Error streaming from GitHub Models API: {str(e)}")
    
    def batch(self, prompts, **kwargs):
        """
        Process multiple prompts in batch.
        
        Args:
            prompts: List of prompts to process
            **kwargs: Additional batch processing arguments
            
        Returns:
            List of responses
        """
        try:
            return self.client.batch(prompts, **kwargs)
        except Exception as e:
            raise Exception(f"Error processing batch requests: {str(e)}")
    
    def bind(self, **kwargs):
        """
        Bind additional parameters to the model.
        
        Args:
            **kwargs: Parameters to bind
            
        Returns:
            New model instance with bound parameters
        """
        try:
            return self.client.bind(**kwargs)
        except Exception as e:
            raise Exception(f"Error binding parameters: {str(e)}")
    
    def get_token_count(self, text: str) -> int:
        """
        Get approximate token count for text.
        
        Args:
            text: Text to count tokens for
            
        Returns:
            Approximate token count
        """
        try:
            return self.client.get_num_tokens(text)
        except Exception as e:
            # Fallback to simple estimation if not available
            return int(len(text.split()) * 1.3)  # Rough approximation
    
    def set_model(self, model):
        """Change the model and reinitialize the client."""
        self.model = model
        self.client = ChatOpenAI(
            base_url="https://models.inference.ai.azure.com",
            api_key=self.api_key,
            model=self.model,
            temperature=self.temperature,
            max_tokens=self.max_tokens
        )
    
    def set_temperature(self, temperature):
        """Change the temperature and reinitialize the client."""
        self.temperature = temperature
        self.client = ChatOpenAI(
            base_url="https://models.inference.ai.azure.com",
            api_key=self.api_key,
            model=self.model,
            temperature=self.temperature,
            max_tokens=self.max_tokens
        )
    
    def set_max_tokens(self, max_tokens):
        """Change the max_tokens and reinitialize the client."""
        self.max_tokens = max_tokens
        self.client = ChatOpenAI(
            base_url="https://models.inference.ai.azure.com",
            api_key=self.api_key,
            model=self.model,
            temperature=self.temperature,
            max_tokens=self.max_tokens
        )
    
    def available_models(self):
        """List available models on GitHub Models API."""
        return [
            "gpt-4o",
            "gpt-4o-mini",
            "phi-3-mini-4k-instruct",
            "phi-3-medium-4k-instruct"
        ]
    
    def get_model_info(self):
        """Get current model configuration information."""
        return {
            "model": self.model,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
            "endpoint": "https://models.inference.ai.azure.com/",
            "api_key_set": bool(self.api_key and self.api_key.startswith("ghp_"))
        }
    
    def copy(self, **kwargs):
        """Create a copy of the model with optionally updated parameters."""
        new_params = {
            "api_key": self.api_key,
            "model": self.model,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens
        }
        new_params.update(kwargs)
        return GitHubModelsChat(**new_params)
    
    def __str__(self):
        return f"GitHubModelsChat(model={self.model}, temperature={self.temperature}, max_tokens={self.max_tokens})"
    
    def __repr__(self):
        return self.__str__()
