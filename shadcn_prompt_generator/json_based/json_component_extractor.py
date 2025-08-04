"""JSON 기반 Component Variant 선택 시스템

1단계: HTML에서 컴포넌트 추출 → JSON 생성
2단계: 사용자가 JSON에서 variant 선택
3단계: 선택된 설정으로 shadcn 코드 생성
"""

from dataclasses import dataclass
import json
import os
from pathlib import Path
import sys
from typing import Any

# Add project root to sys.path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from input_text.share_link_create_html import INPUT
from shadcn_prompt_generator.html_to_shadcn_mapper import ShadcnMapper


@dataclass
class ComponentOption:
    component_name: str
    detected_classes: list[str]
    available_variants: list[str]
    available_sizes: list[str]
    common_props: list[str]
    selected_variant: str | None = None
    selected_size: str | None = None
    selected_props: dict[str, Any] = None

    def __post_init__(self):
        if self.selected_props is None:
            self.selected_props = {}


class JsonComponentExtractor(ShadcnMapper):
    """HTML에서 컴포넌트를 추출하여 JSON으로 생성하는 클래스"""

    def __init__(self):
        super().__init__()
        self.components_db = self._init_full_components_db()

    def _init_full_components_db(self) -> dict[str, dict]:
        """전체 shadcn 컴포넌트 DB (확장된 버전)"""
        return {
            "Button": {
                "variants": [
                    "default",
                    "destructive",
                    "outline",
                    "secondary",
                    "ghost",
                    "link",
                ],
                "sizes": ["default", "sm", "lg", "icon"],
                "common_props": ["disabled", "asChild", "className", "onClick"],
                "description": "클릭 가능한 버튼 컴포넌트",
            },
            "Dialog": {
                "variants": [],
                "sizes": [],
                "common_props": ["open", "onOpenChange", "modal"],
                "description": "모달 대화상자 컨테이너",
            },
            "DialogContent": {
                "variants": [],
                "sizes": ["sm", "md", "lg", "xl", "2xl", "full"],
                "common_props": [
                    "className",
                    "onEscapeKeyDown",
                    "onPointerDownOutside",
                ],
                "description": "모달 대화상자 내용",
            },
            "DialogHeader": {
                "variants": [],
                "sizes": [],
                "common_props": ["className"],
                "description": "모달 헤더 영역",
            },
            "DialogTitle": {
                "variants": [],
                "sizes": [],
                "common_props": ["className"],
                "description": "모달 제목",
            },
            "DialogClose": {
                "variants": [],
                "sizes": [],
                "common_props": ["asChild", "className"],
                "description": "모달 닫기 버튼",
            },
            "DialogFooter": {
                "variants": [],
                "sizes": [],
                "common_props": ["className"],
                "description": "모달 푸터 영역",
            },
            "Input": {
                "variants": [],
                "sizes": ["default", "sm", "lg"],
                "common_props": [
                    "placeholder",
                    "disabled",
                    "readOnly",
                    "type",
                    "value",
                    "className",
                ],
                "description": "텍스트 입력 필드",
            },
            "Badge": {
                "variants": ["default", "secondary", "destructive", "outline"],
                "sizes": [],
                "common_props": ["className"],
                "description": "작은 라벨이나 상태 표시",
            },
            "Card": {
                "variants": [],
                "sizes": [],
                "common_props": ["className"],
                "description": "카드 형태의 컨테이너",
            },
            "CardHeader": {
                "variants": [],
                "sizes": [],
                "common_props": ["className"],
                "description": "카드 헤더 영역",
            },
            "CardContent": {
                "variants": [],
                "sizes": [],
                "common_props": ["className"],
                "description": "카드 내용 영역",
            },
            "CardFooter": {
                "variants": [],
                "sizes": [],
                "common_props": ["className"],
                "description": "카드 푸터 영역",
            },
            "Alert": {
                "variants": ["default", "destructive"],
                "sizes": [],
                "common_props": ["className"],
                "description": "알림 메시지",
            },
            "Select": {
                "variants": [],
                "sizes": ["default", "sm", "lg"],
                "common_props": ["placeholder", "disabled", "value", "onValueChange"],
                "description": "드롭다운 선택",
            },
            "Checkbox": {
                "variants": [],
                "sizes": ["default", "sm"],
                "common_props": ["checked", "onCheckedChange", "disabled", "className"],
                "description": "체크박스 입력",
            },
            "RadioGroup": {
                "variants": [],
                "sizes": [],
                "common_props": ["value", "onValueChange", "className"],
                "description": "라디오 버튼 그룹",
            },
        }

    def extract_components_to_json(
        self, html_string: str, output_path: str = "detected_components.json"
    ) -> str:
        """Extract components from HTML and generate a JSON file"""
        soup = self.parse_html(html_string)
        root_element = soup.find("div")

        if not root_element:
            return "HTML structure not found."

        detected_elements = self._analyze_elements(root_element)

        # Create ComponentOption objects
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
                    selected_variant=(
                        db_info["variants"][0] if db_info["variants"] else None
                    ),
                    selected_size=db_info["sizes"][0] if db_info["sizes"] else None,
                    selected_props={},
                )
                component_options.append(option)

        # Remove duplicates (only one of the same component)
        unique_components = {}
        for option in component_options:
            if option.component_name not in unique_components:
                unique_components[option.component_name] = option

        json_data = {
            "project_info": {
                "name": "Extracted Components",
                "description": "shadcn/ui components extracted from HTML",
                "total_components": len(unique_components),
            },
            "components": {},
        }

        for component_name, option in unique_components.items():
            json_data["components"][component_name] = {
                "description": self.components_db[component_name]["description"],
                "detected_classes": option.detected_classes,
                "options": {
                    "variants": {
                        "available": option.available_variants,
                        "selected": option.selected_variant,
                        "description": "Component style variant",
                    },
                    "sizes": {
                        "available": option.available_sizes,
                        "selected": option.selected_size,
                        "description": "Component size",
                    },
                    "props": {
                        "available": option.common_props,
                        "selected": option.selected_props,
                        "description": "Additional properties",
                    },
                },
                "usage_example": self._generate_usage_example(component_name, option),
            }

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(json_data, f, ensure_ascii=False, indent=2)

        print(f"Component extraction complete: {output_path}")
        print(f"Detected components: {', '.join(unique_components.keys())}")

        return output_path

    def _analyze_elements(self, element, results=None) -> list[dict]:
        """Recursively analyze HTML elements"""
        if results is None:
            results = []

        if element.name is None:
            return results

        classes = self.extract_classes(element)
        mapping = self.map_element_to_shadcn(element)

        element_info = {
            "tag": element.name,
            "classes": classes,
            "shadcn_component": mapping.shadcn_component,
            "original_props": dict(element.attrs) if hasattr(element, "attrs") else {},
        }

        results.append(element_info)

        # Analyze child elements
        for child in element.children:
            if child.name is not None:
                self._analyze_elements(child, results)

        return results

    def _generate_usage_example(
        self, component_name: str, option: ComponentOption
    ) -> str:
        """Generate component usage example"""
        props_str = ""

        if option.selected_variant:
            props_str += f'variant="{option.selected_variant}"'

        if option.selected_size:
            if props_str:
                props_str += " "
            props_str += f'size="{option.selected_size}"'

        if props_str:
            return f"<{component_name} {props_str}>{'{children}'}</{component_name}>"
        return f"<{component_name}>{'{children}'}</{component_name}>"

    def load_user_selections(self, json_path: str) -> dict[str, ComponentOption]:
        """Load selections from user-edited JSON"""
        with open(json_path, encoding="utf-8") as f:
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
                selected_props=options.get("props", {}).get("selected", {}),
            )

        return selections


class JsonBasedShadcnMapper(ShadcnMapper):
    """A shadcn mapper that utilizes JSON configuration"""

    def __init__(self):
        super().__init__()
        self.extractor = JsonComponentExtractor()
        self.user_selections: dict[str, ComponentOption] = {}

    def convert_with_json_workflow(
        self, html_string: str, config_json_path: str = None
    ) -> str:
        """Conversion using JSON workflow"""
        if config_json_path and os.path.exists(config_json_path):
            # Use existing JSON configuration
            print(f"Loading existing JSON configuration: {config_json_path}")
            self.user_selections = self.extractor.load_user_selections(config_json_path)
        else:
            print("Extracting components from HTML...")
            output_path = self.extractor.extract_components_to_json(html_string)

            print(f"\n💡 Please edit the generated JSON file: {output_path}")
            print("   - Select the desired variant/size in the 'selected' field")
            print("   - Set additional properties in 'selected_props'")
            print("\nPlease run the program again after editing!")

            return f"// Please edit the JSON configuration file and run the program again: {output_path}"

        # HTML parsing
        soup = self.parse_html(html_string)
        root_element = soup.find("div")

        if not root_element:
            return "// HTML structure not found."

        # Generate component code
        print("Generating shadcn code with selected settings...")
        self.required_imports.clear()
        component_code = self.generate_component_code_with_json_config(root_element)

        # Generate import statements
        imports = self.generate_imports()

        full_code = f"""{imports}export function GeneratedComponent() {{
            return (
            {component_code.rstrip()}
            )
            }}"""

        return full_code

    def generate_component_code_with_json_config(self, element, depth=0) -> str:
        """Generate component code with applied JSON configuration"""
        if element.name is None:
            text = element.strip()
            if text:
                return f"{'  ' * depth}{text}\n"
            return ""

        mapping = self.map_element_to_shadcn(element)
        component_name = mapping.shadcn_component

        # Apply JSON settings
        if component_name in self.user_selections:
            selection = self.user_selections[component_name]

            # Apply variant
            if selection.selected_variant:
                mapping.props["variant"] = selection.selected_variant

            # Apply size
            if selection.selected_size:
                mapping.props["size"] = selection.selected_size

            # Apply selected props
            for key, value in selection.selected_props.items():
                # only if the value is not empty
                mapping.props[key] = value

        # Generate props string
        props_str = ""
        for key, value in mapping.props.items():
            if value == "true" or value is True:
                props_str += f" {key}"
            elif value == "false" or value is False:
                continue
            else:
                props_str += f' {key}="{value}"'

        # Process existing attributes
        if element.get("id"):
            props_str += f' id="{element.get("id")}"'

        indent = "  " * depth

        # Process text content
        direct_text = ""
        text_nodes = [child for child in element.children if child.name is None]
        if text_nodes:
            direct_text = " ".join(
                [node.strip() for node in text_nodes if node.strip()]
            )

        # Process child elements
        children_code = ""
        for child in element.children:
            if child.name is not None:
                children_code += self.generate_component_code_with_json_config(
                    child, depth + 1
                )

        # Handle special cases
        if "url" in self.extract_classes(element) and element.string:
            url_value = element.string.strip()
            props_str += f' value="{url_value}"'
            direct_text = ""

        # Generate component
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
    mapper = JsonBasedShadcnMapper()

    result = mapper.convert_with_json_workflow(INPUT)
    print(result)


if __name__ == "__main__":
    main()
