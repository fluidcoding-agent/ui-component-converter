"""HTML to shadcn/ui Component Mapper
HTML 구조를 분석하여 shadcn/ui 컴포넌트로 매핑하는 도구
"""

from dataclasses import dataclass

from bs4 import BeautifulSoup


@dataclass
class ComponentMapping:
    """컴포넌트 매핑 정보를 저장하는 데이터 클래스"""

    shadcn_component: str
    props: dict[str, str]
    children: str | None = None
    import_needed: bool = True


class ShadcnMapper:
    """HTML을 shadcn/ui 컴포넌트로 매핑하는 클래스"""

    def __init__(self):
        self.component_mappings = self._init_component_mappings()
        self.required_imports = set()

    def _init_component_mappings(self) -> dict[str, ComponentMapping]:
        """Shadcn 컴포넌트 매핑 규칙 정의"""
        return {
            # Modal/Dialog 관련
            "modal-wrap": ComponentMapping("Dialog", {}),
            "modal-dialog": ComponentMapping(
                "DialogContent", {"className": "sm:max-w-md"}
            ),
            "modal-content": ComponentMapping("div", {"className": "space-y-4"}),
            "modal-header": ComponentMapping("DialogHeader", {}),
            "modal-title": ComponentMapping("DialogTitle", {}),
            "modal-body": ComponentMapping("div", {"className": "space-y-4"}),
            "modal-footer": ComponentMapping("DialogFooter", {}),
            "modal-close": ComponentMapping("DialogClose", {"asChild": "true"}),
            # Button 관련
            "basic-btn": ComponentMapping("Button", {}),
            "btn-text-link": ComponentMapping("Button", {"variant": "link"}),
            "icon-only": ComponentMapping(
                "Button", {"variant": "outline", "size": "icon"}
            ),
            # Form/Input 관련
            "copy-box": ComponentMapping("div", {"className": "flex space-x-2"}),
            "url": ComponentMapping(
                "Input", {"readOnly": "true", "className": "flex-1"}
            ),
            # Text 관련
            "text": ComponentMapping(
                "p", {"className": "text-sm text-muted-foreground"}
            ),
            "warning-text": ComponentMapping(
                "p", {"className": "text-sm text-yellow-600 bg-yellow-50 p-2 rounded"}
            ),
            # Utility
            "a11y-hidden": ComponentMapping("span", {"className": "sr-only"}),
        }

    def parse_html(self, html_string: str) -> BeautifulSoup:
        """Parse HTML string"""
        return BeautifulSoup(html_string, "html.parser")

    def extract_classes(self, element) -> list[str]:
        """Extract class list from element"""
        classes = element.get("class", [])
        if isinstance(classes, str):
            return classes.split()
        return classes

    def map_element_to_shadcn(self, element) -> ComponentMapping:
        """Maps HTML elements to shadcn components"""
        classes = self.extract_classes(element)

        # Check mapping priority based on class names
        for cls in classes:
            if cls in self.component_mappings:
                mapping = self.component_mappings[cls]
                self.required_imports.add(mapping.shadcn_component)
                return mapping

        # Tag-based default mapping
        tag_mappings = {
            "div": ComponentMapping("div", {}),
            "button": ComponentMapping("Button", {}),
            "p": ComponentMapping("p", {}),
            "h4": ComponentMapping("h4", {"className": "text-lg font-semibold"}),
            "span": ComponentMapping("span", {}),
            # div for icons
        }

        tag = element.name
        if tag in tag_mappings:
            return tag_mappings[tag]

        return ComponentMapping("div", {})

    def generate_component_code(self, element, depth=0) -> str:
        """Convert HTML elements to shadcn component code"""
        if element.name is None:
            text = element.strip()
            if text:
                return f"{'  ' * depth}{text}\n"
            return ""

        mapping = self.map_element_to_shadcn(element)
        component_name = mapping.shadcn_component

        # Generate props
        props_str = ""
        for key, value in mapping.props.items():
            if value == "true":
                props_str += f" {key}"
            else:
                props_str += f' {key}="{value}"'

        # Handle additional attributes (id, type, etc.)
        if element.get("id"):
            props_str += f' id="{element.get("id")}"'
        if element.get("type") and element.name == "button":
            pass  # The type is not generally used in Button components

        indent = "  " * depth

        # Get only the direct text content (to prevent duplication)
        direct_text = ""
        text_nodes = [child for child in element.children if child.name is None]
        if text_nodes:
            direct_text = " ".join(
                [node.strip() for node in text_nodes if node.strip()]
            )

        # Process child elements (excluding text nodes)
        children_code = ""
        for child in element.children:
            # Only if it's not a text node
            children_code += self.generate_component_code(child, depth + 1)

        # 특별한 경우 처리
        if "url" in self.extract_classes(element) and element.string:
            # URL 버튼을 Input으로 변환할 때 value 추가
            url_value = element.string.strip()
            props_str += f' value="{url_value}"'
            direct_text = ""  # Input에는 텍스트 내용 불필요

        # 컴포넌트 생성
        if children_code.strip() or direct_text:
            result = f"{indent}<{component_name}{props_str}>\n"
            if direct_text:
                result += f"{indent}  {direct_text}\n"
            result += children_code
            result += f"{indent}</{component_name}>\n"
        else:
            result = f"{indent}<{component_name}{props_str} />\n"

        return result

    def generate_imports(self) -> str:
        """필요한 import 문 생성"""
        if not self.required_imports:
            return ""

        # shadcn 컴포넌트들을 분류
        dialog_components = [
            comp for comp in self.required_imports if comp.startswith("Dialog")
        ]
        button_components = [comp for comp in self.required_imports if comp == "Button"]
        other_components = [
            comp
            for comp in self.required_imports
            if not comp.startswith("Dialog") and comp != "Button"
        ]

        imports = []

        if dialog_components:
            dialog_imports = ", ".join(sorted(dialog_components))
            imports.append(
                f'import {{ {dialog_imports} }} from "@/components/ui/dialog"'
            )

        if button_components:
            imports.append('import { Button } from "@/components/ui/button"')

        if "Input" in other_components:
            imports.append('import { Input } from "@/components/ui/input"')

        return "\n".join(imports) + "\n\n" if imports else ""

    def convert_html_to_shadcn(self, html_string: str) -> str:
        """HTML을 shadcn 컴포넌트로 변환"""
        self.required_imports.clear()
        soup = self.parse_html(html_string)

        # 최상위 요소 찾기 (보통 첫 번째 div)
        root_element = soup.find("div")
        if not root_element:
            return "// HTML 구조를 찾을 수 없습니다."

        # 컴포넌트 코드 생성
        component_code = self.generate_component_code(root_element)

        # import 문 생성
        imports = self.generate_imports()

        # 전체 코드 조합
        full_code = f"""{imports}export function ShareLinkModal() {{
  return (
{component_code.rstrip()}
  )
}}"""

        return full_code


# 사용 예시
if __name__ == "__main__":
    mapper = ShadcnMapper()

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
    """

    result = mapper.convert_html_to_shadcn(sample_html)
    print(result)
