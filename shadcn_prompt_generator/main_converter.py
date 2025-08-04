"""HTML to shadcn/ui 변환 시스템 - 통합 실행기

사용자가 원하는 방식을 선택할 수 있는 통합 인터페이스
"""

from pathlib import Path
import sys

# Add project root to sys.path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import os

from shadcn_prompt_generator.enhanced_mapper import EnhancedShadcnMapper
from shadcn_prompt_generator.json_based.json_component_extractor import (
    JsonBasedShadcnMapper,
    JsonComponentExtractor,
)
from shadcn_prompt_generator.yaml_based.yaml_based_mapper import YamlBasedShadcnMapper


class ShadcnConverterHub:
    """모든 변환 방식을 통합한 허브 클래스"""

    def __init__(self):
        self.json_mapper = JsonBasedShadcnMapper()
        self.yaml_mapper = YamlBasedShadcnMapper()
        self.enhanced_mapper = EnhancedShadcnMapper()
        self.json_extractor = JsonComponentExtractor()

    def show_menu(self):
        """메인 메뉴 표시"""
        print("🎯 HTML to shadcn/ui 변환 시스템")
        print("=" * 50)
        print("\n변환 방식을 선택해주세요:")
        print("1. JSON 기반 (추천) - 컴포넌트 추출 → 선택 → 변환")
        print("2. YAML 기반 - 설정 파일로 관리")
        print("3. 대화형 CLI - 실시간 설정")
        print("4. 방법 비교 - 각 방식의 장단점 보기")
        print("5. 종료")

    def run_json_workflow(self, html_string: str):
        """JSON 기반 워크플로우 실행"""
        print("\n🎯 JSON 기반 변환 워크플로우")
        print("=" * 40)

        print("1. 새로운 컴포넌트 추출")
        print("2. 기존 JSON 설정 사용")

        choice = input("선택 (1-2): ").strip()

        if choice == "1":
            # 새로운 JSON 생성
            output_path = self.json_extractor.extract_components_to_json(
                html_string, "extracted_components.json"
            )

            print(f"\n📝 JSON 파일이 생성되었습니다: {output_path}")
            print("\n💡 다음 단계:")
            print("   1. 생성된 JSON 파일을 열어서 편집")
            print("   2. 'selected' 필드에서 원하는 variant/size 선택")
            print("   3. 'selected_props'에 추가 속성 설정")
            print("   4. 다시 이 프로그램을 실행하여 '2. 기존 JSON 설정 사용' 선택")

            return None

        if choice == "2":
            # 기존 JSON 사용
            json_files = [
                f for f in os.listdir(".") if f.endswith(".json") and "component" in f
            ]

            if not json_files:
                print("❌ JSON 설정 파일을 찾을 수 없습니다.")
                return None

            print(f"\n사용 가능한 JSON 파일: {', '.join(json_files)}")
            json_path = input("사용할 JSON 파일명: ").strip()

            if not os.path.exists(json_path):
                print(f"❌ 파일을 찾을 수 없습니다: {json_path}")
                return None

            result = self.json_mapper.convert_with_json_workflow(html_string, json_path)
            return result

        return None

    def run_yaml_workflow(self, html_string: str):
        """YAML 기반 워크플로우 실행"""
        print("\n🎯 YAML 기반 변환 워크플로우")
        print("=" * 40)

        available_configs = self.yaml_mapper.yaml_manager.list_configs()

        if available_configs:
            print(f"사용 가능한 YAML 설정: {', '.join(available_configs)}")
            print("1. 기존 설정 사용")
            print("2. 새 설정 생성")

            choice = input("선택 (1-2): ").strip()

            if choice == "1":
                config_name = input("설정 이름 입력: ").strip()
                return self.yaml_mapper.convert_with_yaml_config(
                    html_string, config_name
                )
            return self.yaml_mapper.convert_with_yaml_config(html_string)
        print("YAML 설정을 새로 생성합니다...")
        return self.yaml_mapper.convert_with_yaml_config(html_string)

    def run_interactive_workflow(self, html_string: str):
        """대화형 워크플로우 실행"""
        print("\n🎯 대화형 CLI 워크플로우")
        print("=" * 40)

        print("변환 방법을 선택해주세요:")
        print("1. 단계별 프롬프트 (빠름)")
        print("2. 상세 대화형 설정 (세밀함)")
        print("3. 템플릿 선택 (가장 빠름)")

        choice = input("선택 (1-3): ").strip()
        method_map = {"1": "step_by_step", "2": "interactive", "3": "template"}
        method = method_map.get(choice, "step_by_step")

        return self.enhanced_mapper.convert_html_with_variants(html_string, method)

    def run(self):
        """메인 실행 함수"""
        # 샘플 HTML (사용자가 제공한 것)
        sample_html = """
        <div id="app" data-v-app>
          <div id="shareLink" class="modal-wrap shared-link">
            <div class="modal-dialog">
              <div class="modal-content">
                <div class="modal-header">
                  <h4 class="modal-title">공유 링크</h4>
                  <button id="close-modal" class="modal-close" type="button">
                    <span class="a11y-hidden">창닫기</span>
                  </button>
                </div>
                <div class="modal-body">
                  <p class="text">
                    대화 공유를 위한 링크가 생성되었습니다. <br />
                    공유한 링크는
                    <button type="button" class="btn-text-link">설정</button>
                    에서 관리 가능하며, 1년 간 유효합니다.
                  </p>
                  <p class="warning-text">
                    ※ 공유된 정보 내용으로 인해 보안 이슈 발생 가능성 있으니 다시 한
                    번 확인해주세요.
                  </p>
                  <div class="copy-box">
                    <button type="button" class="url">
                      https://assistant.samsungds.net/#/share-chat/c2782062-1677-40f4-be08-1369efcad0d5
                    </button>
                    <button type="button" class="basic-btn icon-only">
                      <i class="btn-clip-copy"></i>
                      <span>클립보드복사</span>
                    </button>
                  </div>
                </div>
                <div class="modal-footer">
                  <button class="basic-btn large" type="button">닫기</button>
                </div>
              </div>
            </div>
            <div id="note" class="note-layer-wrap" style="display: none"></div>
          </div>
        </div>
        """

        while True:
            self.show_menu()
            choice = input("\n선택 (1-5): ").strip()

            if choice == "1":
                result = self.run_json_workflow(sample_html)
                if result:
                    print("\n🎉 변환 결과:")
                    print("=" * 50)
                    print(result)

            elif choice == "2":
                result = self.run_yaml_workflow(sample_html)
                if result:
                    print("\n🎉 변환 결과:")
                    print("=" * 50)
                    print(result)

            elif choice == "3":
                result = self.run_interactive_workflow(sample_html)
                if result:
                    print("\n🎉 변환 결과:")
                    print("=" * 50)
                    print(result)

            elif choice == "4":
                print("\n")
                # print_comparison()  # Function not available
                print("⚠️ Comparison function is currently unavailable")

            elif choice == "5":
                print("\n👋 프로그램을 종료합니다.")
                break

            else:
                print("❌ 잘못된 선택입니다.")

            input("\n계속하려면 Enter를 누르세요...")
            print("\n" * 2)


def main():
    """메인 함수"""
    try:
        hub = ShadcnConverterHub()
        hub.run()
    except KeyboardInterrupt:
        print("\n\n👋 프로그램이 중단되었습니다.")
    except Exception as e:
        print(f"\n❌ 오류가 발생했습니다: {e}")


if __name__ == "__main__":
    main()
