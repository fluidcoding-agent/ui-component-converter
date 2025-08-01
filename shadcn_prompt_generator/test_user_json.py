"""
사용자 편집 JSON으로 변환 테스트
"""

from json_component_extractor import JsonBasedShadcnMapper

def test_user_customized_conversion():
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
    
    print("🎯 사용자 편집 JSON으로 변환 테스트")
    print("=" * 50)
    
    # 사용자가 편집한 JSON 설정 사용
    result = mapper.convert_with_json_workflow(sample_html, "user_customized_components.json")
    
    print(result)

if __name__ == "__main__":
    test_user_customized_conversion()
