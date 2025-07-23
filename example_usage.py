"""
OpenRouter API 클라이언트 사용 예제
"""
import asyncio
from openrouter_client import OpenRouterClient, Message
from openrouter_sync_client import OpenRouterSyncClient
from planning_prompt import PLANNING_PROMPTS


async def async_example():
    """비동기 클라이언트 사용 예제"""
    print("=== 비동기 클라이언트 예제 ===")
    
    # API 키 설정 (실제 키로 교체하세요)
    api_key = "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"
    
    async with OpenRouterClient(api_key) as client:
        system_prompt = PLANNING_PROMPTS
        messages = [
            Message(role="user", content="Write a simple Python function to calculate fibonacci numbers")
        ]
        
        print("스트리밍 응답:")
        print("-" * 50)
        
        # 스트리밍으로 응답 받기
        async for chunk in client.create_message_stream(
            model="anthropic/claude-sonnet-4",
            system_prompt=system_prompt,
            messages=messages,
            max_tokens=1000
        ):
            if 'choices' in chunk and len(chunk['choices']) > 0:
                delta = chunk['choices'][0].get('delta', {})
                if 'content' in delta:
                    print(delta['content'], end='', flush=True)
        
        print("\n" + "-" * 50)


def sync_example():
    """동기 클라이언트 사용 예제"""
    print("\n=== 동기 클라이언트 예제 ===")
    
    # API 키 설정 (실제 키로 교체하세요)
    api_key = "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"
    
    client = OpenRouterSyncClient(api_key)
    
    system_prompt = PLANNING_PROMPTS
    messages = [
        Message(role="user", content="Explain what a REST API is in simple terms")
    ]
    
    print("완전한 응답:")
    print("-" * 50)
    
    # 완전한 응답 받기
    response = client.get_complete_response(
        model="anthropic/claude-sonnet-4",
        system_prompt=system_prompt,
        messages=messages,
        max_tokens=500
    )
    
    print(response)
    print("-" * 50)


def conversation_example():
    """대화형 예제"""
    print("\n=== 대화형 예제 ===")
    
    api_key = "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"
    client = OpenRouterSyncClient(api_key)
    
    # 대화 히스토리 유지
    messages = []
    system_prompt = PLANNING_PROMPTS
    
    # 첫 번째 메시지
    messages.append(Message(role="user", content="What is Python?"))
    
    print("User: What is Python?")
    print("Assistant: ", end="")
    
    response1 = ""
    for chunk in client.create_message_stream(
        model="anthropic/claude-sonnet-4",
        system_prompt=system_prompt,
        messages=messages,
        max_tokens=200
    ):
        if 'choices' in chunk and len(chunk['choices']) > 0:
            delta = chunk['choices'][0].get('delta', {})
            if 'content' in delta:
                response1 += delta['content']
                print(delta['content'], end='', flush=True)
    
    # 응답을 대화 히스토리에 추가
    messages.append(Message(role="assistant", content=response1))
    
    # 두 번째 메시지
    messages.append(Message(role="user", content="Can you give me a simple example?"))
    
    print("\n\nUser: Can you give me a simple example?")
    print("Assistant: ", end="")
    
    for chunk in client.create_message_stream(
        model="anthropic/claude-sonnet-4",
        system_prompt=system_prompt,
        messages=messages,
        max_tokens=300
    ):
        if 'choices' in chunk and len(chunk['choices']) > 0:
            delta = chunk['choices'][0].get('delta', {})
            if 'content' in delta:
                print(delta['content'], end='', flush=True)
    
    print("\n")


async def main():
    """메인 함수"""
    print("OpenRouter API 클라이언트 예제")
    print("=" * 60)
    
    # 비동기 예제 실행
    await async_example()
    
    # 동기 예제 실행
    sync_example()
    
    # 대화형 예제 실행
    conversation_example()


if __name__ == "__main__":
    asyncio.run(main())