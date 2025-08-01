"""
YAML 설정을 사용하는 HTML to shadcn 변환기
"""

import sys
import os
# 상위 디렉토리 추가
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from html_to_shadcn_mapper import ShadcnMapper
from yaml_based.yaml_variant_manager import YamlVariantManager, ShadcnVariantConfig
from typing import Dict, List

class YamlBasedShadcnMapper(ShadcnMapper):
    """YAML 설정을 사용하는 shadcn 매퍼"""
    
    def __init__(self):
        super().__init__()
        self.yaml_manager = YamlVariantManager()
        self.user_variants: Dict[str, ShadcnVariantConfig] = {}
    
    def convert_with_yaml_config(self, 
                               html_string: str, 
                               config_name: str = None) -> str:
        """YAML 설정을 사용하여 HTML을 shadcn 컴포넌트로 변환"""
        
        print("🔍 HTML 구조 분석 중...")
        soup = self.parse_html(html_string)
        root_element = soup.find('div')
        
        if not root_element:
            return "// HTML 구조를 찾을 수 없습니다."
        
        # 1단계: 컴포넌트 감지
        self._detect_components(root_element)
        detected_components = list(self.required_imports)
        print(f"✅ 감지된 컴포넌트: {', '.join(detected_components)}")
        
        # 2단계: YAML 설정 처리
        if config_name:
            config_path = f"../shadcn_configs/{config_name}.yaml"
            if os.path.exists(config_path):
                print(f"📝 기존 설정 로드: {config_name}")
                self.user_variants = self.yaml_manager.load_config(config_path)
            else:
                print(f"❌ 설정 파일을 찾을 수 없습니다: {config_name}")
                return "// 설정 파일을 찾을 수 없습니다."
        else:
            # 설정이 없으면 새로 생성
            print("🎨 새 설정 파일 생성 중...")
            config_path = self.yaml_manager.create_template(detected_components, "generated")
            print(f"✅ 새 템플릿 생성: {config_path}")
            print("\n💡 생성된 템플릿을 편집한 후 다시 실행해주세요!")
            
            # 기본 설정으로 진행
            self.user_variants = self.yaml_manager.load_config(config_path)
        
        # 3단계: 컴포넌트 코드 생성
        print("🚀 shadcn 컴포넌트 코드 생성 중...")
        self.required_imports.clear()  # 리셋
        component_code = self.generate_component_code_with_variants(root_element)
        
        # 4단계: import 문 생성
        imports = self.generate_imports()
        
        # 5단계: 전체 코드 조합
        full_code = f"""{imports}export function GeneratedComponent() {{
  return (
{component_code.rstrip()}
  )
}}"""
        
        return full_code
    
    def _detect_components(self, element):
        """컴포넌트 미리 감지"""
        if element.name is None:
            return
        
        mapping = self.map_element_to_shadcn(element)
        self.required_imports.add(mapping.shadcn_component)
        
        for child in element.children:
            if child.name is not None:
                self._detect_components(child)
    
    def generate_component_code_with_variants(self, element, depth=0) -> str:
        """YAML variant 설정이 적용된 컴포넌트 코드 생성"""
        if element.name is None:  # 텍스트 노드
            text = element.strip()
            if text:
                return f"{'  ' * depth}{text}\n"
            return ""
        
        mapping = self.map_element_to_shadcn(element)
        component_name = mapping.shadcn_component
        
        # YAML 설정 적용
        if component_name in self.user_variants:
            user_variant = self.user_variants[component_name]
            
            # variant 적용
            if user_variant.variant:
                mapping.props["variant"] = user_variant.variant
            
            # size 적용
            if user_variant.size:
                mapping.props["size"] = user_variant.size
            
            # 추가 props 적용 (빈 값이 아닌 것만)
            for key, value in user_variant.props.items():
                if value:  # 빈 문자열이나 False가 아닌 경우만
                    mapping.props[key] = value
        
        # Props 문자열 생성
        props_str = ""
        for key, value in mapping.props.items():
            if value == 'true' or value is True:
                props_str += f" {key}"
            elif value == 'false' or value is False:
                continue  # false인 경우 props에 추가하지 않음
            else:
                props_str += f' {key}="{value}"'
        
        # 기존 속성 처리
        if element.get('id'):
            props_str += f' id="{element.get("id")}"'
        
        indent = "  " * depth
        
        # 직접적인 텍스트 내용만 가져오기
        direct_text = ""
        text_nodes = [child for child in element.children if child.name is None]
        if text_nodes:
            direct_text = " ".join([node.strip() for node in text_nodes if node.strip()])
        
        # 자식 요소 처리
        children_code = ""
        for child in element.children:
            if child.name is not None:
                children_code += self.generate_component_code_with_variants(child, depth + 1)
        
        # 특별한 경우 처리
        if 'url' in self.extract_classes(element) and element.string:
            url_value = element.string.strip()
            props_str += f' value="{url_value}"'
            direct_text = ""
        
        # 컴포넌트 생성
        self.required_imports.add(component_name)
        
        if children_code.strip() or direct_text:
            result = f"{indent}<{component_name}{props_str}>\n"
            if direct_text:
                result += f"{indent}  {direct_text}\n"
            result += children_code
            result += f"{indent}</{component_name}>\n"
        else:
            result = f"{indent}<{component_name}{props_str} />\n"
        
        return result
    
    def interactive_config_creation(self, detected_components: List[str]) -> str:
        """대화형으로 YAML 설정 생성"""
        print("🎨 YAML 설정을 대화형으로 생성합니다!")
        print("=" * 40)
        
        # 프로젝트 정보
        project_name = input("프로젝트 이름: ").strip() or "My Project"
        project_desc = input("프로젝트 설명: ").strip() or "shadcn/ui 프로젝트"
        
        # 전체적인 스타일
        print("\n전체적인 스타일을 선택해주세요:")
        print("1. minimal - 깔끔하고 미니멀")
        print("2. corporate - 기업용 안정적")
        print("3. vibrant - 활발하고 역동적")
        
        style_choice = input("선택 (1-3): ").strip()
        style_map = {"1": "minimal", "2": "corporate", "3": "vibrant"}
        overall_style = style_map.get(style_choice, "modern")
        
        # 사전 정의된 설정 기반으로 생성
        base_config = None
        if overall_style in ["minimal", "corporate", "vibrant"]:
            base_config_path = f"shadcn_configs/{overall_style}.yaml"
            if os.path.exists(base_config_path):
                base_config = self.yaml_manager.load_config(base_config_path)
        
        # 새로운 설정 파일 이름
        config_name = project_name.lower().replace(" ", "_")
        
        # 템플릿 생성하고 기본 설정 적용
        template_path = self.yaml_manager.create_template(detected_components, config_name)
        
        print(f"\n✅ 설정 파일 생성 완료: {template_path}")
        print("💡 생성된 파일을 편집하여 세부 설정을 조정할 수 있습니다.")
        
        return config_name

def main():
    """메인 실행 함수"""
    mapper = YamlBasedShadcnMapper()
    
    # HTML 샘플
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
                대화 공유를 위한 링크가 생성되었습니다.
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
      </div>
    </div>
    '''
    
    print("🎯 YAML 기반 HTML to shadcn 변환기")
    print("=" * 50)
    
    # 사용 가능한 설정 목록 표시
    available_configs = mapper.yaml_manager.list_configs()
    print(f"\n📋 사용 가능한 설정: {', '.join(available_configs)}")
    
    print("\n사용할 설정을 선택해주세요:")
    print("1. 기존 설정 사용")
    print("2. 새 설정 생성")
    
    choice = input("선택 (1-2): ").strip()
    
    config_name = None
    if choice == "1" and available_configs:
        print(f"사용 가능한 설정: {', '.join(available_configs)}")
        config_name = input("설정 이름 입력: ").strip()
    elif choice == "2":
        # 컴포넌트 미리 감지
        soup = mapper.parse_html(sample_html)
        root_element = soup.find('div')
        mapper._detect_components(root_element)
        detected = list(mapper.required_imports)
        
        config_name = mapper.interactive_config_creation(detected)
    
    # 변환 실행
    result = mapper.convert_with_yaml_config(sample_html, config_name)
    
    print("\n🎉 변환 완료!")
    print("=" * 50)
    print(result)

if __name__ == "__main__":
    main()
