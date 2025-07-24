"""
input.py의 요구사항을 사용해서 shadcn UI 모달 페이지를 생성하는 스크립트
"""
import asyncio
from openrouter_client import OpenRouterClient, Message
from input_text import INPUT, INPUT_WO_DESIGN
from planning_prompt import PLANNING_PROMPTS

OPENROUTER_API = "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"

async def create_modal_page():
    """AI Planning Agent를 사용해서 모달 페이지 생성 계획 수립"""
    
    # API 키 설정
    api_key = OPENROUTER_API
    
    async with OpenRouterClient(api_key) as client:
        system_prompt = PLANNING_PROMPTS
        
        messages = [
            Message(role="user", content=INPUT)
        ]

        print("=" * 80)
        
        # 스트리밍으로 코드 받기
        async for chunk in client.create_message_stream(
            model="anthropic/claude-sonnet-4",
            system_prompt=system_prompt,
            messages=messages,
            max_tokens=8192,
            temperature=0.0
        ):
            if 'choices' in chunk and len(chunk['choices']) > 0:
                delta = chunk['choices'][0].get('delta', {})
                if 'content' in delta:
                    print(delta['content'], end='', flush=True)
        
        print("\n" + "=" * 80)

if __name__ == "__main__":
    asyncio.run(create_modal_page())