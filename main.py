import streamlit as st

#layout=페이지 생김새 만들기

#'header'
st.set_page_config(page_title= "이직정보 크롤링 서비스",
                   layout= 'wide')

st.title ("이직 정보 조회 서비스")
st.write (""" 팀장님 몰래 이직공고 보고, 대감집 노비하러 가자!   
          사람인, 고용24, linked-in, 잡플레닛 키워드 자동크롤링 서비스로
          크롤링 결과물은 하단에서 확인가능,    
          csv 파일로 다운받아 엑셀로 열어볼 수 있음. """)

#공고를 조회할 사이트를 선택
site_select = st.radio("크롤링할 사이트 선택",
                       ['사람인', '고용24', 'linked-in', '잡플래닛'],
                        horizontal=True )

#아래로 열리는 창
with st.expander("상세 검색 조건", expanded=True):
    st.write('멜옹 :p')

#옆으로 열리는 창
#with st.sidebar():
#    st.write('옆으로도 되지롱')

#시각화
with st.expander("상세 검색 조건", expanded=True):
    col1, col2 = st.columns(2)

    with col1:
        search_text = st.text_input("검색어를 입력", placeholder='예: python, AI')
        except_text = st.text_input("제외할 검색어", 
                                    placeholder='예 : 야간 근무')
        
        max_pages = st.number_input("크롤링 페이지 수", 
                                    min_value=1,
                                    max_value=30)
        
    with col2: #변수 어디에 담았는지 췤
        if site_select == '사람인':
                #사람인에서 지역코드만 분리

                loc_options = {
                    "전체": None,
                    "서울": "101000",
                    "경기": "102000",
                    "인천": "108000",
                    "부산": "106000",
                    "대구": "104000",
                    "광주": "103000",
                    "대전": "105000"

                    
                }

                selected_location = st.multiselect('지역을 선택하시오',
                               #dic인 loc_option의 키만 모아서 리스트
                               list(loc_options.keys()),
                               default = ['전체'])
                
                #st.write(selected_location)
                #크롤링 때 써먹게 문자열 추출
                #selected_location으로 지역명 추출
                #loc_options가 dic니까 키로 값 호출 -> 숫자코드 남겨서 location에 담음
                #x는 지역명 
                #if로 예외처리 (지역명이 없을 수도 잇으니까)
                locations =[loc_options[x] for x in selected_location if loc_options[x]]
                st.write(locations)
                   
                #직무 검색
                cat_options = {
                    "전체": None,
                    "IT개발·데이터": "2",
                    "경영·사무": "3",
                    "마케팅·홍보": "4",
                    "디자인": "9",
                    "영업": "5"
                }

                selected_category = st.multiselect('카테고리를 선택하시오',
                               #dic인 loc_option의 키만 모아서 리스트
                               list(cat_options.keys()),
                               default = ['전체'])
                
                category = [cat_options[x] for x in selected_category if cat_options[x]]

                #경력
                career_option = {'전체':'0', '신입' : '1', '경력':'2', '신입/경력': '3'}
                selected_career = st.selectbox('경력 선택하시오' , list (career_option.keys())) 
                career = career_option [selected_career]
                st.write(career)

                #학력
                edu_option = {'전체':'0', '대졸(4년)' : '3', '석사' : '4', '박사' :'5'}
                selected_edu = st.selectbox('학력을 선택하세요', list(edu_option.keys()))
                edu = edu_option[selected_edu]
                st.write(edu)
        else:
            region = st.text_input('지역코드 입력', value = '11000',
                                   help='지역모드 모르니까 서울로 제한')
            occupation = st.text_input('직업코드 입력', value = '024',
                                   help='직종모드 모르니까 서울로 제한')
            
            career_options = {"전체": "A", "신입": "N", "경력": "E", "관계없음": "Z"}
            edu_options = {"전체": "noEdu", "중졸이하": "01,02", "고졸": "03", "대졸(2~3년)": "04", "대졸(4년)": "05", "석사": "06", "박사": "07", "학력무관": "00"}


            career = st.selectbox('경력코드 입력', list(career_options.keys()))
            career = career_options[career]                       

            edu = st.selectbox('지역코드 입력', list (edu_options.keys()))
            edu = edu_options[edu]                       
        


        st.info('컬럼2')

    