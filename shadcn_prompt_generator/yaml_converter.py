"""
YAML 기반 HTML to shadcn/ui 변환기

YAML 워크플로우 전용 실행기:
1. 사전 정의된 템플릿 선택 (minimal, corporate, vibrant)
2. 필요시 YAML 파일 편집
3. YAML 설정으로 shadcn 코드 생성
"""

from yaml_based.yaml_based_mapper import YamlBasedShadcnMapper
import os

class YamlConverterApp:
    """YAML 기반 변환 전용 애플리케이션"""
    
    def __init__(self):
        self.yaml_mapper = YamlBasedShadcnMapper()
    
    def show_menu(self):
        """YAML 변환 메뉴 표시"""
        print("🎯 YAML 기반 HTML to shadcn/ui 변환기")
        print("=" * 50)
        print("\n🔄 워크플로우:")
        print("   1. 사전 정의된 템플릿 선택 또는 새 설정 생성")
        print("   2. 필요시 YAML 파일 편집")
        print("   3. YAML 설정으로 shadcn 코드 자동 생성")
        print("\n📋 메뉴:")
        print("1. 기존 YAML 설정으로 변환")
        print("2. 새로운 YAML 설정 생성")
        print("3. YAML 파일 목록 보기")
        print("4. 사전 정의된 템플릿 보기")
        print("5. 사용법 가이드")
        print("6. 종료")
    
    def convert_with_existing_yaml(self, html_string: str):
        """기존 YAML 설정으로 변환"""
        print("\n📄 기존 YAML 설정으로 변환")
        print("=" * 40)
        
        # 사용 가능한 설정 확인
        available_configs = self.yaml_mapper.yaml_manager.list_configs()
        
        if not available_configs:
            print("❌ YAML 설정 파일을 찾을 수 없습니다.")
            print("💡 먼저 '2. 새로운 YAML 설정 생성' 메뉴를 사용해주세요.")
            return None
        
        print(f"📋 사용 가능한 YAML 설정: {len(available_configs)}개")
        for i, config_name in enumerate(available_configs, 1):
            print(f"   {i}. {config_name}")
            
            # 설정 미리보기
            try:
                config_path = f"../shadcn_configs/{config_name}.yaml"
                if os.path.exists(config_path):
                    import yaml
                    with open(config_path, 'r', encoding='utf-8') as f:
                        data = yaml.safe_load(f)
                        theme = data.get('theme', {})
                        style = theme.get('overall_style', 'unknown')
                        size = theme.get('preferred_size', 'unknown')
                        print(f"      스타일: {style}, 크기: {size}")
            except:
                print("      (설정 미리보기 불가)")
        
        # 설정 선택
        choice = input(f"\n설정 선택 (1-{len(available_configs)}) 또는 설정명 직접 입력: ").strip()
        
        if choice.isdigit() and 1 <= int(choice) <= len(available_configs):
            config_name = available_configs[int(choice) - 1]
        else:
            config_name = choice
        
        print(f"📝 사용 설정: {config_name}")
        
        # 변환 실행
        try:
            result = self.yaml_mapper.convert_with_yaml_config(html_string, config_name)
            return result
        except Exception as e:
            print(f"❌ 변환 중 오류 발생: {e}")
            return None
    
    def create_new_yaml_config(self, html_string: str):
        """새로운 YAML 설정 생성"""
        print("\n🆕 새로운 YAML 설정 생성")
        print("=" * 40)
        
        # 프로젝트 정보 입력
        print("📝 프로젝트 정보 입력:")
        project_name = input("프로젝트 이름: ").strip() or "My Shadcn Project"
        project_desc = input("프로젝트 설명: ").strip() or "shadcn/ui 컴포넌트 프로젝트"
        
        # 전체적인 스타일 선택
        print("\n🎨 전체적인 디자인 스타일 선택:")
        print("1. minimal - 깔끔하고 미니멀한 디자인")
        print("2. corporate - 기업용 안정적인 디자인")
        print("3. vibrant - 활발하고 역동적인 디자인")
        print("4. custom - 직접 설정")
        
        style_choice = input("선택 (1-4): ").strip()
        style_map = {
            "1": "minimal",
            "2": "corporate", 
            "3": "vibrant",
            "4": "custom"
        }
        overall_style = style_map.get(style_choice, "minimal")
        
        # 선호 크기 선택
        print("\n📏 기본 컴포넌트 크기 선택:")
        print("1. sm - 작은 크기")
        print("2. default - 기본 크기")
        print("3. lg - 큰 크기")
        
        size_choice = input("선택 (1-3): ").strip()
        size_map = {"1": "sm", "2": "default", "3": "lg"}
        preferred_size = size_map.get(size_choice, "default")
        
        # 설정 파일명 생성
        config_name = project_name.lower().replace(" ", "_").replace("-", "_")
        config_name = input(f"설정 파일명 (기본값: {config_name}): ").strip() or config_name
        
        print(f"\n🔄 '{overall_style}' 스타일 기반으로 설정 생성 중...")
        
        # 기존 템플릿 기반으로 새 설정 생성
        try:
            if overall_style in ["minimal", "corporate", "vibrant"]:
                # 기존 템플릿 복사
                base_config_path = f"../shadcn_configs/{overall_style}.yaml"
                new_config_path = f"../shadcn_configs/{config_name}.yaml"
                
                if os.path.exists(base_config_path):
                    import yaml
                    with open(base_config_path, 'r', encoding='utf-8') as f:
                        config_data = yaml.safe_load(f)
                    
                    # 프로젝트 정보 업데이트
                    config_data['project'] = {
                        'name': project_name,
                        'description': project_desc
                    }
                    config_data['theme']['preferred_size'] = preferred_size
                    
                    with open(new_config_path, 'w', encoding='utf-8') as f:
                        yaml.dump(config_data, f, default_flow_style=False, allow_unicode=True, indent=2)
                    
                    print(f"✅ YAML 설정 파일 생성 완료: {new_config_path}")
                else:
                    # 새로운 템플릿 생성
                    result = self.yaml_mapper.convert_with_yaml_config(html_string, None)
                    return result
            else:
                # 커스텀 설정 생성
                result = self.yaml_mapper.convert_with_yaml_config(html_string, None)
                return result
                
        except Exception as e:
            print(f"❌ 설정 생성 중 오류 발생: {e}")
            return None
        
        print("\n💡 다음 단계:")
        print(f"   1. 생성된 YAML 파일 편집: {new_config_path}")
        print("   2. '1. 기존 YAML 설정으로 변환' 메뉴에서 새 설정 사용")
        
        return None
    
    def list_yaml_files(self):
        """YAML 파일 목록 표시"""
        print("\n📁 YAML 설정 파일 목록")
        print("=" * 40)
        
        configs_dir = "../shadcn_configs"
        if not os.path.exists(configs_dir):
            print("❌ YAML 설정 디렉토리를 찾을 수 없습니다.")
            return
        
        yaml_files = [f for f in os.listdir(configs_dir) if f.endswith('.yaml')]
        
        if not yaml_files:
            print("❌ YAML 파일을 찾을 수 없습니다.")
            return
        
        for i, filename in enumerate(yaml_files, 1):
            file_path = os.path.join(configs_dir, filename)
            file_size = os.path.getsize(file_path)
            config_name = filename.replace('.yaml', '')
            print(f"   {i}. {config_name} ({file_size} bytes)")
            
            # 파일 내용 미리보기
            try:
                import yaml
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = yaml.safe_load(f)
                    
                    project_info = data.get('project', {})
                    theme_info = data.get('theme', {})
                    components = data.get('components', {})
                    
                    if project_info.get('name'):
                        print(f"      프로젝트: {project_info['name']}")
                    if theme_info.get('overall_style'):
                        print(f"      스타일: {theme_info['overall_style']}")
                    if components:
                        print(f"      컴포넌트: {len(components)}개")
            except:
                print("      (파일 읽기 오류)")
    
    def show_predefined_templates(self):
        """사전 정의된 템플릿 보기"""
        print("\n🎨 사전 정의된 템플릿")
        print("=" * 40)
        
        templates = {
            "minimal": {
                "description": "깔끔하고 미니멀한 디자인",
                "style": "outline 위주, 작은 크기",
                "use_case": "블로그, 문서 사이트"
            },
            "corporate": {
                "description": "기업용 안정적인 디자인",
                "style": "default 위주, 표준 크기",
                "use_case": "관리자 패널, 업무 시스템"
            },
            "vibrant": {
                "description": "활발하고 역동적인 디자인",
                "style": "default 위주, 큰 크기, 굵은 폰트",
                "use_case": "마케팅 사이트, 포트폴리오"
            }
        }
        
        for template_name, info in templates.items():
            print(f"\n📌 {template_name.upper()}")
            print(f"   설명: {info['description']}")
            print(f"   스타일: {info['style']}")
            print(f"   추천 용도: {info['use_case']}")
            
            # 실제 설정 파일이 있는지 확인
            config_path = f"../shadcn_configs/{template_name}.yaml"
            if os.path.exists(config_path):
                print(f"   상태: ✅ 사용 가능")
            else:
                print(f"   상태: ❌ 파일 없음")
    
    def show_guide(self):
        """사용법 가이드 표시"""
        print("\n📖 YAML 기반 변환기 사용 가이드")
        print("=" * 50)
        
        print("\n🎯 YAML 방식의 장점:")
        print("   • 팀 프로젝트 설정 표준화")
        print("   • Git으로 설정 버전 관리")
        print("   • 사전 정의된 템플릿 활용")
        print("   • 반복 작업 효율성 극대화")
        
        print("\n🔄 사용 워크플로우:")
        print("   1단계: 템플릿 선택 또는 새 설정 생성")
        print("   2단계: 필요시 YAML 파일 편집")
        print("   3단계: 설정으로 shadcn 코드 생성")
        print("   4단계: 팀과 설정 공유")
        
        print("\n📝 YAML 편집 팁:")
        print("   • theme 섹션: 전체적인 스타일 방향")
        print("   • components 섹션: 컴포넌트별 세부 설정")
        print("   • variant/size 필드 값 변경")
        print("   • props에 추가 CSS 클래스 설정")
        
        print("\n💡 예시:")
        print("   theme:")
        print("     overall_style: minimal")
        print("     preferred_size: sm")
        print("   components:")
        print("     Button:")
        print("       variant: outline")
        print("       size: sm")
        print("       props:")
        print("         className: 'hover:bg-gray-50'")
    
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
            choice = input("\n선택 (1-6): ").strip()
            
            if choice == "1":
                result = self.convert_with_existing_yaml(sample_html)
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
            
            elif choice == "2":
                result = self.create_new_yaml_config(sample_html)
                if result:
                    print("\n🎉 변환 결과:")
                    print("=" * 50)
                    print(result)
            
            elif choice == "3":
                self.list_yaml_files()
            
            elif choice == "4":
                self.show_predefined_templates()
            
            elif choice == "5":
                self.show_guide()
            
            elif choice == "6":
                print("\n👋 YAML 변환기를 종료합니다.")
                break
            
            else:
                print("❌ 잘못된 선택입니다.")
            
            input("\n계속하려면 Enter를 누르세요...")
            print("\n" * 2)

def main():
    """메인 함수"""
    try:
        app = YamlConverterApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 프로그램이 중단되었습니다.")
    except Exception as e:
        print(f"\n❌ 오류가 발생했습니다: {e}")

if __name__ == "__main__":
    main()
