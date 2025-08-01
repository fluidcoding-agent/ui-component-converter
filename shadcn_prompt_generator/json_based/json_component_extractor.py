"""
JSON 기반 Component Variant 선택 시스템

1단계: HTML에서 컴포넌트 추출 → JSON 생성
2단계: 사용자가 JSON에서 variant 선택
3단계: 선택된 설정으로 shadcn 코드 생성
"""

import json
import os
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from html_to_shadcn_mapper import ShadcnMapper

@dataclass
class ComponentOption:
    """컴포넌트 옵션 정보"""
    component_name: str
    detected_classes: List[str]
    available_variants: List[str]
    available_sizes: List[str]
    common_props: List[str]
    selected_variant: Optional[str] = None
    selected_size: Optional[str] = None
    selected_props: Dict[str, Any] = None
    
    def __post_init__(self):
        if self.selected_props is None:
            self.selected_props = {}

class JsonComponentExtractor(ShadcnMapper):
    """HTML에서 컴포넌트를 추출하여 JSON으로 생성하는 클래스"""
    
    def __init__(self):
        super().__init__()
        self.components_db = self._init_full_components_db()
    
    def _init_full_components_db(self) -> Dict[str, Dict]:
        """전체 shadcn 컴포넌트 DB (확장된 버전)"""
        return {
            "Button": {
                "variants": ["default", "destructive", "outline", "secondary", "ghost", "link"],
                "sizes": ["default", "sm", "lg", "icon"],
                "common_props": ["disabled", "asChild", "className", "onClick"],
                "description": "클릭 가능한 버튼 컴포넌트"
            },
            "Dialog": {
                "variants": [],
                "sizes": [],
                "common_props": ["open", "onOpenChange", "modal"],
                "description": "모달 대화상자 컨테이너"
            },
            "DialogContent": {
                "variants": [],
                "sizes": ["sm", "md", "lg", "xl", "2xl", "full"],
                "common_props": ["className", "onEscapeKeyDown", "onPointerDownOutside"],
                "description": "모달 대화상자 내용"
            },
            "DialogHeader": {
                "variants": [],
                "sizes": [],
                "common_props": ["className"],
                "description": "모달 헤더 영역"
            },
            "DialogTitle": {
                "variants": [],
                "sizes": [],
                "common_props": ["className"],
                "description": "모달 제목"
            },
            "DialogClose": {
                "variants": [],
                "sizes": [],
                "common_props": ["asChild", "className"],
                "description": "모달 닫기 버튼"
            },
            "DialogFooter": {
                "variants": [],
                "sizes": [],
                "common_props": ["className"],
                "description": "모달 푸터 영역"
            },
            "Input": {
                "variants": [],
                "sizes": ["default", "sm", "lg"],
                "common_props": ["placeholder", "disabled", "readOnly", "type", "value", "className"],
                "description": "텍스트 입력 필드"
            },
            "Badge": {
                "variants": ["default", "secondary", "destructive", "outline"],
                "sizes": [],
                "common_props": ["className"],
                "description": "작은 라벨이나 상태 표시"
            },
            "Card": {
                "variants": [],
                "sizes": [],
                "common_props": ["className"],
                "description": "카드 형태의 컨테이너"
            },
            "CardHeader": {
                "variants": [],
                "sizes": [],
                "common_props": ["className"],
                "description": "카드 헤더 영역"
            },
            "CardContent": {
                "variants": [],
                "sizes": [],
                "common_props": ["className"],
                "description": "카드 내용 영역"
            },
            "CardFooter": {
                "variants": [],
                "sizes": [],
                "common_props": ["className"],
                "description": "카드 푸터 영역"
            },
            "Alert": {
                "variants": ["default", "destructive"],
                "sizes": [],
                "common_props": ["className"],
                "description": "알림 메시지"
            },
            "Select": {
                "variants": [],
                "sizes": ["default", "sm", "lg"],
                "common_props": ["placeholder", "disabled", "value", "onValueChange"],
                "description": "드롭다운 선택"
            },
            "Checkbox": {
                "variants": [],
                "sizes": ["default", "sm"],
                "common_props": ["checked", "onCheckedChange", "disabled", "className"],
                "description": "체크박스 입력"
            },
            "RadioGroup": {
                "variants": [],
                "sizes": [],
                "common_props": ["value", "onValueChange", "className"],
                "description": "라디오 버튼 그룹"
            }
        }
    
    def extract_components_to_json(self, html_string: str, output_path: str = "detected_components.json") -> str:
        """HTML에서 컴포넌트를 추출하여 JSON 파일로 생성"""
        print("🔍 HTML에서 컴포넌트 분석 중...")
        
        # HTML 파싱 및 컴포넌트 감지
        soup = self.parse_html(html_string)
        root_element = soup.find('div')
        
        if not root_element:
            return "HTML 구조를 찾을 수 없습니다."
        
        # 컴포넌트 감지
        detected_elements = self._analyze_elements(root_element)
        
        # ComponentOption 객체들 생성
        component_options = []
        
        for element_info in detected_elements:
            component_name = element_info["shadcn_component"]
            classes = element_info["classes"]
            
            if component_name in self.components_db:
                db_info = self.components_db[component_name]
                
                option = ComponentOption(
                    component_name=component_name,
                    detected_classes=classes,
                    available_variants=db_info["variants"],
                    available_sizes=db_info["sizes"],
                    common_props=db_info["common_props"],
                    # 기본값 설정
                    selected_variant=db_info["variants"][0] if db_info["variants"] else None,
                    selected_size=db_info["sizes"][0] if db_info["sizes"] else None,
                    selected_props={}
                )
                
                component_options.append(option)
        
        # 중복 제거 (같은 컴포넌트는 하나만)
        unique_components = {}
        for option in component_options:
            if option.component_name not in unique_components:
                unique_components[option.component_name] = option
        
        # JSON 구조 생성
        json_data = {
            "project_info": {
                "name": "Extracted Components",
                "description": "HTML에서 추출된 shadcn/ui 컴포넌트들",
                "extraction_date": "2025-08-01",
                "total_components": len(unique_components)
            },
            "components": {}
        }
        
        # 각 컴포넌트 정보 추가
        for component_name, option in unique_components.items():
            json_data["components"][component_name] = {
                "description": self.components_db[component_name]["description"],
                "detected_classes": option.detected_classes,
                "options": {
                    "variants": {
                        "available": option.available_variants,
                        "selected": option.selected_variant,
                        "description": "컴포넌트 스타일 변형"
                    },
                    "sizes": {
                        "available": option.available_sizes,
                        "selected": option.selected_size,
                        "description": "컴포넌트 크기"
                    },
                    "props": {
                        "available": option.common_props,
                        "selected": option.selected_props,
                        "description": "추가 속성들"
                    }
                },
                "usage_example": self._generate_usage_example(component_name, option)
            }
        
        # JSON 파일로 저장
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 컴포넌트 추출 완료: {output_path}")
        print(f"📊 감지된 컴포넌트: {', '.join(unique_components.keys())}")
        
        return output_path
    
    def _analyze_elements(self, element, results=None) -> List[Dict]:
        """HTML 요소들을 재귀적으로 분석"""
        if results is None:
            results = []
        
        if element.name is None:
            return results
        
        # 현재 요소 분석
        classes = self.extract_classes(element)
        mapping = self.map_element_to_shadcn(element)
        
        element_info = {
            "tag": element.name,
            "classes": classes,
            "shadcn_component": mapping.shadcn_component,
            "original_props": dict(element.attrs) if hasattr(element, 'attrs') else {}
        }
        
        results.append(element_info)
        
        # 자식 요소들 분석
        for child in element.children:
            if child.name is not None:
                self._analyze_elements(child, results)
        
        return results
    
    def _generate_usage_example(self, component_name: str, option: ComponentOption) -> str:
        """컴포넌트 사용 예시 생성"""
        props_str = ""
        
        if option.selected_variant:
            props_str += f'variant="{option.selected_variant}"'
        
        if option.selected_size:
            if props_str:
                props_str += " "
            props_str += f'size="{option.selected_size}"'
        
        if props_str:
            return f"<{component_name} {props_str}>{'{children}'}</{component_name}>"
        else:
            return f"<{component_name}>{'{children}'}</{component_name}>"
    
    def load_user_selections(self, json_path: str) -> Dict[str, ComponentOption]:
        """사용자가 편집한 JSON에서 선택사항 로드"""
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        selections = {}
        
        for component_name, component_data in data.get("components", {}).items():
            options = component_data.get("options", {})
            
            selections[component_name] = ComponentOption(
                component_name=component_name,
                detected_classes=component_data.get("detected_classes", []),
                available_variants=options.get("variants", {}).get("available", []),
                available_sizes=options.get("sizes", {}).get("available", []),
                common_props=options.get("props", {}).get("available", []),
                selected_variant=options.get("variants", {}).get("selected"),
                selected_size=options.get("sizes", {}).get("selected"),
                selected_props=options.get("props", {}).get("selected", {})
            )
        
        return selections

class JsonBasedShadcnMapper(ShadcnMapper):
    """JSON 설정을 사용하는 shadcn 매퍼"""
    
    def __init__(self):
        super().__init__()
        self.extractor = JsonComponentExtractor()
        self.user_selections: Dict[str, ComponentOption] = {}
    
    def convert_with_json_workflow(self, html_string: str, config_json_path: str = None) -> str:
        """JSON 워크플로우를 사용한 변환"""
        
        if config_json_path and os.path.exists(config_json_path):
            # 기존 JSON 설정 사용
            print(f"📝 기존 JSON 설정 로드: {config_json_path}")
            self.user_selections = self.extractor.load_user_selections(config_json_path)
        else:
            # 새로운 JSON 생성
            print("🎨 HTML에서 컴포넌트 추출 중...")
            output_path = self.extractor.extract_components_to_json(html_string)
            
            print(f"\n💡 생성된 JSON 파일을 편집해주세요: {output_path}")
            print("   - 'selected' 필드에서 원하는 variant/size 선택")
            print("   - 'selected_props'에 추가 속성 설정")
            print("\n편집 완료 후 다시 실행해주세요!")
            
            return f"// JSON 설정 파일을 편집한 후 다시 실행해주세요: {output_path}"
        
        # HTML 파싱
        soup = self.parse_html(html_string)
        root_element = soup.find('div')
        
        if not root_element:
            return "// HTML 구조를 찾을 수 없습니다."
        
        # 컴포넌트 코드 생성
        print("🚀 선택된 설정으로 shadcn 코드 생성 중...")
        self.required_imports.clear()
        component_code = self.generate_component_code_with_json_config(root_element)
        
        # import 문 생성
        imports = self.generate_imports()
        
        # 전체 코드 조합
        full_code = f"""{imports}export function GeneratedComponent() {{
  return (
{component_code.rstrip()}
  )
}}"""
        
        return full_code
    
    def generate_component_code_with_json_config(self, element, depth=0) -> str:
        """JSON 설정이 적용된 컴포넌트 코드 생성"""
        if element.name is None:  # 텍스트 노드
            text = element.strip()
            if text:
                return f"{'  ' * depth}{text}\n"
            return ""
        
        mapping = self.map_element_to_shadcn(element)
        component_name = mapping.shadcn_component
        
        # JSON 설정 적용
        if component_name in self.user_selections:
            selection = self.user_selections[component_name]
            
            # variant 적용
            if selection.selected_variant:
                mapping.props["variant"] = selection.selected_variant
            
            # size 적용
            if selection.selected_size:
                mapping.props["size"] = selection.selected_size
            
            # 선택된 props 적용
            for key, value in selection.selected_props.items():
                if value:  # 빈 값이 아닌 경우만
                    mapping.props[key] = value
        
        # Props 문자열 생성
        props_str = ""
        for key, value in mapping.props.items():
            if value == 'true' or value is True:
                props_str += f" {key}"
            elif value == 'false' or value is False:
                continue
            else:
                props_str += f' {key}="{value}"'
        
        # 기존 속성 처리
        if element.get('id'):
            props_str += f' id="{element.get("id")}"'
        
        indent = "  " * depth
        
        # 텍스트 내용 처리
        direct_text = ""
        text_nodes = [child for child in element.children if child.name is None]
        if text_nodes:
            direct_text = " ".join([node.strip() for node in text_nodes if node.strip()])
        
        # 자식 요소 처리
        children_code = ""
        for child in element.children:
            if child.name is not None:
                children_code += self.generate_component_code_with_json_config(child, depth + 1)
        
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

def main():
    """메인 실행 함수"""
    mapper = JsonBasedShadcnMapper()
    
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
              <p class="text">대화 공유를 위한 링크가 생성되었습니다.</p>
              <div class="copy-box">
                <button type="button" class="url">
                  https://assistant.example.com/share/12345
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
    
    print("🎯 JSON 기반 HTML to shadcn 변환기")
    print("=" * 50)
    
    print("\n사용 방법을 선택해주세요:")
    print("1. 새로운 JSON 설정 생성")
    print("2. 기존 JSON 설정 사용")
    
    choice = input("선택 (1-2): ").strip()
    
    if choice == "1":
        result = mapper.convert_with_json_workflow(sample_html)
    else:
        json_path = input("JSON 파일 경로 입력: ").strip() or "detected_components.json"
        result = mapper.convert_with_json_workflow(sample_html, json_path)
    
    print("\n🎉 결과:")
    print("=" * 50)
    print(result)

if __name__ == "__main__":
    main()
