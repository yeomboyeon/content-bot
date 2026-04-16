import streamlit as st
import time

# 웹사이트 기본 설정
st.set_page_config(page_title="Seboyeon 콘텐츠 마스터", page_icon="🎬")

# --- 스타일 설정 ---
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #ff4b4b; color: white; }
    </style>
    """, unsafe_allow_html=True)

st.title("🎬 국뽕 감동 콘텐츠 자동 생성기")
st.caption("50대 타겟 | 15,000자 대본 | 8챕터 구조 | 썸네일 전략")

# --- 로직 시작 ---
if 'step' not in st.session_state:
    st.session_state.step = 1

# [1단계] 주제 입력
if st.session_state.step == 1:
    topic = st.text_area("콘텐츠의 주제나 원문 스크립트를 입력해주세요.", height=200, placeholder="예: 사우디 사막 건설 현장에서 한국인들이 보여준 기적")
    if st.button("전략 시놉시스 3종 생성하기"):
        with st.spinner("AI가 시장 분석을 통해 가장 인기 있을 시놉시스를 구성 중입니다..."):
            time.sleep(2) # 실제 AI 연동 시 호출부
            st.session_state.synopses = [
                f"1️⃣ [역전승] 선진국도 포기한 프로젝트, 한국 엔지니어가 72시간 만에 끝낸 비결",
                f"2️⃣ [국격] 사우디 왕세자가 직접 한국 기업을 지목한 충격적인 이유",
                f"3️⃣ [감동] 50년 전 사막의 약속을 지키러 온 한국인들에게 현지인이 보낸 찬사"
            ]
            st.session_state.step = 2
            st.rerun()

# [2단계] 시놉시스 선택
elif st.session_state.step == 2:
    st.success("시놉시스가 생성되었습니다. 가장 마음에 드는 방향을 선택하세요.")
    choice = st.radio("시놉시스 선택", st.session_state.synopses)
    if st.button("이 시놉시스로 전체 대본 생성 (15,000자)"):
        st.session_state.selected_synopsis = choice
        st.session_state.step = 3
        st.rerun()

# [3단계] 최종 대본 생성 (자동화 실행)
elif st.session_state.step == 3:
    st.info(f"선택된 시놉시스: {st.session_state.selected_synopsis}")
    
    # 1. 도입부
    st.subheader("📺 도입부 (30-40초 후킹)")
    with st.expander("도입부 보기 (펼치기)", expanded=True):
        st.write("**(충격적인 선언으로 시작)**")
        st.write("미국이 동맹국을 이렇게 대한다고요? 사우디 왕세자의 분노가 백악관을 뒤흔들었습니다...")
        st.write("🚨 **필수 멘트:** 그 전에 잠깐 구독과 좋아요는 더 좋은 영상을 만드는 큰 힘이 됩니다.")

    # 2. 본문 8챕터 (순차 생성 애니메이션)
    st.subheader("📝 본문 대본 (8챕터 / 약 15,000자)")
    for i in range(1, 9):
        with st.status(f"챕터 {i} 작성 중... (1,500자 확보)", expanded=False):
            time.sleep(1) # 실제 AI가 글을 쓰는 시간
            st.write(f"**안녕하세요, 저는 주인공입니다.** (챕터 {i}의 상세한 분석과 갈등 내용이 여기에 들어갑니다...)")
    
    # 3. 마무리 멘트
    st.success("전체 대본 작성이 완료되었습니다!")
    st.text_area("마무리 멘트", "앞으로도 전 세계에 울려 퍼지는 대한민국의 위대한 이야기... (댓글 유도 멘트 포함)", height=100)

    # 4. 썸네일 전략
    st.subheader("🖼️ 썸네일 구성 전략")
    st.code("""
    - 인기 영상 5개 분석 결과: 50% 유사성 유지
    - 썸네일 카피: "이건 물리적으로 불가능합니다!" / "한국이 또 해냈다고?"
    - 이미지 구성: 경악하는 외국인 전문가 + 배경에 한국 기술진의 실루엣
    """)

    if st.button("처음부터 다시 만들기"):
        st.session_state.step = 1
        st.rerun()
