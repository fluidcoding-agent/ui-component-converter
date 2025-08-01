import asyncio
import json
import aiohttp
from typing import Dict, List, Optional, AsyncGenerator, Any
from dataclasses import dataclass
from prompt.planning_prompt import PLANNING_PROMPTS


@dataclass
class ModelInfo:
    max_tokens: int = 8192
    context_window: int = 200_000
    supports_images: bool = True
    input_price: float = 3.0
    output_price: float = 15.0


@dataclass
class Message:
    role: str
    content: str


class OpenRouterClient:
    def __init__(self, api_key: str, base_url: str = "https://openrouter.ai/api/v1"):
        self.api_key = api_key
        self.base_url = base_url
        self.session: Optional[aiohttp.ClientSession] = None
        
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    def get_headers(self) -> Dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/cline/cline",
            "X-Title": "Cline"
        }
    
    async def create_message_stream(
        self, 
        model: str = "anthropic/claude-sonnet-4",
        system_prompt: str = "",
        messages: List[Message] = None,
        max_tokens: int = 16_382,
        temperature: float = 0.0
    ) -> AsyncGenerator[Dict[str, Any], None]:
        """
        OpenRouter API를 사용하여 스트리밍 응답을 생성합니다.
        """
        if messages is None:
            messages = []
            
        if not self.session:
            raise RuntimeError("Client session not initialized. Use 'async with' context manager.")
        
        # 메시지 포맷 준비
        formatted_messages = []
        if system_prompt:
            formatted_messages.append({"role": "system", "content": system_prompt})
        
        for msg in messages:
            formatted_messages.append({"role": msg.role, "content": msg.content})
        
        payload = {
            "model": model,
            "messages": formatted_messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "stream": True
        }
        
        try:
            async with self.session.post(
                f"{self.base_url}/chat/completions",
                headers=self.get_headers(),
                json=payload
            ) as response:
                
                if response.status != 200:
                    error_text = await response.text()
                    raise Exception(f"API request failed with status {response.status}: {error_text}")
                
                async for line in response.content:
                    line = line.decode('utf-8').strip()
                    
                    if line.startswith('data: '):
                        data = line[6:]  # Remove 'data: ' prefix
                        
                        if data == '[DONE]':
                            break
                            
                        try:
                            chunk = json.loads(data)
                            yield chunk
                        except json.JSONDecodeError:
                            continue
                            
        except Exception as e:
            raise Exception(f"Stream request failed: {str(e)}")
    
    async def get_complete_response(
        self,
        model: str = "anthropic/claude-sonnet-4",
        system_prompt: str = "",
        messages: List[Message] = None,
        max_tokens: int = 16_382,
        temperature: float = 0.0
    ) -> str:
        """
        스트림에서 완전한 응답 텍스트를 수집합니다.
        """
        complete_text = ""
        
        async for chunk in self.create_message_stream(
            model=model,
            system_prompt=system_prompt, 
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature
        ):
            if 'choices' in chunk and len(chunk['choices']) > 0:
                delta = chunk['choices'][0].get('delta', {})
                if 'content' in delta:
                    complete_text += delta['content']
        
        return complete_text
