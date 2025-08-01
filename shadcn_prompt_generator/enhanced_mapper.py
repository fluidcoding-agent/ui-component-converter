"""
통합된 HTML to shadcn 변환기 (variant 수집 포함)
"""

from html_to_shadcn_mapper import ShadcnMapper
from variant_collector import ShadcnVariantCollector, ComponentVariant
from typing import Dict, List

class EnhancedShadcnMapper(ShadcnMapper):
    """variant 수집 기능이 포함된 shadcn 매퍼"""
    
    def __init__(self):
        super().__init__()
        self.variant_collector = ShadcnVariantCollector()
        self.user_variants: Dict[str, ComponentVariant] = {}
    
    def convert_html_with_variants(self, 
                                 html_string: str, 
                                 collection_method: str = "interactive") -> str:
        """HTML을 variant 설정과 함께 shadcn 컴포넌트로 변환"""
        
        # 1단계: 기본 HTML 파싱 및 컴포넌트 감지
        print("🔍 HTML 구조 분석 중...")
        soup = self.parse_html(html_string)
        root_element = soup.find('div')
        
        if not root_element:
            return "// HTML 구조를 찾을 수 없습니다."
        
        # 필요한 컴포넌트들 미리 감지
        self._detect_components(root_element)
        detected_components = list(self.required_imports)
        
        print(f"✅ 감지된 컴포넌트: {', '.join(detected_components)}")
        
        # 2단계: 사용자로부터 variant 설정 수집
        print("\n🎨 컴포넌트 스타일 설정을 시작합니다...")
        
        if collection_method == "interactive":
            self.user_variants = self.variant_collector.collect_variants_interactive(detected_components)
        elif collection_method == "step_by_step":
            self.user_variants = self.variant_collector.collect_variants_step_by_step(detected_components)
        elif collection_method == "template":
            self.user_variants = self.variant_collector.collect_variants_by_template(detected_components)
        else:
            print("❌ 지원하지 않는 수집 방법입니다. 기본 설정을 사용합니다.")
            self.user_variants = {}
        
        # 3단계: variant가 적용된 컴포넌트 코드 생성
        print("\n🚀 shadcn 컴포넌트 코드 생성 중...")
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
        """컴포넌트 미리 감지 (variant 수집을 위해)"""
        if element.name is None:
            return
        
        mapping = self.map_element_to_shadcn(element)
        self.required_imports.add(mapping.shadcn_component)
        
        for child in element.children:
            if child.name is not None:
                self._detect_components(child)
    
    def generate_component_code_with_variants(self, element, depth=0) -> str:
        """variant가 적용된 컴포넌트 코드 생성"""
        if element.name is None:  # 텍스트 노드
            text = element.strip()
            if text:
                return f"{'  ' * depth}{text}\n"
            return ""
        
        mapping = self.map_element_to_shadcn(element)
        component_name = mapping.shadcn_component
        
        # 사용자 variant 설정 적용
        if component_name in self.user_variants:
            user_variant = self.user_variants[component_name]
            
            # variant 적용
            if user_variant.variant:
                mapping.props["variant"] = user_variant.variant
            
            # size 적용
            if user_variant.size:
                mapping.props["size"] = user_variant.size
            
            # 추가 props 적용
            mapping.props.update(user_variant.additional_props)
        
        # Props 생성
        props_str = ""
        for key, value in mapping.props.items():
            if value == 'true':
                props_str += f" {key}"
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
    
    def save_variants_config(self, output_path: str):
        """현재 variant 설정을 YAML 파일로 저장"""
        import yaml
        
        config = {
            "project_info": {
                "name": "Generated Project",
                "created_at": str(datetime.now()),
                "description": "Auto-generated shadcn variant configuration"
            },
            "components": {}
        }
        
        for component, variant in self.user_variants.items():
            config["components"][component] = {
                "variant": variant.variant,
                "size": variant.size,
                "props": variant.additional_props
            }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            yaml.dump(config, f, default_flow_style=False, allow_unicode=True)
        
        print(f"💾 variant 설정이 저장되었습니다: {output_path}")

def main():
    """메인 실행 함수"""
    enhanced_mapper = EnhancedShadcnMapper()
    
    # 사용자가 제공한 HTML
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
    
    print("🎯 Enhanced HTML to shadcn Converter")
    print("=" * 50)
    
    print("\n수집 방법을 선택해주세요:")
    print("1. interactive - 대화형 설정 (추천)")
    print("2. step_by_step - 단계별 설정")
    print("3. template - 템플릿 선택")
    
    choice = input("선택 (1-3): ").strip()
    method_map = {"1": "interactive", "2": "step_by_step", "3": "template"}
    method = method_map.get(choice, "interactive")
    
    # 변환 실행
    result = enhanced_mapper.convert_html_with_variants(sample_html, method)
    
    print("\n🎉 변환 완료!")
    print("=" * 50)
    print(result)
    
    # 설정 저장 옵션
    save_config = input("\n💾 variant 설정을 저장하시겠습니까? (y/N): ").strip().lower()
    if save_config == 'y':
        enhanced_mapper.save_variants_config("my_shadcn_variants.yaml")

if __name__ == "__main__":
    from datetime import datetime
    main()
