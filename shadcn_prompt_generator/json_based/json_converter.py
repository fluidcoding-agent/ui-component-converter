"""JSON 기반 HTML to shadcn/ui 변환기.

JSON 워크플로우 전용 실행기:
1. HTML에서 컴포넌트 추출 → JSON 생성
2. 사용자가 JSON 편집 → variant 선택
3. 편집된 JSON → shadcn 코드 생성
"""

import argparse
from pathlib import Path
import sys

# Add project root to sys.path to access all modules
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

# Now we can import both local and external modules
from input_text.share_link_create_html import INPUT  # noqa: E402
from shadcn_prompt_generator.json_based.json_component_extractor import (  # noqa: E402
    JsonBasedShadcnMapper,
    JsonComponentExtractor,
)


class JsonConverterApp:
    """JSON-based conversion dedicated application."""

    def __init__(self) -> None:
        self.json_mapper = JsonBasedShadcnMapper()
        self.json_extractor = JsonComponentExtractor()

    def extract_components(
        self, html_string: str, filename: str = "extracted_components.json"
    ) -> str:
        """Extract components from HTML and generate JSON."""
        return self.json_extractor.extract_components_to_json(html_string, filename)

    def convert_with_json(
        self, html_string: str, json_path: str = "extracted_components.json"
    ) -> str | None:
        """Convert with existing JSON configuration."""
        if not Path.exists(json_path):
            print(f"File not found: {json_path}")
            return None

        print(f"Using configuration: {json_path}")
        try:
            result = self.json_mapper.convert_with_json_workflow(html_string, json_path)
        except (FileNotFoundError, OSError) as e:
            print(f"File system error during conversion: {e}")
            return None
        except (ValueError, KeyError) as e:
            print(f"Configuration error during conversion: {e}")
            return None
        except ImportError as e:
            print(f"Module import error during conversion: {e}")
            return None
        else:
            return result


def main() -> None:
    parser = argparse.ArgumentParser(
        description="JSON-based HTML to component converter"
    )
    parser.add_argument("--input", default=INPUT, help="HTML input string to convert")

    args = parser.parse_args()
    input_html = args.input

    app = JsonConverterApp()
    app.extract_components(input_html)
    result = app.convert_with_json(input_html)
    print("=" * 50)
    print("\n Json conversion result:")
    print(result)

    tsx_filename = "GeneratedComponent.tsx"
    with Path.open(tsx_filename, "w", encoding="utf-8") as f:
        f.write(result)


if __name__ == "__main__":
    main()
