"""HTML to shadcn/ui 변환기 사용 예시"""

from shadcn_prompt_generator.html_to_shadcn_mapper import ShadcnMapper


def main():
    mapper = ShadcnMapper()

    # 사용자가 제공한 HTML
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
                대화 공유를 위한 링크가 생성되었습니다. <br />
                공유한 링크는
                <button type="button" class="btn-text-link">설정</button>
                에서 관리 가능하며, 1년 간 유효합니다.
              </p>

              <p class="warning-text">
                ※ 공유된 정보 내용으로 인해 보안 이슈 발생 가능성 있으니 다시 한
                번 확인해주세요.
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
        <div id="note" class="note-layer-wrap" style="display: none"></div>
      </div>
    </div>
    """

    print("🚀 HTML to shadcn/ui 변환 결과:")
    print("=" * 60)

    result = mapper.convert_html_to_shadcn(sample_html)
    print(result)

    print("\n" + "=" * 60)
    print("✅ 변환 완료!")
    print("\n📋 변환된 컴포넌트들:")
    for component in sorted(mapper.required_imports):
        print(f"  - {component}")


if __name__ == "__main__":
    main()
