#!/usr/bin/env python3
"""DSDS UI 프롬프트 자동 생성 스크립트

사용법:
python generate_dsds_prompt.py

또는 직접 함수 호출:
from dsds_prompt_generator import generate_dsds_prompt
"""

import json
import os
import sys

from dsds_prompt_generator import generate_dsds_prompt


def generate_from_json_file(json_file_path):
    """JSON 파일에서 데이터를 읽어 프롬프트 생성"""
    try:
        # JSON 파일 읽기
        with open(json_file_path, encoding="utf-8") as f:
            data = json.load(f)

        print(f"📄 JSON 파일을 읽었습니다: {json_file_path}")

        # 필수 필드 확인
        component_name = data.get("component_name", "CustomComponent")
        component_title = data.get("component_title", component_name)
        html_structure = data.get("html_structure", "")
        required_components = data.get("components_input", ["button", "card"])
        component_description = data.get("component_description", "")
        additional_features = data.get("additional_features", [])

        print(f"🏷️  컴포넌트 이름: {component_name}")
        print(f"📝 컴포넌트 제목: {component_title}")
        print(f"🔧 필요한 컴포넌트: {', '.join(required_components)}")

        # 프롬프트 생성
        print("\n⚡ 프롬프트를 생성하고 있습니다...")

        prompt = generate_dsds_prompt(
            component_name=component_name,
            component_title=component_title,
            html_structure=html_structure,
            required_components=required_components,
            component_description=component_description,
            additional_features=additional_features,
        )

        # 파일명 생성 (원본 JSON 파일명 기반)
        base_filename = os.path.splitext(os.path.basename(json_file_path))[0]
        output_filename = f"{base_filename}_prompt.txt"

        # TXT 파일로 저장
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(prompt)

        print(f"✅ 프롬프트가 생성되었습니다: {output_filename}")
        print(f"📊 파일 크기: {len(prompt)} 글자")

        return prompt, output_filename

    except FileNotFoundError:
        print(f"❌ 파일을 찾을 수 없습니다: {json_file_path}")
        return None, None
    except json.JSONDecodeError as e:
        print(f"❌ JSON 파일 형식이 올바르지 않습니다: {e}")
        return None, None
    except Exception as e:
        print(f"❌ 오류가 발생했습니다: {e}")
        return None, None


def interactive_prompt_generator():
    """대화형 프롬프트 생성기"""
    print("=== DSDS UI 프롬프트 자동 생성기 ===\n")

    # 기본 정보 입력
    component_name = input(
        "컴포넌트 이름을 입력하세요 (예: TranslationOptionsModal): "
    ).strip()
    if not component_name:
        component_name = "CustomModal"

    component_title = input("컴포넌트 제목을 입력하세요 (예: 번역 옵션 모달): ").strip()
    if not component_title:
        component_title = f"{component_name} 컴포넌트"

    print("\nHTML 구조를 입력하세요 (여러 줄 입력, 빈 줄 두 번으로 종료):")
    html_lines = []
    empty_line_count = 0
    while True:
        line = input()
        if line.strip() == "":
            empty_line_count += 1
            if empty_line_count >= 2:
                break
        else:
            empty_line_count = 0
            html_lines.append(line)

    html_structure = "\n".join(html_lines)

    # 필요한 컴포넌트 선택
    available_components = [
        "button",
        "card",
        "select",
        "radio-group",
        "label",
        "input",
        "textarea",
        "checkbox",
        "badge",
        "avatar",
        "tabs",
    ]

    print(f"\n사용 가능한 DSDS 컴포넌트: {', '.join(available_components)}")
    components_input = input("필요한 컴포넌트를 쉼표로 구분해서 입력하세요: ").strip()

    if components_input:
        required_components = [comp.strip() for comp in components_input.split(",")]
        # 유효한 컴포넌트만 필터링
        required_components = [
            comp for comp in required_components if comp in available_components
        ]
    else:
        required_components = ["button", "card"]  # 기본값

    # 컴포넌트 설명 (선택사항)
    component_description = input("컴포넌트 설명을 입력하세요 (선택사항): ").strip()

    # 추가 기능 (선택사항)
    additional_features_input = input(
        "추가 기능을 쉼표로 구분해서 입력하세요 (선택사항): "
    ).strip()
    additional_features = []
    if additional_features_input:
        additional_features = [
            feat.strip() for feat in additional_features_input.split(",")
        ]

    # 프롬프트 생성
    print("\n프롬프트를 생성하고 있습니다...")

    prompt = generate_dsds_prompt(
        component_name=component_name,
        component_title=component_title,
        html_structure=html_structure,
        required_components=required_components,
        component_description=component_description,
        additional_features=additional_features,
    )

    # 파일로 저장
    filename = f"dsds_{component_name.lower()}_prompt.py"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(prompt)

    print(f"\n✅ 프롬프트가 생성되었습니다: {filename}")
    print(f"📝 컴포넌트 이름: {component_name}")
    print(f"📝 필요한 컴포넌트: {', '.join(required_components)}")

    return prompt


def quick_generate_examples():
    """빠른 예시 생성"""
    examples = {
        "1": {
            "name": "FileUploadModal",
            "title": "파일 업로드 모달",
            "html": """
            <div class="modal file-upload">
              <div class="modal-header">
                <h1>파일 업로드</h1>
                <button class="close-btn">×</button>
              </div>
              <div class="modal-body">
                <div class="upload-area">
                  <input type="file" multiple>
                  <p>파일을 드래그하거나 클릭하여 선택하세요</p>
                </div>
                <div class="file-list">
                  <div class="file-item">
                    <span class="file-name">document.pdf</span>
                    <button class="remove-btn">삭제</button>
                  </div>
                </div>
              </div>
              <div class="modal-footer">
                <button class="upload-btn">업로드</button>
                <button class="cancel-btn">취소</button>
              </div>
            </div>
            """,
            "components": ["button", "card", "input", "badge"],
            "description": "파일을 업로드하고 관리할 수 있는 모달",
            "features": ["드래그 앤 드롭", "파일 미리보기", "진행률 표시"],
        },
        "2": {
            "name": "UserProfileModal",
            "title": "사용자 프로필 모달",
            "html": """
            <div class="modal profile-modal">
              <div class="modal-header">
                <h1>프로필 편집</h1>
                <button class="close-btn">×</button>
              </div>
              <div class="modal-body">
                <div class="avatar-section">
                  <img src="avatar.jpg" alt="프로필 이미지">
                  <button class="change-avatar">이미지 변경</button>
                </div>
                <form class="profile-form">
                  <div class="form-group">
                    <label>이름</label>
                    <input type="text" value="홍길동">
                  </div>
                  <div class="form-group">
                    <label>이메일</label>
                    <input type="email" value="hong@example.com">
                  </div>
                  <div class="form-group">
                    <label>소개</label>
                    <textarea rows="3">안녕하세요!</textarea>
                  </div>
                  <div class="form-group">
                    <label>알림 설정</label>
                    <input type="checkbox" checked> 이메일 알림 받기
                  </div>
                </form>
              </div>
              <div class="modal-footer">
                <button class="save-btn">저장</button>
                <button class="cancel-btn">취소</button>
              </div>
            </div>
            """,
            "components": [
                "button",
                "card",
                "input",
                "textarea",
                "checkbox",
                "avatar",
                "label",
            ],
            "description": "사용자 프로필 정보를 편집할 수 있는 모달",
            "features": ["이미지 업로드", "실시간 검증", "자동 저장"],
        },
        "3": {
            "name": "SettingsModal",
            "title": "설정 모달",
            "html": """
            <div class="modal settings-modal">
              <div class="modal-header">
                <h1>설정</h1>
                <button class="close-btn">×</button>
              </div>
              <div class="modal-body">
                <div class="tabs">
                  <div class="tab-list">
                    <button class="tab active">일반</button>
                    <button class="tab">알림</button>
                    <button class="tab">보안</button>
                  </div>
                  <div class="tab-content">
                    <div class="tab-panel">
                      <h3>언어 설정</h3>
                      <select>
                        <option>한국어</option>
                        <option>English</option>
                      </select>
                      <h3>테마 설정</h3>
                      <div class="radio-group">
                        <input type="radio" name="theme" value="light" checked>
                        <label>라이트 모드</label>
                        <input type="radio" name="theme" value="dark">
                        <label>다크 모드</label>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
              <div class="modal-footer">
                <button class="save-btn">저장</button>
                <button class="cancel-btn">취소</button>
              </div>
            </div>
            """,
            "components": ["button", "card", "select", "radio-group", "tabs", "label"],
            "description": "애플리케이션 설정을 관리할 수 있는 모달",
            "features": ["탭 네비게이션", "설정 동기화", "테마 변경"],
        },
    }

    print("=== 빠른 예시 생성 ===\n")
    print("사용 가능한 예시:")
    for key, example in examples.items():
        print(f"{key}. {example['title']} - {example['description']}")

    choice = input("\n생성할 예시 번호를 선택하세요 (1-3): ").strip()

    if choice in examples:
        example = examples[choice]
        print(f"\n{example['title']} 프롬프트를 생성하고 있습니다...")

        prompt = generate_dsds_prompt(
            component_name=example["name"],
            component_title=example["title"],
            html_structure=example["html"],
            required_components=example["components"],
            component_description=example["description"],
            additional_features=example["features"],
        )

        filename = f"dsds_{example['name'].lower()}_prompt.py"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(prompt)

        print(f"✅ 프롬프트가 생성되었습니다: {filename}")
        return prompt
    print("❌ 잘못된 선택입니다.")
    return None


def main():
    """메인 함수"""
    # 명령행 인수 처리
    if len(sys.argv) > 1:
        json_file_path = sys.argv[1]
        print("=== JSON 파일에서 프롬프트 생성 ===\n")
        generate_from_json_file(json_file_path)
        return

    print("DSDS UI 프롬프트 생성기에 오신 것을 환영합니다!\n")

    while True:
        print("1. 대화형 프롬프트 생성")
        print("2. 빠른 예시 생성")
        print("3. JSON 파일에서 생성")
        print("4. 종료")

        choice = input("\n선택하세요 (1-4): ").strip()

        if choice == "1":
            interactive_prompt_generator()
        elif choice == "2":
            quick_generate_examples()
        elif choice == "3":
            json_file_path = input("JSON 파일 경로를 입력하세요: ").strip()
            if json_file_path:
                generate_from_json_file(json_file_path)
            else:
                print("❌ 파일 경로가 입력되지 않았습니다.")
        elif choice == "4":
            print("프로그램을 종료합니다.")
            break
        else:
            print("❌ 잘못된 선택입니다. 다시 시도해주세요.")

        print("\n" + "=" * 50 + "\n")


if __name__ == "__main__":
    main()
