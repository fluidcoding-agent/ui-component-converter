"""YAML 기반 shadcn variant 설정 시스템"""

from dataclasses import dataclass
from pathlib import Path

import yaml


@dataclass
class ShadcnVariantConfig:
    """shadcn variant 설정을 위한 데이터 클래스"""

    variant: str | None = None
    size: str | None = None
    props: dict[str, str] = None

    def __post_init__(self):
        if self.props is None:
            self.props = {}


class YamlVariantManager:
    """YAML 기반 variant 관리 클래스"""

    def __init__(self, config_dir: str = "shadcn_configs"):
        self.config_dir = Path(config_dir)
        self.config_dir.mkdir(exist_ok=True)
        self.variants_db = self._init_variants_db()

    def _init_variants_db(self) -> dict[str, dict]:
        """Shadcn 컴포넌트별 사용 가능한 variant 정보"""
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
                "common_props": ["disabled", "asChild", "className"],
            },
            "Dialog": {
                "variants": [],
                "sizes": [],
                "common_props": ["open", "onOpenChange", "modal"],
            },
            "DialogContent": {
                "variants": [],
                "sizes": ["sm", "md", "lg", "xl", "2xl", "full"],
                "common_props": ["className"],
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
                ],
            },
            "Badge": {
                "variants": ["default", "secondary", "destructive", "outline"],
                "sizes": [],
                "common_props": ["className"],
            },
            "Card": {"variants": [], "sizes": [], "common_props": ["className"]},
            "Alert": {
                "variants": ["default", "destructive"],
                "sizes": [],
                "common_props": ["className"],
            },
        }

    def create_template(
        self, detected_components: list[str], template_name: str = "default"
    ) -> str:
        """감지된 컴포넌트를 기반으로 YAML 템플릿 생성"""
        template = {
            "project": {
                "name": "My Shadcn Project",
                "description": "Auto-generated shadcn/ui configuration",
                "version": "1.0.0",
                "created_at": "2025-07-31",
            },
            "theme": {
                "overall_style": "modern",  # minimal, modern, vibrant
                "preferred_size": "default",  # sm, default, lg
                "use_icons": True,
                "brand_color": "default",
            },
            "components": {},
        }

        # 각 컴포넌트별 설정 추가
        for component in detected_components:
            if component in self.variants_db:
                db_info = self.variants_db[component]

                # 기본값 설정
                component_config = {
                    "enabled": True,
                    "description": f"{component} 컴포넌트 설정",
                }

                # variant가 있는 경우만 추가
                if db_info["variants"]:
                    component_config["variant"] = db_info["variants"][0]
                    component_config["available_variants"] = db_info["variants"]

                # size가 있는 경우만 추가
                if db_info["sizes"]:
                    component_config["size"] = db_info["sizes"][0]
                    component_config["available_sizes"] = db_info["sizes"]

                # 공통 props 추가
                if db_info["common_props"]:
                    component_config["props"] = {}
                    for prop in db_info["common_props"][:3]:  # 상위 3개만
                        if prop == "className":
                            component_config["props"][prop] = ""
                        elif prop == "disabled":
                            component_config["props"][prop] = False
                        elif prop in ["placeholder", "value"]:
                            component_config["props"][prop] = ""
                        else:
                            component_config["props"][prop] = ""

                    component_config["available_props"] = db_info["common_props"]

                template["components"][component] = component_config

        # YAML 파일로 저장
        config_path = self.config_dir / f"{template_name}.yaml"
        with open(config_path, "w", encoding="utf-8") as f:
            yaml.dump(
                template, f, default_flow_style=False, allow_unicode=True, indent=2
            )

        return str(config_path)

    def load_config(self, config_path: str) -> dict[str, ShadcnVariantConfig]:
        """YAML 설정 파일 로드"""
        with open(config_path, encoding="utf-8") as f:
            config = yaml.safe_load(f)

        variants = {}
        components = config.get("components", {})

        for component_name, component_config in components.items():
            if not component_config.get("enabled", True):
                continue

            variants[component_name] = ShadcnVariantConfig(
                variant=component_config.get("variant"),
                size=component_config.get("size"),
                props=component_config.get("props", {}),
            )

        return variants

    def validate_config(self, config_path: str) -> list[str]:
        """YAML 설정 파일 검증"""
        errors = []

        try:
            with open(config_path, encoding="utf-8") as f:
                config = yaml.safe_load(f)
        except yaml.YAMLError as e:
            return [f"YAML 파싱 오류: {e}"]
        except FileNotFoundError:
            return [f"파일을 찾을 수 없습니다: {config_path}"]

        # 필수 섹션 확인
        if "components" not in config:
            errors.append("'components' 섹션이 필요합니다.")

        # 컴포넌트별 검증
        for component_name, component_config in config.get("components", {}).items():
            if component_name not in self.variants_db:
                errors.append(f"지원하지 않는 컴포넌트: {component_name}")
                continue

            db_info = self.variants_db[component_name]

            # variant 검증
            variant = component_config.get("variant")
            if variant and variant not in db_info["variants"]:
                errors.append(
                    f"{component_name}: 지원하지 않는 variant '{variant}'. 가능한 값: {db_info['variants']}"
                )

            # size 검증
            size = component_config.get("size")
            if size and size not in db_info["sizes"]:
                errors.append(
                    f"{component_name}: 지원하지 않는 size '{size}'. 가능한 값: {db_info['sizes']}"
                )

        return errors

    def list_configs(self) -> list[str]:
        """저장된 설정 파일 목록 반환"""
        yaml_files = list(self.config_dir.glob("*.yaml"))
        return [f.stem for f in yaml_files]

    def create_preset_configs(self):
        """사전 정의된 설정 파일들 생성"""
        presets = {
            "minimal": {
                "project": {
                    "name": "Minimal Design",
                    "description": "깔끔하고 미니멀한 디자인",
                },
                "theme": {"overall_style": "minimal", "preferred_size": "sm"},
                "components": {
                    "Button": {
                        "variant": "outline",
                        "size": "sm",
                        "props": {"className": ""},
                    },
                    "Badge": {"variant": "outline", "props": {"className": ""}},
                    "Input": {"size": "sm", "props": {"className": ""}},
                    "Dialog": {"props": {"className": ""}},
                    "DialogContent": {
                        "size": "sm",
                        "props": {"className": "sm:max-w-md"},
                    },
                },
            },
            "corporate": {
                "project": {
                    "name": "Corporate Design",
                    "description": "기업용 안정적인 디자인",
                },
                "theme": {"overall_style": "modern", "preferred_size": "default"},
                "components": {
                    "Button": {
                        "variant": "default",
                        "size": "default",
                        "props": {"className": ""},
                    },
                    "Badge": {"variant": "secondary", "props": {"className": ""}},
                    "Input": {"size": "default", "props": {"className": ""}},
                    "Dialog": {"props": {"className": ""}},
                    "DialogContent": {
                        "size": "md",
                        "props": {"className": "sm:max-w-lg"},
                    },
                },
            },
            "vibrant": {
                "project": {
                    "name": "Vibrant Design",
                    "description": "활발하고 역동적인 디자인",
                },
                "theme": {"overall_style": "vibrant", "preferred_size": "lg"},
                "components": {
                    "Button": {
                        "variant": "default",
                        "size": "lg",
                        "props": {"className": "font-semibold"},
                    },
                    "Badge": {
                        "variant": "default",
                        "props": {"className": "font-medium"},
                    },
                    "Input": {"size": "lg", "props": {"className": ""}},
                    "Dialog": {"props": {"className": ""}},
                    "DialogContent": {
                        "size": "lg",
                        "props": {"className": "sm:max-w-xl"},
                    },
                },
            },
        }

        for preset_name, preset_config in presets.items():
            config_path = self.config_dir / f"{preset_name}.yaml"
            with open(config_path, "w", encoding="utf-8") as f:
                yaml.dump(
                    preset_config,
                    f,
                    default_flow_style=False,
                    allow_unicode=True,
                    indent=2,
                )

        print(
            f"✅ 사전 정의된 설정 파일들이 생성되었습니다: {', '.join(presets.keys())}"
        )


# 사용 예시
def demo_yaml_usage():
    """YAML 사용법 데모"""
    manager = YamlVariantManager()

    print("🎯 YAML 기반 shadcn variant 설정 시스템")
    print("=" * 50)

    # 1단계: 사전 정의된 설정 생성
    print("\n1️⃣ 사전 정의된 설정 파일 생성...")
    manager.create_preset_configs()

    # 2단계: 감지된 컴포넌트로 템플릿 생성
    detected_components = ["Button", "Dialog", "DialogContent", "Input", "Badge"]
    print(f"\n2️⃣ 감지된 컴포넌트: {', '.join(detected_components)}")

    template_path = manager.create_template(detected_components, "my_project")
    print(f"✅ 템플릿 생성 완료: {template_path}")

    # 3단계: 설정 파일 목록 확인
    print(f"\n3️⃣ 사용 가능한 설정 파일: {', '.join(manager.list_configs())}")

    # 4단계: 설정 로드 및 검증
    config_path = "shadcn_configs/minimal.yaml"
    errors = manager.validate_config(config_path)

    if errors:
        print(f"❌ 검증 오류: {errors}")
    else:
        print("✅ 설정 파일 검증 통과")
        variants = manager.load_config(config_path)

        print("\n📋 로드된 variant 설정:")
        for component, config in variants.items():
            print(f"   {component}:")
            if config.variant:
                print(f"     variant: {config.variant}")
            if config.size:
                print(f"     size: {config.size}")
            if config.props:
                print(f"     props: {config.props}")


if __name__ == "__main__":
    demo_yaml_usage()
