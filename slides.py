"""발표 화면과 발표자 노트. 좌표 단위는 1280 × 720 화면의 픽셀."""
from dataclasses import dataclass, field

BLUE, INK, MUTED = "#204FCA", "#122540", "#425873"
PALE, LINE, WHITE = "#EDF3FF", "#CFD9E7", "#FFFFFF"
SOURCE = "https://github.com/EmbeddedTeam02Org/embedded_system"
VIDEO = "https://www.youtube.com/watch?v=nWCbP4ixFPU"


@dataclass
class Slide:
    title: str
    note: str
    bg: str = WHITE
    items: list = field(default_factory=list)

    def text(self,x,y,w,h,value,size=26,color=INK,bold=False,link=None):
        self.items.append(dict(kind="text",x=x,y=y,w=w,h=h,value=value,size=size,color=color,bold=bold,link=link))

    def box(self,x,y,w,h,color):
        self.items.append(dict(kind="box",x=x,y=y,w=w,h=h,color=color))

    def photo(self,x,y,w,h,file,alt,crop=None,link=None):
        self.items.append(dict(kind="photo",x=x,y=y,w=w,h=h,file=file,alt=alt,crop=crop,link=link))


def standard(title,note):
    s=Slide(title,note)
    s.box(66,58,42,6,BLUE)
    s.text(64,85,1152,81,title,51,bold=True)
    return s


def rule(s,x,y,w):
    s.box(x,y,w,2,LINE)


def deck():
    slides=[]
    s=Slide("온디바이스 졸음 경보 시스템",
        "안녕하세요. 임베디드시스템 2조입니다. 저희가 만든 장치는 카메라로 눈을 얼마나 오래 감고 있는지 살펴보다가, 위험 단계가 되면 경보를 울립니다. 경보가 울린 뒤에는 화면에 나온 문제에 답해야 다시 감시를 시작합니다. 사진 가운데 있는 흰색 장치가 저희가 조립한 완성품입니다.",BLUE)
    s.photo(698,0,582,720,"exterior.jpg","카메라와 LCD를 단 완성품, 좌우 스피커와 전면 마이크",(.07,.15,.93,.90))
    s.text(65,66,590,42,"임베디드시스템   /   2조 최종발표",23,WHITE,True)
    s.text(60,202,630,95,"온디바이스",73,WHITE,True)
    s.text(60,296,635,96,"졸음 경보 시스템",69,WHITE,True)
    s.box(66,468,60,4,"#9FBBFF")
    s.text(65,498,610,49,"눈 감김 감지와 미션을 통한 경보 해제",29,WHITE)
    s.text(65,620,610,46,"박성민    정선우    구근호    정지유",24,WHITE,True)
    slides.append(s)

    s=standard("눈을 다시 떠도 경보가 계속되는 이유",
        "늦게까지 책상에서 공부하다 보면 눈을 잠깐 떴다가 다시 감을 때가 있습니다. 단순히 눈을 뜬 순간 경보를 꺼 버리면, 사용자가 깨어서 반응한 건지 알기 어렵습니다. 그래서 저희는 감지와 해제를 분리했습니다. 사용자가 수학이나 음성 모드를 고르면 카메라가 눈을 관찰하고, 위험 단계에서는 문제를 냅니다. 수학 모드에서는 리모컨으로 답을 입력하고 음성 모드에서는 화면의 단어를 읽습니다. 어느 쪽이든 정답이 들어와야 다시 감시로 돌아갑니다.")
    s.text(66,176,1120,58,"공부 중 눈 감김이 이어지면 경보를 울리고, 문제를 맞히면 감시를 재개합니다.",31)
    s.photo(66,262,1148,280,"lcd.png","실제 LCD의 시작 메뉴, 리모컨 곱셈 문제, 음성 미션 카운트다운")
    for x,t in [(66,"미션 모드 선택"),(452,"리모컨으로 곱셈 답 입력"),(840,"화면의 영어 단어 발화")]:
        s.text(x,563,374,57,t,26,BLUE,True)
    slides.append(s)

    s=standard("부저 경고에서 두 가지 응답 미션으로",
        "처음에는 카메라로 눈 감김을 감지하고 부저를 울리는 구성이었습니다. 주의와 위험이 소리만으로도 구별되도록 스피커를 연결했고, 문제를 읽을 수 있도록 LCD를 달았습니다. 입력도 카메라 한 가지에서 리모컨과 마이크까지 늘렸습니다. 눈을 보는 모델은 그대로 두고, 음성 모드에만 로컬 Whisper를 추가했습니다. 이렇게 해서 경보를 듣는 데서 끝나지 않고 직접 답을 제출할 수 있게 됐습니다.")
    for x,t in [(66,"구분"),(288,"제안 단계"),(674,"최종 구현")]:s.text(x,190,480,44,t,23,MUTED,True)
    for i,(tag,a,b) in enumerate([("입력","카메라","카메라 · IR 리모컨 · 마이크"),("판단","Face Landmarker","눈 감김 분석 + Whisper 음성 인식"),("출력","부저","단계별 경고음 · 상태등 · LCD 미션")]):
        y=247+i*115;rule(s,66,y,1148)
        s.text(66,y+20,205,62,tag,30,BLUE,True);s.text(288,y+20,360,62,a,29)
        s.text(627,y+20,47,62,"→",24,MUTED);s.text(674,y+20,545,62,b,28,bold=True)
    slides.append(s)

    s=standard("라즈베리파이 5에 연결한 장치",
        "가운데 라즈베리파이를 기준으로 왼쪽이 입력, 오른쪽이 출력입니다. 카메라는 CSI로 영상을 보내고, 리모컨 신호는 GPIO 23에서, 마이크 음성은 USB로 받습니다. 오른쪽의 LCD는 SPI를 쓰고 세 가지 상태등은 GPIO로 제어합니다. 스피커는 Pi에 직접 꽂은 게 아니라 USB 오디오 어댑터의 3.5밀리미터 단자에 연결했습니다. 카메라 영상과 마이크 음성은 이 장치 안에서 처리합니다.")
    for x,t in [(66,"입력 장치"),(868,"출력 장치")]:s.text(x,179,348,42,t,25,MUTED,True)
    s.box(466,256,348,244,BLUE);s.text(491,316,299,53,"Raspberry Pi 5",36,WHITE,True);s.text(492,380,290,42,"C 제어기 · 로컬 AI",25,WHITE)
    for i,(a,port,b,port2) in enumerate([("카메라  IMX708","CSI","컬러 LCD","SPI0 · ST7789V"),("IR 리모컨 수신기","GPIO 23 · NEC","상태 LED 3개","GPIO 17 / 27 / 26"),("USB 마이크","USB · ALSA","스피커","USB 오디오 → 3.5 mm")]):
        y=239+i*111
        s.box(66,y,322,87,PALE);s.text(83,y+6,303,43,a,26,bold=True);s.text(83,y+48,302,29,port,19,MUTED)
        s.text(403,y+13,49,55,"→",34,BLUE,True);s.text(824,y+13,47,55,"→",34,BLUE,True)
        s.box(872,y,342,87,PALE);s.text(889,y+6,316,43,b,26,bold=True);s.text(889,y+48,318,29,port2,19,MUTED)
    s.text(66,618,1130,40,"스피커 전원은 별도 5 V 전원에서 공급",20,MUTED)
    slides.append(s)

    s=standard("Pi 안에서 실행하는 두 AI 모델",
        "감시할 때와 경보를 해제할 때 서로 다른 모델이 필요합니다. 감시 중에는 파이썬 영상 프로세스가 카메라 프레임을 받아 Face Landmarker로 양쪽 눈의 감김 점수를 구합니다. 점수를 받은 C 제어기가 경보 단계를 결정합니다. 음성 미션에 들어가면 화면에 나온 단어를 3초 동안 녹음하고, Pi에서 whisper.cpp의 tiny 모델로 전사합니다. C 제어기가 목표 단어와 전사를 비교해 경보를 유지하거나 해제합니다. 두 모델 모두 Pi에서 실행합니다.")
    for i,(tag,left,model,out) in enumerate([("감시 중","카메라 영상","Face Landmarker","좌우 눈 감김 점수"),("음성 미션","3초간 녹음한 음성","Whisper tiny","인식한 영어 단어")]):
        y=220+i*193;s.text(66,y-24,220,42,tag,23,BLUE,True);rule(s,66,y+28,1148)
        s.text(66,y+45,285,62,left,30,bold=True);s.text(354,y+45,60,62,"→",35,BLUE)
        s.box(429,y+40,383,75,PALE);s.text(451,y+46,350,63,model,32,BLUE,True)
        s.text(833,y+45,60,62,"→",35,BLUE);s.text(907,y+45,320,62,out,30,bold=True)
    s.text(66,620,1140,38,"C 제어기에서 눈 감김 점수로 경보 단계를 정하고, 인식한 단어로 정답을 판정합니다.",22,MUTED)
    slides.append(s)

    s=standard("최근 10초의 눈 감김률과 경보 단계",
        "한 프레임에서 양쪽 눈의 감김 점수가 모두 0.35 이상이면 눈을 감은 것으로 셉니다. 최근 10초 가운데 얼굴을 유효하게 관측한 시간만 분모에 넣고, 그중 눈을 감은 시간의 비율을 구합니다. 얼굴이 보이지 않거나 유효 관측이 5초가 안 되면 판정을 기다립니다. 30퍼센트부터는 주의음이 두 번 나고, 60퍼센트부터는 위험 미션으로 넘어갑니다. 첫 판정이 바로 위험이어도 사용자가 주의 신호를 먼저 들을 수 있도록 주의를 최소 1초 표시합니다.")
    s.text(66,182,1136,56,"눈 감김률 = 눈을 감은 시간 ÷ 얼굴을 유효하게 관측한 시간",31,bold=True)
    s.text(66,246,1127,42,"양쪽 눈 점수가 모두 0.35 이상일 때 눈 감김으로 집계",23,MUTED)
    for i,(range_,name,sound,col) in enumerate([("30% 미만","정상","초록등 · 무음",BLUE),("30% 이상 ~ 60% 미만","주의","노란등 · 550 Hz 경고음 두 번","#995600"),("60% 이상","위험","빨간등 · 경보 음악과 미션","#B03336")]):
        x=66+i*389;s.box(x,333,363,5,col);s.text(x,360,370,42,range_,24,col,True)
        s.text(x,414,360,78,name,54,bold=True);s.text(x,512,376,43,sound,22)
    s.text(66,619,1148,41,"유효 관측 5초 미만은 판정 대기     ·     첫 판정이 위험이어도 주의를 최소 1초 표시",21,MUTED)
    slides.append(s)

    s=standard("영상·음성 프로세스와 C 제어기",
        "추론이나 전사가 끝나기를 기다리는 동안에도 상태등은 깜빡여야 하고 리모컨도 입력을 받아야 합니다. 그래서 영상과 음성을 자식 프로세스로 분리했습니다. 영상 쪽 파이프로는 촬영 시각과 얼굴 유무, 눈 점수가 들어옵니다. 음성 쪽에서는 먼저 녹음 시작과 종료를 알리고, Whisper가 전사를 마치면 단어를 보냅니다. 메인 제어기는 poll로 파이프와 리모컨을 함께 확인하면서 LCD와 경보를 갱신합니다. 입력을 모으고 장치 상태를 바꾸는 곳은 C 제어기 한 곳입니다.")
    for y,t,msg in [(205,"Python 영상 프로세스","촬영 시각 · 얼굴 유무 · 좌우 눈 점수"),(420,"C 음성 프로세스","녹음 시작 · 종료 · 전사 단어")]:
        s.box(66,y,500,135,PALE);s.text(92,y+16,455,48,t,32,bold=True);s.text(92,y+75,455,34,msg,21,MUTED)
        s.text(587,y+37,172,55,"파이프  →",26,BLUE,True)
    s.box(762,243,453,275,BLUE);s.text(788,268,400,66,"C 제어기",44,WHITE,True)
    s.text(789,354,401,40,"poll로 파이프·IR 입력 확인",24,WHITE)
    s.text(789,410,409,54,"LCD · 상태등 · 스피커 제어",24,WHITE)
    s.text(66,623,1144,38,"음성 프로세스는 whisper-cli의 전사를 파이프로 받아 현재 시도의 결과를 제어기에 전달합니다.",21,MUTED)
    slides.append(s)

    s=standard("음성 미션에서 경보를 잠시 끄는 순간",
        "음성 미션에서는 스피커 소리가 마이크로 다시 들어오는 문제가 있습니다. 녹음할 때만 스피커를 잠시 멈추고, 녹음이 끝나면 인식 결과를 기다리는 중에도 곧바로 경보를 다시 켭니다. 여기에 두 가지를 더 고쳤습니다. 먼저 마이크에서 첫 샘플이 들어온 다음에만 LCD에 녹음 중이라고 띄웁니다. 또 미션이 시작되면 얼굴을 계속 볼 필요가 없어 영상 프로세스를 종료하고, 정답을 맞힌 뒤 새 관측 창에서 다시 시작합니다.")
    for i,(head,label,detail) in enumerate([("카운트다운","3 → 2 → 1","화면에 목표 단어 표시"),("마이크 준비","첫 PCM 블록","입력 확인 후 ‘녹음 중’ 표시"),("녹음 종료","경보 재생","3초 녹음 직후 스피커 재개"),("전사 결과","단어 비교","정답은 해제, 오답은 재시도")]):
        x=66+289*i;s.box(x,224,267,5,BLUE);s.text(x,252,273,44,head,24,MUTED,True)
        s.text(x,319,278,68,label,36,BLUE,True);s.text(x,404,284,51,detail,20)
    rule(s,66,536,1148);s.text(66,562,1145,72,"미션 진입 시 영상 추론 종료   →   정답 확인 후 카메라 감시 재시작",29,bold=True)
    slides.append(s)

    s=standard("시험 중에 발견한 두 가지 문제",
        "각 기능을 한 장치에 통합한 뒤에는 각 기능을 따로 시험했을 때 보이지 않던 문제가 나왔습니다. 첫째, 실제 두 회차에서 첫 판정부터 눈 감김률이 90퍼센트를 넘어서 주의음을 건너뛰었습니다. 위험 판정은 기억해 두되 주의를 최소 1초 거치도록 바꿨습니다. 둘째, 미션을 띄운 뒤에도 카메라가 계속 돌았습니다. 시험 입력으로 재현해 보니 2초 동안 추론이 50번 더 실행됐습니다. 그래서 미션 진입 때 영상 프로세스를 종료하고, 실물 음성 시험에서 정답 전까지 다시 뜨지 않는 것을 확인했습니다.")
    s.photo(66,191,395,432,"interior.jpg","케이스를 연 완성품과 내부 배선",(.03,.21,.98,.86))
    s.text(497,192,707,51,"첫 판정부터 위험이면 주의음 생략",30,bold=True)
    s.text(497,258,707,43,"실물 두 회차의 첫 감김률은 약 93%와 99%",24,MUTED)
    s.text(497,318,716,48,"위험 판정을 유지하고 주의를 최소 1초 표시",26,BLUE,True)
    rule(s,497,392,714)
    s.text(497,420,710,50,"미션 중에도 계속되는 카메라 추론",30,bold=True)
    s.text(497,486,705,43,"재현 시험에서 2초 동안 추가 추론 50회",24,MUTED)
    s.text(497,546,716,48,"미션 진입 때 종료하고 정답 확인 후 재시작",26,BLUE,True)
    slides.append(s)

    s=standard("라즈베리파이 5에서 측정한 속도와 지연",
        "왼쪽은 초당 몇 프레임을 처리했는지, 오른쪽은 위험 조건을 충족한 프레임이 촬영된 뒤 경보음이 마이크에 잡힐 때까지 걸린 시간입니다. 카메라를 사용한 네 차례 시험에서 처리 속도는 24.59에서 25 FPS였습니다. 제안 때 목표는 10 FPS였습니다. 경보 지연 목표는 3초였고, 소리를 검출한 세 차례는 109에서 166밀리초였습니다. 나머지 한 차례는 첫 600밀리초 안에 검출되지 않았습니다. 이 수치는 주의 1초와 음악 경보를 적용하기 전, 같은 시험 버전에서 측정한 값입니다.")
    for x,head,big,unit,goal,desc in [(66,"카메라 영상 처리 속도","24.59–25.00","FPS","제안 목표   10 FPS 이상","실제 카메라 시험 4회"),(663,"위험 조건 충족 프레임 촬영 → 경보음 검출","109–166","ms","제안 목표   3초 이내","4회 중 3회 검출 · 1회는 첫 600 ms 내 미검출")]:
        s.box(x,224,549,5,BLUE);s.text(x,249,559,47,head,24,bold=True)
        s.text(x,324,555,101,big,68,BLUE,True);s.text(x+2,433,537,39,unit,26,BLUE,True)
        s.text(x,512,554,49,goal,28,bold=True);s.text(x,572,560,38,desc,19,MUTED)
    s.text(66,640,1140,34,"측정 버전 32013e9  ·  수학 미션 2회, 음성 미션 2회  ·  900 Hz 시험 경보음",18,MUTED)
    slides.append(s)

    s=standard("실물 시험에서 경보가 해제된 시점",
        "정답일 때만 감시로 돌아가는지도 실물 로그로 확인했습니다. 수학 미션에서 7 곱하기 1에 0을 넣으면 문제가 그대로 남고 경보가 이어집니다. 같은 문제에 7을 제출한 뒤에야 경보가 해제됐습니다. 음성 미션의 목표는 water였는데, 앞선 두 번의 전사는 모두 please였습니다. 세 번째 시도에서 water가 들어오자 경보가 꺼졌습니다. 두 경우 모두 다음 감시를 시작할 때 이전 눈 감김 누적 시간은 0이었습니다.")
    for y,tag,question,attempt,result in [(219,"수학 미션","7 × 1","0  →  7","7 제출 후 해제"),(415,"음성 미션","water","please  →  please  →  water","water 인식 후 해제")]:
        rule(s,66,y,1148);s.text(66,y+21,260,45,tag,23,MUTED,True);s.text(66,y+79,290,65,question,42,bold=True)
        s.text(357,y+21,478,45,"입력 또는 전사 순서",22,MUTED);s.text(357,y+79,544,65,attempt,32,bold=True)
        s.box(911,y+68,301,73,PALE);s.text(931,y+75,275,58,result,24,BLUE,True)
    slides.append(s)

    s=Slide("실물 시연 영상",
        "이 영상은 팀에서 촬영한 실제 장치입니다. 카메라와 LCD가 붙은 본체, 경보를 내는 스피커를 함께 볼 수 있습니다. 위험 단계에 들어갔을 때 장치의 소리와 화면이 어떻게 바뀌는지 보시면 됩니다.",BLUE)
    s.text(66,77,610,45,"임베디드시스템 2조",25,WHITE,True)
    s.text(62,213,620,91,"실물 시연 영상",65,WHITE,True)
    s.text(68,341,586,53,"눈 감김 감지부터 경보 해제까지",29,WHITE)
    s.box(67,473,403,73,WHITE);s.text(81,480,375,58,"▶   영상 재생    /    59초",29,BLUE,True,VIDEO)
    s.photo(682,92,525,525,"demo.jpg","팀 시연 영상으로 이동",(.21,.02,.79,.98),VIDEO)
    slides.append(s)

    s=standard("팀원별 구현 내역",
        "정선우는 얼굴 특징 추론과 스피커 제어를 맡았고, 구근호는 Whisper와 음성 미션을 구현하고 마이크와 케이스를 조립했습니다. 박성민은 리모컨 신호를 키에 매핑하고 곱셈 미션을 구현했습니다. 정지유는 최종 배선, C 메인 제어기와 LCD를 맡아 각 기능을 통합하고 Pi에서 실물 시험을 진행했습니다.")
    for i,(name,t) in enumerate([("정선우","Face Landmarker 눈 감김 분석 · 스피커 제어"),("구근호","Whisper 음성 미션 · 마이크 연결 · 케이스 제작"),("박성민","IR 리모컨 키 매핑 및 제어 · 곱셈 미션 구현"),("정지유","최종 배선 · C 메인 제어기와 LCD · 코드 통합 및 Pi 실물 시험")]):
        y=193+107*i;rule(s,66,y,1148);s.text(66,y+19,232,64,name,39,BLUE,True);s.text(308,y+22,910,59,t,28,bold=True)
    slides.append(s)

    s=standard("프로젝트 소스와 Pi 시험 기록",
        "구현 코드와 시험 로그는 팀의 embedded_system 저장소에서 볼 수 있습니다. C에는 메인 제어기와 단계 판정, 장치 제어, 음성 처리가 들어 있고, 파이썬은 영상 추론과 시험 도구에 사용했습니다. 저희가 만든 장치는 눈 감김을 발견하는 것에서 시작해 경보를 울리고, 실제 응답을 확인한 뒤 감시를 다시 시작하는 데까지 Pi 한 대에서 처리합니다. 이상으로 발표를 마치겠습니다. 감사합니다.")
    s.photo(66,176,713,475,"repository.png","구현 저장소 첫 화면과 오른쪽 Languages 영역",link=SOURCE)
    s.text(814,185,394,52,"EmbeddedTeam02Org",26,MUTED)
    s.text(811,242,400,65,"embedded_system",36,BLUE,True,SOURCE)
    s.photo(813,339,390,146,"languages.png","구현 저장소 Languages 비율",link=SOURCE)
    s.text(813,530,402,45,"구현 저장소 열기  ↗",25,BLUE,True,SOURCE)
    s.text(813,586,402,43,"Pi 실측 기록 열기  ↗",25,BLUE,True,SOURCE+"/blob/main/results/REPORT.md")
    slides.append(s)
    return slides
