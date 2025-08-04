"""JSON 생성 테스트"""

from json_component_extractor import JsonComponentExtractor


def test_json_generation():
    extractor = JsonComponentExtractor()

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
    """

    output_path = extractor.extract_components_to_json(
        sample_html, "example_components.json"
    )
    print(f"JSON 파일 생성 완료: {output_path}")


if __name__ == "__main__":
    test_json_generation()
