#소스코드 분리중
#소환문
import requests #url html 파일 요청하는거
from bs4 import BeautifulSoup #정적크롤링해서 파싱으로 필요정보만 추출
import pandas as pd
import re #정규표현식-문자열 정제
from io import StringIO
def download_to_csv(df):
    buffer = StringIO()
    df.to_csv(buffer, index=False)
    return buffer.getvalue().encode('utf-8-sig')

# 검색어search_text에 들어갈 요소들, 제외할 검색어, 지역, 경력, 학력, 페이지 수, 직무
# 들어올 매개변수에 입력될 자료형을 미리 안내. :str/list/int  
# default 값 = "", 1, None. 필수는 디폴트값을 없애면 됨. 
# 크롤링 
def crawling_saramin(search_text:str, 
                     except_text:str = "", 
                     region:list = None,
                     category:list = "",
                     career:str = "",
                     education:str = "",
                     max_pages:int = 1):
    
    #반환할 df
    columns = ['직무명', '위치', '조건1', '조건2', '회사이름', '링크']
    rows = []

    #requests로 일단 '검색할 페이지 요청'
    base_url = "https://www.saramin.co.kr/zf_user/search"
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/126.0.0.0 Safari/537.36"
        ),
        "Accept-Language": "ko-KR,ko;q=0.9,en;q=0.8",
    }

    for page in range (1, max_pages+1):


    #파라미터 정제
    #키는 웹사이트에서 지정한 키
    #url 주소에서 찾는거임
        parameters = {'searchword': search_text,
                    'except_read': except_text, #key는 f12로 찝어옴
                    'comp_Page': page} #comp_page는 회사검색용, 채용공고는 recruitPage
        
        #웹주소에서 파라미터 찾는거임
        #직무
        if category :
            parameters['cat_mcd'] = category

        #위치
        if region:
            parameters['loc_mcd'] = region

        #경력
        if career:
            parameters['career_mcd'] = career

        #학력
        if education:
            parameters['education_mcd'] = education 

        try: 
            response = requests.get(url=base_url,
                    headers=headers,
                    params=parameters,
                    timeout=15)

            
            #파싱용 객체 생성
            soup = BeautifulSoup(response.text, 'html.parser')

            #내가 필요한 결과의 '구분자' 전달 추출
            #soup.select('구분자') : 모든 내용
            #soup.select_one('구분자') : 하나의 내용
            #개발자 도구로 박스찝으면 'div item_recruit'-> 이게 구분자

            items = soup.select('div.item_recruit')

            #여러번 가져오니까 for문
            for item in items:
                job_area = item.select_one('div.area_job')
                corp_area = item.select_one('div.area_corp')

                #정보가 없을 경우 return을 쓰면 함수가 끝나버리니까
                if not job_area:
                    #한칸의 정보가 없을 때 이번만 넘어가자 = continue
                    continue

                #직무, 회사정보 get
                #span 카테고리의 상위카테고리의 클래스를 찝는거임.
                job_title_elem = job_area.select_one('.job_tit')
                if not job_title_elem:
                    continue
                job_title = job_title_elem.get_text(strip=True) #job_tit 안의 text 줍줍
                condition_area = job_area.select_one('.job_condition')
                if not condition_area:
                    continue
                #혹시 span이 아닌 애들이 하위코드에 있을 수도 있어서 안전하게
                spans = condition_area.select('span')
                if len(spans) < 2:
                    continue

                location = spans[0].get_text(strip=True)
                condition1 = spans[1].get_text(strip=True)
                job_sector = item.select_one('div.job_sector')
                condition2 = job_sector.get_text(strip=True) 

                #회사정보: 구분자 이름 다 개발자툴로 class 찝어온거
                #직관적인거 div ~ , 상위 태그 class 찝을 때 .corp_name
                if not corp_area:
                    continue
                #"corp_name" 가져오고 싶은데 안 가져와져서 strong으로 가져옴
                corp_name = corp_area.select_one('strong') 
                if not corp_name:
                    continue
                corp_name = corp_name.get_text(strip=True)

                #상세페이지 : 링크는 href가 구분자임
                #이 링크의 상위태그가 job_tit이니까 아까쓴 그코드 가져와서 타고 들어감
                link = job_title_elem.select_one('.data_layer[href]')
                if not link:
                    continue
                #href 뒤에 zf_user가 상대경로라서! 근본링크+link.get('href')
                real_link = 'https://www.saramin.co.kr' + link.get('href')

                rows.append({
                    '직무명': job_title,
                    '위치': location,
                    '조건1':condition1,
                    '조건2':condition2,
                    '회사이름':corp_name,
                    '링크': real_link
                })
        except Exception as e:
            print (f'으아아아 에러{e}')
            break


        df = pd.DataFrame(rows, columns=columns)
    # print(df)

        return df






def crawling_work24(search_text:str, 
                     except_text:str = "", 
                     region:list = None,
                     category:list = "",
                     career:str = "",
                     education:str = "",
                     max_pages:int = 1):
    
    #1.requests

    base_url = 'https://www.work24.go.kr/wk/a/b/1200/retriveDtlEmpSrchList.do'     
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    }

    parameters = {'srcKeyword':search_text,
                'notSrcKeyword':except_text,
                'pageIndex': max_pages,
                'resultCnt':10,
                'CodeDepth1Info':region, #지역
                'occupation' :"024",
                'careerTypes': "",
                'academicGbnoEdu': ""}

    response = requests.get(base_url,
                            headers=headers,
                            params = parameters,
                            timeout=15)
    #2. soup 파싱
    #반환할 df 만들기
    columns = ['직무명', '위치', '조건1', '조건2', '회사이름', '링크']
    rows = []

    soup = BeautifulSoup(response.text, 'html.parser')



    #3. 이름, 위치, ... soup 파싱에서 추출

    items_a = soup.select('div.box_table_group.gap_box08.column')
    items_b = soup.select('td.link.pd24')

    for a, b in zip(items_a, items_b):
        if not a or not b:
            continue

        
        # #이름
        # #name = a.select_one('a.cp_name')
        # #만약에 cells로 찝었다면
        # cells = a.sellect('div.cell')
        # #print(cells)로 항상 확인해보기

        # name = cells[1].get_text(strip=True)
        # corp_name =cells[0].get_text(strip=True)

        # #직무명
        # job_title = a.select_one('a.t3_sb')

        # # #월급 #이름으로 불러올 땐 겹치는게 없는지 잘 봐야함
        
        # salary = b.select_one('span.item.b1_sb').get_text(strip=True)

        # #그런데 여전히 공백이 많은걸..............?
        # salary=re.sub(r'\s+', '', salary)

        #근무시간
        worktime = b.select_one('li.time')

        #에.... 근무시간이 있는 애도 있고 없는 애도 있어서
        #예외처리 ㄱ
        t=''
        if worktime:
            if len(worktime) >=1:
                for i in range(len(worktime)):
                    t += worktime.select('span')[i].text
            elif len(worktime) == 1:
                t = worktime.select('span').text

            else:
                t = ''
        else:
            t = ''
        print (t)

        #쫌쫌따리 컨디션
        condition = b.select('li.member span.item.sm')
        education = condition[0].get_text(strip=True)
        career = condition[1].get_text(strip=True)

        #위치
        region = b.select_one('li.site')

        #링크
        link2 = a.select('a.t3_sb.underline_hover')

        print(link2)
        


       
        # rows.append({
        #     '이름': name,
        #     '위치': location,
        #     '조건1':education,
        #     '조건2':career,
        #     '직무명':job_title,
        #     '위치': region
        # })

    df = pd.DataFrame(rows)
    return df


# #진입점
# if __name__ == '__main__':
#      #매개변수 넣어야 크롤링이 돌아간다
#      #cmd가서 python ./crawling.py
#      crawling_work24("AI")

