import requests
import json
from typing import Dict, List, Optional, Generator, Any
from dataclasses import dataclass


@dataclass
class Message:
    role: str
    content: str


class OpenRouterSyncClient:
    def __init__(self, api_key: str, base_url: str = "https://openrouter.ai/api/v1"):
        self.api_key = api_key
        self.base_url = base_url
        
    def get_headers(self) -> Dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/cline/cline",
            "X-Title": "Cline"
        }
    
    def create_message_stream(
        self, 
        model: str = "anthropic/claude-sonnet-4",
        system_prompt: str = "",
        messages: List[Message] = None,
        max_tokens: int = 8192,
        temperature: float = 0.0
    ) -> Generator[Dict[str, Any], None, None]:
        """
        OpenRouter API를 사용하여 스트리밍 응답을 생성합니다.
        """
        if messages is None:
            messages = []
            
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
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=self.get_headers(),
                json=payload,
                stream=True
            )
            
            if response.status_code != 200:
                raise Exception(f"API request failed with status {response.status_code}: {response.text}")
            
            for line in response.iter_lines():
                if line:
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
    
    def get_complete_response(
        self,
        model: str = "anthropic/claude-sonnet-4", 
        system_prompt: str = "",
        messages: List[Message] = None,
        max_tokens: int = 8192,
        temperature: float = 0.0
    ) -> str:
        """
        스트림에서 완전한 응답 텍스트를 수집합니다.
        """
        complete_text = ""
        
        for chunk in self.create_message_stream(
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


# 사용 예제
def main():
    api_key = "your-openrouter-api-key"
    
    client = OpenRouterSyncClient(api_key)
    
    # 시스템 프롬프트와 메시지 설정
    system_prompt = "You are a helpful AI assistant."
    messages = [
        Message(role="user", content="Hello! Can you help me write a Python function?")
    ]
    
    print("=== 스트리밍 응답 ===")
    for chunk in client.create_message_stream(
        model="anthropic/claude-sonnet-4",
        system_prompt=system_prompt,
        messages=messages
    ):
        if 'choices' in chunk and len(chunk['choices']) > 0:
            delta = chunk['choices'][0].get('delta', {})
            if 'content' in delta:
                print(delta['content'], end='', flush=True)
    
    print("\n\n=== 완전한 응답 ===")
    complete_response = client.get_complete_response(
        model="anthropic/claude-sonnet-4",
        system_prompt=system_prompt,
        messages=messages
    )
    print(complete_response)


if __name__ == "__main__":
    main()