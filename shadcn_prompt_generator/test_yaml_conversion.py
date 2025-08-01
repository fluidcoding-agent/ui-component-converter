"""
YAML 설정을 사용한 실제 변환 테스트
"""

from yaml_based_mapper import YamlBasedShadcnMapper

def test_yaml_conversion():
    """YAML 설정으로 변환 테스트"""
    mapper = YamlBasedShadcnMapper()
    
    html_sample = '''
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
    '''
    
    print("🎯 YAML 설정별 변환 결과 비교")
    print("=" * 60)
    
    configs = ["minimal", "corporate", "vibrant"]
    
    for config in configs:
        print(f"\n🎨 {config.upper()} 스타일 적용:")
        print("-" * 40)
        
        try:
            result = mapper.convert_with_yaml_config(html_sample, config)
            
            # Button 컴포넌트 부분만 추출해서 보여주기
            lines = result.split('\n')
            button_lines = []
            in_button = False
            
            for line in lines:
                if '<Button' in line:
                    in_button = True
                if in_button:
                    button_lines.append(line)
                if in_button and '</Button>' in line:
                    break
            
            if button_lines:
                print("Button 컴포넌트 예시:")
                for line in button_lines[:3]:  # 처음 3줄만
                    print(f"  {line}")
                print("  ...")
            
        except Exception as e:
            print(f"❌ 오류: {e}")
    
    print(f"\n✅ 테스트 완료!")
    print("💡 전체 결과를 보려면 각 설정으로 개별 실행해보세요.")

if __name__ == "__main__":
    test_yaml_conversion()
