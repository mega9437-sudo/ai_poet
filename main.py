from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
# 답변만 출력하기 위한 문자열 출력 파서
from langchain_core.output_parsers import StrOutputParser
# 프런트엔드 구현을 위한 Streamlit 라이브러리
import streamlit as st

# .env 파일에서 환경 변수 로드 
# -> OPENAI_API_KEY와 같은 API 키를 안전하게 관리하기 위해 .env 파일을 사용합니다
#  load_dotenv() 함수를 호출하여 .env 파일의 내용을 환경 변수로 로드할 수 있습니다.
#  이렇게 하면 코드에서 os.environ.get("OPENAI_API_KEY")와 같이 환경 변수를 참조할 수 있습니다.
# .env 파일은 프로젝트 루트 디렉토리에 위치해야 하며, 
# 해당.env 사용을 위해서는 python-dotenv 패키지를 설치해야 합니다.
# 배포시 해당부분 주석처리
# from dotenv import load_dotenv
# load_dotenv()

# ChatOpenAI 초기화
llm = init_chat_model("gpt-4o-mini", model_provider="openai")
# OPENAI 연결 테스트
# invoke() 메서드를 사용하여 모델에 메시지를 보내고 응답을 받을 수 있습니다. 예를 들어, 다음과 같이 사용할 수 있습니다:
#result = llm.invoke("hello")
#print(result)

# 프롬프트 템플릿 생성
# ChatPromptTemplate.from_messages() 함수를 사용하여 프롬프트 템플릿을 생성할 수 있습니다.
# 이 함수는 메시지 시퀀스를 입력으로 받아 프롬프트 템플릿을 반환합니다. 예를 들어, 다음과 같이 사용할 수 있습니다:
# system변수에는 AI에이전트에게 부여할 역할입력, 
# user변수에는 사용자로부터 입력받을 메시지 입력, 
# assistant변수에는 AI에이전트가 응답할 메시지 입력
# 중괄호({})를 통해 문자열에 변수를 포함하여 사용자입력을 동적으로 삽입가능 -> "{input}"은 사용자로부터 입력받을 메시지를 나타냅니다.
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("user", "{input}")
])

# LLM 체인 생성
# 프롬프트 템플릿(prompt)과 LLM(llm)을 연결하여 LLM 체인을 생성할 수 있습니다.
#chain = prompt | llm
# 체인 실행
# 체인을 실행하려면, 체인 객체에 사용자 입력을 전달하면 됩니다. 예를 들어, 다음과 같이 사용할 수 있습니다:
#result = chain.invoke({"input": "hi"})
#print(result)

# 문자열 출력 파서
output_parser = StrOutputParser()
# 프롬프트 템플릿과 LLM, 출력 파서를 연결하여 LLM 체인을 생성할 수 있습니다.
chain = prompt | llm | output_parser

# 체인실행 테스트
#content = "코딩"
#result = chain.invoke({"input": content + "에 대한 시를 작성해 주세요"})
#print(result)

# 프런트엔드 구현 Streamlit을 사용하여 간단한 웹 인터페이스를 만들 수 있습니다. 예를 들어, 다음과 같이 사용할 수 있습니다:
# 제목
st.title('인공지능 시인')
# 사용자 입력 받기
content = st.text_input('시의 주제를 입력하세요')
# 화면에 텍스트 표시
st.write('입력한 주제: ' + content)

# 버튼을 사용하여 시 작성 요청하기
if st.button('시 작성하기'):
    # spinner 표시
    with st.spinner('시를 작성하는 중...', show_time=True):
        # 체인 실행
        result = chain.invoke({"input": content + "에 대한 시를 작성해 주세요"})
        # 결과 출력
        st.write(result)