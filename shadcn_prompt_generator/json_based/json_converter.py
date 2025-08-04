"""JSON 기반 HTML to shadcn/ui 변환기

JSON 워크플로우 전용 실행기:
1. HTML에서 컴포넌트 추출 → JSON 생성
2. 사용자가 JSON 편집 → variant 선택
3. 편집된 JSON → shadcn 코드 생성
"""

import argparse
import os
from pathlib import Path
import sys

# Add project root to sys.path to access all modules
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

# Now we can import both local and external modules
from input_text.share_link_create_html import INPUT
from shadcn_prompt_generator.json_based.json_component_extractor import (
    JsonBasedShadcnMapper,
    JsonComponentExtractor,
)


class JsonConverterApp:
    """JSON 기반 변환 전용 애플리케이션"""

    def __init__(self):
        self.json_mapper = JsonBasedShadcnMapper()
        self.json_extractor = JsonComponentExtractor()

    def extract_components(self, html_string: str):
        """Extract components from HTML and generate JSON"""
        filename = "extracted_components.json"
        output_path = self.json_extractor.extract_components_to_json(
            html_string, filename
        )

        return output_path

    def convert_with_json(self, html_string: str):
        """기존 JSON 설정으로 변환"""
        print("\n📄 JSON 설정 파일로 변환")
        print("=" * 40)

        # JSON 파일 목록 확인
        json_files = [
            f
            for f in os.listdir(".")
            if f.endswith(".json") and "component" in f.lower()
        ]

        if not json_files:
            print("❌ JSON 설정 파일을 찾을 수 없습니다.")
            print("💡 먼저 '1. 새로운 컴포넌트 추출' 메뉴를 사용해주세요.")
            return None

        print(f"📋 사용 가능한 JSON 파일: {len(json_files)}개")
        for i, filename in enumerate(json_files, 1):
            print(f"   {i}. {filename}")

        # 파일 선택
        choice = input(
            f"\n파일 선택 (1-{len(json_files)}) 또는 파일명 직접 입력: "
        ).strip()

        if choice.isdigit() and 1 <= int(choice) <= len(json_files):
            json_path = json_files[int(choice) - 1]
        else:
            json_path = choice

        if not os.path.exists(json_path):
            print(f"❌ 파일을 찾을 수 없습니다: {json_path}")
            return None

        print(f"📝 사용 설정: {json_path}")

        # 변환 실행
        try:
            result = self.json_mapper.convert_with_json_workflow(html_string, json_path)
            return result
        except Exception as e:
            print(f"❌ 변환 중 오류 발생: {e}")
            return None

    def list_json_files(self):
        """JSON 파일 목록 표시"""
        print("\n📁 JSON 설정 파일 목록")
        print("=" * 40)

        json_files = [f for f in os.listdir(".") if f.endswith(".json")]

        if not json_files:
            print("❌ JSON 파일을 찾을 수 없습니다.")
            return

        for i, filename in enumerate(json_files, 1):
            file_size = os.path.getsize(filename)
            print(f"   {i}. {filename} ({file_size} bytes)")

            # 파일 내용 미리보기
            try:
                import json

                with open(filename, encoding="utf-8") as f:
                    data = json.load(f)
                    if "components" in data:
                        components = list(data["components"].keys())
                        print(f"      컴포넌트: {', '.join(components[:5])}")
                        if len(components) > 5:
                            print(f"      + {len(components) - 5}개 더...")
            except:
                print("      (파일 읽기 오류)")


def main():
    parser = argparse.ArgumentParser(
        description="JSON-based HTML to component converter"
    )
    parser.add_argument("--input", default=INPUT, help="HTML input string to convert")

    args = parser.parse_args()
    input_html = args.input

    app = JsonConverterApp()
    app.extract_components(input_html)

    result = app.convert_with_json(input_html)
    print("=" * 50)
    print("\n Json conversion result:")
    print(result)

    tsx_filename = "GeneratedComponent.tsx"
    with open(tsx_filename, "w", encoding="utf-8") as f:
        f.write(result)


if __name__ == "__main__":
    main()
