"""
HTML to shadcn/ui 변환 시스템 - 메인 런처

사용자가 원하는 변환 방식을 선택할 수 있는 통합 런처
"""

from json_converter import JsonConverterApp
from yaml_converter import YamlConverterApp

class ShadcnConverterLauncher:
    """변환 방식 선택 런처"""
    
    def show_menu(self):
        """메인 메뉴 표시"""
        print("🎯 HTML to shadcn/ui 변환 시스템")
        print("=" * 50)
        print("\n🚀 변환 방식을 선택해주세요:")
        print("1. JSON 기반 변환기 (추천)")
        print("   └─ 컴포넌트 추출 → JSON 편집 → 코드 생성")
        print("2. YAML 기반 변환기")
        print("   └─ 템플릿 선택 → 설정 관리 → 코드 생성")
        print("3. 방법 비교 보기")
        print("4. 종료")
    
    def launch_json_converter(self):
        """JSON 변환기 실행"""
        print("\n🔄 JSON 기반 변환기를 시작합니다...")
        try:
            app = JsonConverterApp()
            app.run()
        except Exception as e:
            print(f"❌ JSON 변환기 실행 중 오류: {e}")
    
    def launch_yaml_converter(self):
        """YAML 변환기 실행"""
        print("\n🔄 YAML 기반 변환기를 시작합니다...")
        try:
            app = YamlConverterApp()
            app.run()
        except Exception as e:
            print(f"❌ YAML 변환기 실행 중 오류: {e}")
    
    def show_comparison(self):
        """방법 비교 표시"""
        print("\n📊 변환 방식 비교:")
        print("\n🎯 JSON 기반 접근:")
        print("   • 실시간 HTML 분석")
        print("   • 대화형 variant 선택")
        print("   • 개별 컴포넌트 커스터마이징")
        print("   • 유연한 일회성 변환")
        
        print("\n📄 YAML 기반 접근:")
        print("   • 사전 정의된 디자인 템플릿")
        print("   • 일관된 팀 표준 적용")
        print("   • 재사용 가능한 설정")
        print("   • 대량 변환에 최적화")
        
        print("\n💡 권장사항:")
        print("   • 처음 사용: JSON 기반 (직관적)")
        print("   • 팀 프로젝트: YAML 기반 (표준화)")
        print("   • 빠른 프로토타이핑: JSON 기반")
    
    def run(self):
        """메인 실행 함수"""
        while True:
            self.show_menu()
            choice = input("\n선택 (1-4): ").strip()
            
            if choice == "1":
                self.launch_json_converter()
            
            elif choice == "2":
                self.launch_yaml_converter()
            
            elif choice == "3":
                self.show_comparison()
            
            elif choice == "4":
                print("\n👋 변환 시스템을 종료합니다.")
                break
            
            else:
                print("❌ 잘못된 선택입니다.")
            
            print("\n" + "="*50)
            input("메인 메뉴로 돌아가려면 Enter를 누르세요...")
            print("\n" * 2)

def main():
    """메인 함수"""
    try:
        launcher = ShadcnConverterLauncher()
        launcher.run()
    except KeyboardInterrupt:
        print("\n\n👋 프로그램이 중단되었습니다.")
    except Exception as e:
        print(f"\n❌ 오류가 발생했습니다: {e}")

if __name__ == "__main__":
    main()
