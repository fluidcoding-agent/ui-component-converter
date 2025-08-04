"""shadcn/ui variant 수집을 위한 다양한 방법들

1. 대화형 CLI 방식 (추천)
2. YAML 설정 파일 방식
3. 단계별 프롬프트 방식
4. 템플릿 선택 방식
"""

from dataclasses import dataclass
from enum import Enum

import yaml


class VariantCollectionMethod(Enum):
    INTERACTIVE_CLI = "interactive_cli"
    YAML_CONFIG = "yaml_config"
    STEP_BY_STEP = "step_by_step"
    TEMPLATE_SELECTION = "template_selection"


@dataclass
class ComponentVariant:
    """컴포넌트 variant 정보"""

    component: str
    variant: str | None = None
    size: str | None = None
    additional_props: dict[str, str] = None

    def __post_init__(self):
        if self.additional_props is None:
            self.additional_props = {}


class ShadcnVariantCollector:
    """shadcn variant 수집을 위한 클래스"""

    def __init__(self):
        self.variants_db = self._init_variants_db()

    def _init_variants_db(self) -> dict[str, dict]:
        """Shadcn 컴포넌트별 variant 정보 DB"""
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
                "common_props": ["disabled", "asChild"],
            },
            "Dialog": {
                "variants": [],
                "sizes": [],
                "common_props": ["open", "onOpenChange", "modal"],
            },
            "Input": {
                "variants": [],
                "sizes": ["default", "sm", "lg"],
                "common_props": ["placeholder", "disabled", "readOnly", "type"],
            },
            "Badge": {
                "variants": ["default", "secondary", "destructive", "outline"],
                "sizes": [],
                "common_props": [],
            },
            "Card": {"variants": [], "sizes": [], "common_props": []},
            "Alert": {
                "variants": ["default", "destructive"],
                "sizes": [],
                "common_props": [],
            },
        }

    # 방법 1: 대화형 CLI 방식 (추천) ⭐
    def collect_variants_interactive(
        self, detected_components: list[str]
    ) -> dict[str, ComponentVariant]:
        """대화형으로 variant 수집"""
        print("🎨 shadcn/ui 컴포넌트 스타일링을 설정해주세요!")
        print("=" * 50)

        variants = {}

        for component in detected_components:
            if component not in self.variants_db:
                continue

            print(f"\n🔧 {component} 컴포넌트 설정:")

            # variant 선택
            available_variants = self.variants_db[component]["variants"]
            if available_variants:
                print(f"   사용 가능한 variants: {', '.join(available_variants)}")
                variant = (
                    input("   variant 선택 (기본값: default): ").strip() or "default"
                )
            else:
                variant = None

            # size 선택
            available_sizes = self.variants_db[component]["sizes"]
            if available_sizes:
                print(f"   사용 가능한 sizes: {', '.join(available_sizes)}")
                size = input("   size 선택 (기본값: default): ").strip() or "default"
            else:
                size = None

            # 추가 props
            additional_props = {}
            common_props = self.variants_db[component]["common_props"]
            if common_props:
                print(f"   추가 속성들: {', '.join(common_props)}")
                for prop in common_props:
                    value = input(f"   {prop} 값 (없으면 Enter): ").strip()
                    if value:
                        additional_props[prop] = value

            variants[component] = ComponentVariant(
                component=component,
                variant=variant,
                size=size,
                additional_props=additional_props,
            )

        return variants

    # 방법 2: YAML 설정 파일 방식
    def create_yaml_template(self, detected_components: list[str], output_path: str):
        """YAML 템플릿 파일 생성"""
        template = {
            "project_info": {
                "name": "My Project",
                "description": "shadcn/ui 컴포넌트 설정",
            },
            "components": {},
        }

        for component in detected_components:
            if component in self.variants_db:
                template["components"][component] = {
                    "variant": (
                        self.variants_db[component]["variants"][0]
                        if self.variants_db[component]["variants"]
                        else None
                    ),
                    "size": (
                        self.variants_db[component]["sizes"][0]
                        if self.variants_db[component]["sizes"]
                        else None
                    ),
                    "props": {
                        prop: ""
                        for prop in self.variants_db[component]["common_props"][:3]
                    },  # 상위 3개만
                }

        with open(output_path, "w", encoding="utf-8") as f:
            yaml.dump(template, f, default_flow_style=False, allow_unicode=True)

        print(f"📝 YAML 템플릿이 생성되었습니다: {output_path}")
        print("파일을 편집한 후 load_yaml_config()로 불러오세요.")

    def load_yaml_config(self, yaml_path: str) -> dict[str, ComponentVariant]:
        """YAML 설정 파일 로드"""
        with open(yaml_path, encoding="utf-8") as f:
            config = yaml.safe_load(f)

        variants = {}
        for component, settings in config.get("components", {}).items():
            variants[component] = ComponentVariant(
                component=component,
                variant=settings.get("variant"),
                size=settings.get("size"),
                additional_props=settings.get("props", {}),
            )

        return variants

    # 방법 3: 단계별 프롬프트 방식
    def collect_variants_step_by_step(
        self, detected_components: list[str]
    ) -> dict[str, ComponentVariant]:
        """단계별로 variant 수집"""
        print("🚀 단계별 컴포넌트 설정을 시작합니다!")

        # Step 1: 전체적인 스타일 방향성
        print("\n1️⃣ 전체적인 디자인 방향성을 선택해주세요:")
        print("   a) 미니멀 (outline, ghost 위주)")
        print("   b) 모던 (default, secondary 위주)")
        print("   c) 강조형 (destructive, brand 위주)")
        design_direction = input("선택 (a/b/c): ").strip().lower()

        # Step 2: 크기 선호도
        print("\n2️⃣ 컴포넌트 크기 선호도:")
        print("   a) 작게 (sm)")
        print("   b) 보통 (default)")
        print("   c) 크게 (lg)")
        size_preference = input("선택 (a/b/c): ").strip().lower()

        # Step 3: 각 컴포넌트별 자동 적용
        variants = {}
        size_map = {"a": "sm", "b": "default", "c": "lg"}
        variant_map = {
            "a": {"Button": "outline", "Badge": "outline"},
            "b": {"Button": "default", "Badge": "default"},
            "c": {"Button": "destructive", "Badge": "destructive"},
        }

        default_size = size_map.get(size_preference, "default")

        for component in detected_components:
            if component in self.variants_db:
                variant = variant_map.get(design_direction, {}).get(
                    component, "default"
                )

                variants[component] = ComponentVariant(
                    component=component,
                    variant=(
                        variant
                        if variant in self.variants_db[component]["variants"]
                        else None
                    ),
                    size=(
                        default_size
                        if default_size in self.variants_db[component]["sizes"]
                        else None
                    ),
                )

        return variants

    # 방법 4: 템플릿 선택 방식
    def get_predefined_templates(self) -> dict[str, dict]:
        """사전 정의된 템플릿들"""
        return {
            "minimal": {
                "description": "깔끔하고 미니멀한 디자인",
                "Button": {"variant": "outline", "size": "default"},
                "Badge": {"variant": "outline"},
                "Alert": {"variant": "default"},
            },
            "corporate": {
                "description": "기업용 안정적인 디자인",
                "Button": {"variant": "default", "size": "default"},
                "Badge": {"variant": "secondary"},
                "Alert": {"variant": "default"},
            },
            "vibrant": {
                "description": "활발하고 역동적인 디자인",
                "Button": {"variant": "default", "size": "lg"},
                "Badge": {"variant": "default"},
                "Alert": {"variant": "destructive"},
            },
        }

    def collect_variants_by_template(
        self, detected_components: list[str]
    ) -> dict[str, ComponentVariant]:
        """템플릿 선택으로 variant 수집"""
        templates = self.get_predefined_templates()

        print("🎨 사전 정의된 디자인 템플릿을 선택해주세요:")
        for i, (name, info) in enumerate(templates.items(), 1):
            print(f"   {i}. {name}: {info['description']}")

        choice = input("선택 (1-3): ").strip()
        template_names = list(templates.keys())

        if choice.isdigit() and 1 <= int(choice) <= len(template_names):
            selected_template = templates[template_names[int(choice) - 1]]

            variants = {}
            for component in detected_components:
                if component in selected_template:
                    settings = selected_template[component]
                    variants[component] = ComponentVariant(
                        component=component,
                        variant=settings.get("variant"),
                        size=settings.get("size"),
                        additional_props=settings.get("props", {}),
                    )

            return variants

        return {}


# 사용 예시 함수들
def demonstrate_methods():
    collector = ShadcnVariantCollector()
    detected_components = ["Button", "Dialog", "Input", "Badge"]

    print("🎯 shadcn variant 수집 방법 데모")
    print("=" * 40)

    # 방법 선택
    print("\n어떤 방법을 사용하시겠습니까?")
    print("1. 대화형 CLI (추천)")
    print("2. YAML 설정 파일")
    print("3. 단계별 프롬프트")
    print("4. 템플릿 선택")

    choice = input("선택 (1-4): ").strip()

    if choice == "1":
        variants = collector.collect_variants_interactive(detected_components)
    elif choice == "2":
        collector.create_yaml_template(detected_components, "shadcn_variants.yaml")
        print("YAML 파일을 편집하고 다시 실행해주세요.")
        return
    elif choice == "3":
        variants = collector.collect_variants_step_by_step(detected_components)
    elif choice == "4":
        variants = collector.collect_variants_by_template(detected_components)
    else:
        print("잘못된 선택입니다.")
        return

    # 결과 출력
    print("\n✅ 수집된 variant 설정:")
    for component, variant in variants.items():
        print(f"   {component}:")
        if variant.variant:
            print(f"     variant: {variant.variant}")
        if variant.size:
            print(f"     size: {variant.size}")
        if variant.additional_props:
            print(f"     props: {variant.additional_props}")


if __name__ == "__main__":
    demonstrate_methods()
