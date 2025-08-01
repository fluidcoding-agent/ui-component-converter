"""
JSON 기반 HTML to shadcn/ui 변환기

JSON 워크플로우 전용 실행기:
1. HTML에서 컴포넌트 추출 → JSON 생성
2. 사용자가 JSON 편집 → variant 선택
3. 편집된 JSON → shadcn 코드 생성
"""

from json_based.json_component_extractor import JsonBasedShadcnMapper, JsonComponentExtractor
import os

class JsonConverterApp:
    """JSON 기반 변환 전용 애플리케이션"""
    
    def __init__(self):
        self.json_mapper = JsonBasedShadcnMapper()
        self.json_extractor = JsonComponentExtractor()
    
    def show_menu(self):
        """JSON 변환 메뉴 표시"""
        print("🎯 JSON 기반 HTML to shadcn/ui 변환기")
        print("=" * 50)
        print("\n🔄 워크플로우:")
        print("   1. HTML 분석 → 컴포넌트 추출 → JSON 생성")
        print("   2. JSON 편집 → variant/size/props 선택")
        print("   3. 편집된 JSON → shadcn 코드 자동 생성")
        print("\n📋 메뉴:")
        print("1. 새로운 컴포넌트 추출 (HTML → JSON)")
        print("2. 기존 JSON 설정으로 변환 (JSON → shadcn)")
        print("3. JSON 파일 목록 보기")
        print("4. 사용법 가이드")
        print("5. 종료")
    
    def extract_components(self, html_string: str):
        """HTML에서 컴포넌트 추출하여 JSON 생성"""
        print("\n🔍 HTML에서 컴포넌트 분석 중...")
        print("=" * 40)
        
        # 출력 파일명 입력
        default_name = "extracted_components.json"
        filename = input(f"JSON 파일명 입력 (기본값: {default_name}): ").strip()
        if not filename:
            filename = default_name
        
        # 컴포넌트 추출
        output_path = self.json_extractor.extract_components_to_json(html_string, filename)
        
        print(f"\n✅ JSON 파일 생성 완료: {output_path}")
        print("\n💡 다음 단계 가이드:")
        print("   1. 생성된 JSON 파일을 텍스트 에디터로 열기")
        print("   2. 각 컴포넌트의 'selected' 필드 편집:")
        print("      - variants.selected: 원하는 스타일 선택")
        print("      - sizes.selected: 원하는 크기 선택")
        print("      - props.selected: 추가 속성 설정")
        print("   3. 파일 저장 후 '2. 기존 JSON 설정으로 변환' 메뉴 선택")
        
        # 샘플 편집 예시 보여주기
        print("\n📝 편집 예시:")
        print('   "variants": {')
        print('     "available": ["default", "outline", "ghost"],')
        print('     "selected": "outline"  ← 이 부분을 편집')
        print('   }')
        
        return output_path
    
    def convert_with_json(self, html_string: str):
        """기존 JSON 설정으로 변환"""
        print("\n📄 JSON 설정 파일로 변환")
        print("=" * 40)
        
        # JSON 파일 목록 확인
        json_files = [f for f in os.listdir('.') if f.endswith('.json') and 'component' in f.lower()]
        
        if not json_files:
            print("❌ JSON 설정 파일을 찾을 수 없습니다.")
            print("💡 먼저 '1. 새로운 컴포넌트 추출' 메뉴를 사용해주세요.")
            return None
        
        print(f"📋 사용 가능한 JSON 파일: {len(json_files)}개")
        for i, filename in enumerate(json_files, 1):
            print(f"   {i}. {filename}")
        
        # 파일 선택
        choice = input(f"\n파일 선택 (1-{len(json_files)}) 또는 파일명 직접 입력: ").strip()
        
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
        
        json_files = [f for f in os.listdir('.') if f.endswith('.json')]
        
        if not json_files:
            print("❌ JSON 파일을 찾을 수 없습니다.")
            return
        
        for i, filename in enumerate(json_files, 1):
            file_size = os.path.getsize(filename)
            print(f"   {i}. {filename} ({file_size} bytes)")
            
            # 파일 내용 미리보기
            try:
                import json
                with open(filename, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    if 'components' in data:
                        components = list(data['components'].keys())
                        print(f"      컴포넌트: {', '.join(components[:5])}")
                        if len(components) > 5:
                            print(f"      + {len(components) - 5}개 더...")
            except:
                print("      (파일 읽기 오류)")
    
    def show_guide(self):
        """사용법 가이드 표시"""
        print("\n📖 JSON 기반 변환기 사용 가이드")
        print("=" * 50)
        
        print("\n🎯 JSON 방식의 장점:")
        print("   • 직관적인 구조로 한눈에 파악 가능")
        print("   • 설정 파일 재사용 및 공유 용이")
        print("   • Git으로 변경사항 추적 가능")
        print("   • 팀 프로젝트 표준화에 최적")
        
        print("\n🔄 사용 워크플로우:")
        print("   1단계: HTML 제공 → '1. 새로운 컴포넌트 추출' 실행")
        print("   2단계: 생성된 JSON 파일 편집 → variant/size 선택")
        print("   3단계: '2. 기존 JSON 설정으로 변환' 실행")
        print("   4단계: 생성된 shadcn 코드 복사 → 프로젝트에 적용")
        
        print("\n📝 JSON 편집 팁:")
        print("   • 'selected' 필드만 편집하면 됨")
        print("   • 'available' 목록에서 값을 선택")
        print("   • props.selected에 추가 CSS 클래스 설정 가능")
        
        print("\n💡 예시:")
        print('   "Button": {')
        print('     "options": {')
        print('       "variants": {')
        print('         "available": ["default", "outline", "ghost"],')
        print('         "selected": "outline"  ← 원하는 값으로 변경')
        print('       },')
        print('       "props": {')
        print('         "selected": {')
        print('           "className": "hover:bg-blue-50"  ← CSS 클래스 추가')
        print('         }')
        print('       }')
        print('     }')
        print('   }')
    
    def run(self):
        """메인 실행 함수"""
        # 샘플 HTML (사용자가 제공한 것)
        sample_html = '''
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
        '''
        
        while True:
            self.show_menu()
            choice = input("\n선택 (1-5): ").strip()
            
            if choice == "1":
                self.extract_components(sample_html)
            
            elif choice == "2":
                result = self.convert_with_json(sample_html)
                if result:
                    print("\n🎉 변환 결과:")
                    print("=" * 50)
                    print(result)
                    
                    # 결과를 파일로 저장할지 묻기
                    save = input("\n💾 결과를 파일로 저장하시겠습니까? (y/N): ").strip().lower()
                    if save == 'y':
                        filename = input("파일명 입력 (기본값: GeneratedComponent.tsx): ").strip()
                        if not filename:
                            filename = "GeneratedComponent.tsx"
                        
                        with open(filename, 'w', encoding='utf-8') as f:
                            f.write(result)
                        print(f"✅ 파일 저장 완료: {filename}")
            
            elif choice == "3":
                self.list_json_files()
            
            elif choice == "4":
                self.show_guide()
            
            elif choice == "5":
                print("\n👋 JSON 변환기를 종료합니다.")
                break
            
            else:
                print("❌ 잘못된 선택입니다.")
            
            input("\n계속하려면 Enter를 누르세요...")
            print("\n" * 2)

def main():
    """메인 함수"""
    try:
        app = JsonConverterApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 프로그램이 중단되었습니다.")
    except Exception as e:
        print(f"\n❌ 오류가 발생했습니다: {e}")

if __name__ == "__main__":
    main()
