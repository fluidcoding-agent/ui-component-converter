"""HTML to shadcn/ui Component Mapper.

Tool for analyzing HTML structure and mapping it to shadcn/ui components.
"""

from dataclasses import dataclass

from bs4 import BeautifulSoup, NavigableString, Tag


@dataclass
class ComponentMapping:
    """Data class for storing component mapping information."""

    shadcn_component: str
    props: dict[str, str]
    children: str | None = None
    import_needed: bool = True


class ShadcnMapper:
    """Class for mapping HTML to shadcn/ui components."""

    def __init__(self) -> None:
        self.component_mappings = self._init_component_mappings()
        self.required_imports = set()

    def _init_component_mappings(self) -> dict[str, ComponentMapping]:
        """Define mapping rules for shadcn components."""
        return {
            # Modal/Dialog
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
            # Button
            "basic-btn": ComponentMapping("Button", {}),
            "btn-text-link": ComponentMapping("Button", {"variant": "link"}),
            "icon-only": ComponentMapping(
                "Button", {"variant": "outline", "size": "icon"}
            ),
            # Form/Input
            "copy-box": ComponentMapping("div", {"className": "flex space-x-2"}),
            "url": ComponentMapping(
                "Input", {"readOnly": "true", "className": "flex-1"}
            ),
            # Text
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
        """Parse HTML string."""
        return BeautifulSoup(html_string, "html.parser")

    def extract_classes(self, element: Tag) -> list[str]:
        """Extract class list from element."""
        classes = element.get("class", [])
        if isinstance(classes, str):
            return classes.split()
        return classes

    def map_element_to_shadcn(self, element: Tag) -> ComponentMapping:
        """Maps HTML elements to shadcn components."""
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

    def _handle_text_node(self, element: Tag | NavigableString, depth: int) -> str:
        """Handle text nodes."""
        text = element.strip()
        if text:
            return f"{'  ' * depth}{text}\n"
        return ""

    def _generate_props_string(self, mapping: ComponentMapping, element: Tag) -> str:
        """Generate props string for component."""
        props_str = ""
        for key, value in mapping.props.items():
            if value == "true":
                props_str += f" {key}"
            else:
                props_str += f' {key}="{value}"'

        # Handle additional attributes
        if element.get("id"):
            props_str += f' id="{element.get("id")}"'

        return props_str

    def _get_direct_text(self, element: Tag) -> str:
        """Get direct text content from element."""
        text_nodes = [child for child in element.children if child.name is None]
        if text_nodes:
            return " ".join([node.strip() for node in text_nodes if node.strip()])
        return ""

    def _process_children(self, element: Tag, depth: int) -> str:
        """Process child elements."""
        children_code = ""
        for child in element.children:
            children_code += self.generate_component_code(child, depth + 1)
        return children_code

    def _handle_special_cases(
        self, element: Tag, props_str: str, direct_text: str
    ) -> tuple[str, str]:
        """Handle special component cases."""
        if "url" in self.extract_classes(element) and element.string:
            url_value = element.string.strip()
            props_str += f' value="{url_value}"'
            direct_text = ""  # No text content needed for Input
        return props_str, direct_text

    def generate_component_code(
        self, element: Tag | NavigableString, depth: int = 0
    ) -> str:
        """Convert HTML elements to shadcn component code."""
        # Handle text nodes
        if element.name is None:
            return self._handle_text_node(element, depth)

        mapping = self.map_element_to_shadcn(element)
        component_name = mapping.shadcn_component
        indent = "  " * depth

        # Generate props
        props_str = self._generate_props_string(mapping, element)

        # Get direct text and process children
        direct_text = self._get_direct_text(element)
        children_code = self._process_children(element, depth)

        # Handle special cases
        props_str, direct_text = self._handle_special_cases(
            element, props_str, direct_text
        )

        # Generate component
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
        """Generate necessary import statement."""
        if not self.required_imports:
            return ""

        # Classify shadcn components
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
        """Convert HTML to shadcn components."""
        self.required_imports.clear()
        soup = self.parse_html(html_string)

        # Find the root element (usually the first div)
        root_element = soup.find("div")
        if not root_element:
            return "// No HTML structure found."

        # Generate component code
        component_code = self.generate_component_code(root_element)

        # Generate import statements
        imports = self.generate_imports()

        return f"""{imports}export function ShareLinkModal() {{ # TODO:
  return (
{component_code.rstrip()}
  )
}}"""
