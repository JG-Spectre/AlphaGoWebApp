import streamlit as st # type: ignore
import time

st.set_page_config(page_title="GitHub Copilot") 

if "animation_played" not in st.session_state:
    st.session_state.animation_played = False

if not st.session_state.animation_played:
    st.markdown("""
    <style>
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .fade-in {
        animation: fadeIn 1.5s ease-in-out;
    }
    </style>
    <h1 class="fade-in">GitHub Copilot 소개</h1>
    """, unsafe_allow_html=True)
    st.session_state.animation_played = True

def type_text(text):
    placeholder = st.empty()
    typed = ""
    for char in text:
        typed += char
        placeholder.markdown(f"{typed}")
        time.sleep(0.1)

def type_header(text):
    placeholder = st.empty()
    typed = ""
    for char in text:
        typed += char
        placeholder.markdown(f"# {typed}")
        time.sleep(0.1)

def type_subheader(text):
    placeholder = st.empty()
    typed = ""
    for char in text:
        typed += char
        placeholder.markdown(f"### {typed}")
        time.sleep(0.1)

# with st.sidebar:
#     st.title("GitHub Copilot 소개")
#     menu = st.radio(
#         "섹션 선택",
#         ["Github", "Copilot", "요금제 비교", "FAQ"]
#     )

# st.logo("source/copilot.png")

st.image("source/copilot.png", width=400)
type_header("GitHub Copilot")
type_subheader("Imagination to Life.")
type_text("프로그래밍에 새로운 **역사**를 쓰는 *AI 에이젼트*\n")

time.sleep(1)

git_tab1, git_tab2, git_tab3 = st.tabs(["GitHub", "Copilot", "요금제 비교"])

with git_tab1:
    st.header("애초에 GitHub가 뭔데?")
    st.write("GitHub는 소프트웨어 개발자들의 필수 플랫폼이라고 불리는 웹사이트로, 소스 코드 관리와 버전 관리를 위한 Git 저장소를 호스팅하는 서비스입니다.")
    st.write("GitHub에선 개발자들이 협업하여 프로젝트를 진행할 수 있으며, 오픈 소스 프로젝트를 공유하고 기여할 수 있는 환경을 제공합니다.")
    st.write("또한, GitHub는 이슈 추적, 코드 리뷰, 프로젝트 관리 도구 등 다양한 기능을 제공하여 개발자들이 효율적으로 작업할 수 있도록 지원합니다.")
    st.write("GitHub는 Microsoft에 인수되었으며, 전 세계적으로 수많은 개발자와 기업이 GitHub를 사용하여 소프트웨어 개발을 진행하고 있습니다.")

with git_tab2:
    st.header("GitHub에서 만들어진 에이젼트, Copilot")
    st.write("GitHub Copilot은 AI 기반 코드 자동완성 도구입니다.")
    st.write("Github Copilot은 OpenAI의 Codex 모델을 기반으로 하며, 개발자가 작성하는 코드의 맥락을 이해하고, 그에 맞는 코드를 제안합니다.")
    st.write("개발자는 Copilot을 사용하여 코드 작성 속도를 높이고, 반복적인 작업을 줄이며, 새로운 아이디어를 탐색할 수 있습니다.")
    st.write("Copilot은 다양한 프로그래밍 언어와 프레임워크를 지원하며, Visual Studio Code, Neovim, JetBrains IDE 등 여러 개발 환경에서 사용할 수 있습니다.")

with git_tab3:
    st.header("요금제 비교") 
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.subheader("Free")
        st.markdown("##### 무료")
        st.write("매월 2000회 코드 작성")
        st.write("Claude Haiku 4.5, GPT-5 mini 등에 액세스")
        st.write("Copilot CLI")
        st.write("커뮤니티 지원")

    with col2:
        st.subheader("Pro")
        st.markdown("##### 월 $10")
        st.write("무료 플랜의 혜택")
        st.write("클라우드 에이젼트 및 코드 검토에 액세스")
        st.write("무제한 코드 완성과 다음 수정 제안")
        st.write("타사 에이젼트에 액세스")
        st.write("모델 선택")
        st.write("Pro 월간 크레딧 총 $15")
    with col3:
        st.subheader("Pro+")
        st.markdown("##### 월 $39")
        st.write("Pro 플랜의 혜택")
        st.write("프리미엄 모델 액세스")
        st.write("감사 로그")
        st.write("Pro 대비 4배 더 많은 사용량")
        st.write("Pro+ 월간 크레딧 총 $70")
    with col4:
        st.subheader("Max")
        st.markdown("##### 월 $100")
        st.write("Pro+ 혜택의 플랜")
        st.write("새로운 모델 및 기능 우선 이용")
        st.write("Pro+ 대비 2.9배 더 많은 사용량")
        st.write("Max 월간 크레딧 총 $200")

st.header("GitHub Copilot의 기능")
feat_tab1, feat_tab2, feat_tab3 = st.tabs(["코드 자동완성", "Copilot Chat", "Copilot CLI"])

with feat_tab1:
    st.write("코드를 작성하면 자동으로 다음 줄을 제안해줍니다.")
    st.write("정확성은 조금 떨어지지만, 간단한 코드 수정이나 제작에서 활용하기 좋습니다.")

with feat_tab2:
    st.write("채팅으로 코드에 대해 질문하고 답변을 받을 수 있습니다.")
    st.write("큰 규모의 코드 수정에 용이하지만, 프롬프트를 정확히 썼는지 확인이 필요합니다.")

with feat_tab3:
    st.write("터미널에서 명령어를 물어보고 바로 실행할 수 있습니다.")
    st.write("코드의 상태를 진단하거나 수정을 요청해서 코드의 완성도를 높일 수 있습니다.")

st.header("Visual Studio Code에서 GitHub Copilot 사용하기")
st.write("Visual Studio Code에서 GitHub Copilot을 사용하려면, 먼저 Visual Studio Code를 설치하고, GitHub 계정으로 로그인해야 합니다.")
st.write("그 후, Visual Studio Code의 확장 프로그램 마켓플레이스에서 'GitHub Copilot' 확장을 검색하여 설치합니다.")
st.write("설치가 완료되면, Visual Studio Code에서 코드를 작성할 때 GitHub Copilot이 자동으로 코드 제안을 제공하며, 필요에 따라 제안을 수락하거나 수정할 수 있습니다.")