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

    def arrow(self,x1,y1,x2,y2,color):
        self.items.append(dict(kind="arrow",x=x1,y=y1,w=x2-x1,h=y2-y1,color=color))

    def photo(self,x,y,w,h,file,alt,crop=None,link=None):
        self.items.append(dict(kind="photo",x=x,y=y,w=w,h=h,file=file,alt=alt,crop=crop,link=link))


def standard(title,note):
    s=Slide(title,note)
    s.box(66,58,42,6,BLUE)
    s.text(64,85,1152,81,title,51,bold=True)
    return s


def rule(s,x,y,w):
    s.box(x,y,w,2,LINE)


def diagram_node(s,x,y,w,h,title,detail="",*,primary=False):
    s.box(x,y,w,h,BLUE if primary else PALE)
    s.text(x+15,y+6,w-25,h-12 if not detail else 36,title,25,WHITE if primary else INK,True)
    if detail:
        s.text(x+15,y+43,w-25,h-47,detail,18,WHITE if primary else MUTED)


def deck():
    slides=[]
    s=Slide("온디바이스 졸음 방지 시스템",
        "안녕하세요. 임베디드시스템 2조입니다. 저희가 만든 장치는 카메라로 눈을 얼마나 오래 감고 있는지 살펴보다가, 위험 단계가 되면 경보를 울립니다. 경보가 울린 뒤에는 화면에 나온 문제에 답해야 다시 감시를 시작합니다. 사진 가운데 있는 흰색 장치가 저희가 조립한 완성품입니다.",BLUE)
    s.photo(698,0,582,720,"exterior.jpg","카메라와 LCD를 단 완성품, 좌우 스피커와 전면 마이크",(.07,.15,.93,.90))
    s.text(65,66,590,42,"임베디드시스템   /   2조 최종발표",23,WHITE,True)
    s.text(60,202,630,95,"온디바이스",73,WHITE,True)
    s.text(60,296,635,96,"졸음 방지 시스템",69,WHITE,True)
    s.box(66,468,60,4,"#9FBBFF")
    s.text(65,498,610,49,"눈 감김 감지 및 정답 입력에 따른 경보 해제",29,WHITE)
    s.text(65,620,610,46,"박성민    정선우    구근호    정지유",24,WHITE,True)
    slides.append(s)

    s=standard("졸음 경보의 작동 조건과 해제 방법",
        "늦게까지 책상에서 공부하다 보면 눈을 잠깐 떴다가 다시 감을 때가 있습니다. 단순히 눈을 뜬 순간 경보를 꺼 버리면, 사용자가 깨어서 반응한 건지 알기 어렵습니다. 그래서 저희는 감지와 해제를 분리했습니다. 사용자가 수학이나 음성 모드를 고르면 카메라가 눈을 관찰하고, 위험 단계에서는 문제를 냅니다. 수학 모드에서는 리모컨으로 답을 입력하고 음성 모드에서는 화면의 단어를 읽습니다. 어느 쪽이든 정답이 들어와야 다시 감시로 돌아갑니다.")
    s.text(66,176,1120,58,"카메라로 눈 감김을 감지하고, 위험 단계에서는 정답을 확인할 때까지 경보를 유지합니다.",31)
    s.photo(66,262,1148,280,"lcd.png","실제 LCD의 시작 메뉴, 리모컨 곱셈 문제, 음성 미션 카운트다운")
    for x,t in [(66,"수학·음성 모드 선택"),(452,"수학 모드 · 리모컨으로 답 입력"),(840,"음성 모드 · 제시된 단어 읽기")]:
        s.text(x,563,374,57,t,26,BLUE,True)
    s.text(66,633,1120,35,"사용 상황  ·  학습이나 운전 등 지속적인 집중이 필요한 환경",20,MUTED)
    slides.append(s)

    s=standard("초기 설계와 최종 구현 비교",
        "처음에는 카메라로 눈 감김을 감지하고 부저를 울리는 구성이었습니다. 주의와 위험이 소리만으로도 구별되도록 스피커를 연결했고, 문제를 읽을 수 있도록 LCD를 달았습니다. 입력도 카메라 한 가지에서 리모컨과 마이크까지 늘렸습니다. 눈을 보는 모델은 그대로 두고, 음성 모드에만 로컬 Whisper를 추가했습니다. 이렇게 해서 경보를 듣는 데서 끝나지 않고 직접 답을 제출할 수 있게 됐습니다.")
    for x,t in [(66,"구분"),(288,"제안 단계"),(674,"최종 구현")]:s.text(x,190,480,44,t,23,MUTED,True)
    for i,(tag,a,b) in enumerate([("입력","카메라","카메라 · IR 리모컨 · 마이크"),("AI 모델","Face Landmarker","Face Landmarker · Whisper tiny"),("출력","부저","스피커 · 상태 LED · 컬러 LCD")]):
        y=247+i*115;rule(s,66,y,1148)
        s.text(66,y+20,205,62,tag,30,BLUE,True);s.text(288,y+20,360,62,a,29)
        s.text(627,y+20,47,62,"→",24,MUTED);s.text(674,y+20,545,62,b,28,bold=True)
    s.text(66,622,1148,45,"주의음과 위험 경보음을 구분하고, 사용자가 음성이나 리모컨으로 문제에 답할 수 있도록 변경했습니다.",22,MUTED)
    slides.append(s)

    s=standard("라즈베리파이 5 하드웨어 구성도",
        "가운데 라즈베리파이를 기준으로 왼쪽이 입력, 오른쪽이 출력입니다. 카메라는 CSI로 영상을 보내고, 리모컨 신호는 GPIO 23에서, 마이크 음성은 USB로 받습니다. 오른쪽의 LCD는 SPI를 쓰고 세 가지 상태등은 GPIO로 제어합니다. 스피커는 Pi에 직접 꽂은 게 아니라 USB 오디오 어댑터의 3.5밀리미터 단자에 연결했습니다. 카메라 영상과 마이크 음성은 이 장치 안에서 처리합니다.")
    s.text(66,177,300,36,"입력 장치",24,MUTED,True)
    s.text(926,177,284,36,"출력 장치",24,MUTED,True)
    def device(x,y,w,name,detail):
        s.box(x,y,w,82,LINE)
        s.box(x+1.5,y+1.5,w-3,79,WHITE)
        s.text(x+16,y+6,w-29,40,name,26,bold=True)
        s.text(x+16,y+48,w-29,25,detail,18,MUTED)
    for y,name,detail,port in [(230,"카메라","IMX708","CSI"),(355,"IR 리모컨","NEC 신호 → IR 수신기","GPIO 23"),(480,"마이크","AB13X","USB")]:
        device(66,y,245,name,detail)
        s.arrow(311,y+41,454,y+41,BLUE)
        s.text(335,y+1,110,33,port,19,BLUE,True)
    s.box(455,229,275,335,BLUE)
    s.text(476,334,245,57,"Raspberry Pi 5",33,WHITE,True)
    s.text(477,408,235,35,"AI 추론 · 장치 제어",23,WHITE)
    for y,name,detail,port in [(230,"컬러 LCD","ST7789V","SPI0 · GPIO"),(355,"상태 LED","녹색 · 황색 · 적색","GPIO 17 / 27 / 26")]:
        s.arrow(730,y+41,925,y+41,BLUE)
        s.text(746,y+1,178,34,port,18,BLUE,True)
        device(926,y,288,name,detail)
    s.arrow(730,521,807,521,BLUE)
    s.text(744,480,62,35,"USB",18,BLUE,True)
    s.box(808,480,170,82,PALE)
    s.text(820,490,150,34,"오디오 어댑터",22,BLUE,True)
    s.text(820,528,146,28,"PILLAR",17,MUTED)
    s.arrow(978,521,1062,521,BLUE)
    s.text(983,480,80,35,"3.5 mm",18,BLUE,True)
    device(1063,480,151,"스피커","SDS-1000U")
    s.arrow(1138,611,1138,563,MUTED)
    s.text(1050,613,173,36,"외부 5 V 전원",22,MUTED,True)
    s.text(66,638,196,43,"실물 배선도  ↗",21,BLUE,True,SOURCE+"/blob/main/docs/figures/wiring.png")
    slides.append(s)

    s=standard("졸음 판정 및 경보 제어 흐름도","")
    diagram_node(s,90,177,222,80,"카메라 영상","얼굴 영상 입력")
    diagram_node(s,377,177,290,80,"MediaPipe 추론","좌우 눈 감김 점수")
    diagram_node(s,741,177,458,80,"C 제어기","최근 10초의 눈 감김률로 경보 단계 판정",primary=True)
    s.arrow(312,217,376,217,BLUE)
    s.arrow(667,217,740,217,BLUE)

    # The controller's two output paths share the top row, then diverge.
    s.box(811,257,2.4,34,BLUE)
    s.box(268,289,545,2.4,BLUE)
    s.arrow(269,290,269,323,BLUE)
    s.arrow(1024,257,1024,323,BLUE)
    diagram_node(s,90,324,390,80,"정상 · 주의","LCD 상태 표시 · 주의 단계에서 경고음")
    diagram_node(s,775,324,424,80,"위험","경보음 반복 · 선택한 미션 표시",primary=True)

    s.arrow(1024,404,1024,479,BLUE)
    s.box(775,480,424,98,PALE)
    s.text(790,489,395,34,"수학  ·  리모컨 숫자 입력",23,INK,True)
    s.text(790,534,395,34,"음성  ·  녹음 후 Whisper 단어 인식",21,INK,True)
    s.arrow(775,529,692,529,BLUE)
    diagram_node(s,483,498,208,62,"정답 판정",primary=True)
    s.arrow(483,529,367,529,BLUE)
    s.text(386,489,78,33,"정답",20,BLUE,True)
    diagram_node(s,90,489,276,80,"경보 해제","관측 시간 초기화")
    s.box(584,447,2.4,51,BLUE)
    s.box(584,447,247,2.4,BLUE)
    s.arrow(831,448,831,405,BLUE)
    s.text(613,409,172,33,"오답 · 재시도",20,BLUE,True)

    # Both continued monitoring and a successful reset return to the camera.
    s.box(53,217,2.4,313,MUTED)
    s.box(53,363,37,2.4,MUTED)
    s.box(53,528,37,2.4,MUTED)
    s.arrow(54,217,89,217,MUTED)
    s.text(74,598,1110,49,"음성 미션에서는 마이크 준비와 녹음 중에 경보음을 멈추고, 녹음 직후 재생을 재개합니다.",21,MUTED)
    slides.append(s)

    s=standard("눈 감김 분석과 음성 인식 모델",
        "감시할 때와 경보를 해제할 때 서로 다른 모델이 필요합니다. 감시 중에는 파이썬 영상 프로세스가 카메라 프레임을 받아 Face Landmarker로 양쪽 눈의 감김 점수를 구합니다. 점수를 받은 C 제어기가 경보 단계를 결정합니다. 음성 미션에 들어가면 화면에 나온 단어를 3초 동안 녹음하고, Pi에서 whisper.cpp의 tiny 모델로 전사합니다. C 제어기가 목표 단어와 전사를 비교해 경보를 유지하거나 해제합니다. 두 모델 모두 Pi에서 실행합니다.")
    for i,(tag,left,model,out) in enumerate([("MediaPipe","640 × 480 영상","Face Landmarker","좌우 눈 감김 점수"),("음성 미션","3초 음성 녹음","Whisper tiny","인식한 영어 단어")]):
        y=220+i*193;s.text(66,y-24,220,42,tag,23,BLUE,True);rule(s,66,y+28,1148)
        s.text(66,y+45,285,62,left,30,bold=True);s.text(354,y+45,60,62,"→",35,BLUE)
        s.box(429,y+40,383,75,PALE);s.text(451,y+46,350,63,model,32,BLUE,True)
        s.text(833,y+45,60,62,"→",35,BLUE);s.text(907,y+45,320,62,out,30,bold=True)
    s.text(66,620,1140,38,"C 제어기는 눈 감김률에 따라 경보 단계를 정하고, 음성 미션에서는 인식 결과를 제시어와 비교합니다.",22,MUTED)
    slides.append(s)

    s=standard("최근 10초의 눈 감김률과 경보 단계",
        "한 프레임에서 양쪽 눈의 감김 점수가 모두 0.35 이상이면 눈을 감은 것으로 셉니다. 최근 10초 가운데 얼굴을 유효하게 관측한 시간만 분모에 넣고, 그중 눈을 감은 시간의 비율을 구합니다. 얼굴이 보이지 않거나 유효 관측이 5초가 안 되면 판정을 기다립니다. 30퍼센트부터는 주의음이 두 번 나고, 60퍼센트부터는 위험 미션으로 넘어갑니다. 첫 판정이 바로 위험이어도 사용자가 주의 신호를 먼저 들을 수 있도록 주의를 최소 1초 표시합니다.")
    s.text(66,182,1136,56,"눈 감김률(%) = 눈을 감은 시간 ÷ 유효 관측 시간 × 100",31,bold=True)
    s.text(66,246,1127,42,"왼눈과 오른눈의 감김 점수가 모두 0.35 이상이면 눈을 감은 것으로 판정합니다.",23,MUTED)
    for i,(range_,name,sound,col) in enumerate([("30% 미만","정상","녹색등 점등 · 무음",BLUE),("30% 이상 60% 미만","주의","황색등 점멸 · 550 Hz 경고음 2회","#995600"),("60% 이상","위험","적색등 점멸 · 경보음 반복 · 문제 제시","#B03336")]):
        x=66+i*389;s.box(x,333,363,5,col);s.text(x,360,370,42,range_,24,col,True)
        s.text(x,414,360,78,name,54,bold=True);s.text(x,512,376,43,sound,22)
    s.text(66,619,1148,41,"얼굴 미검출 또는 유효 관측 5초 미만  ·  LCD에 관측 상태 표시, 경고음 없이 대기",21,MUTED)
    slides.append(s)

    s=standard("라즈베리파이 5의 영상 처리 속도와 경보 지연 시간",
        "왼쪽은 초당 몇 프레임을 처리했는지, 오른쪽은 위험 조건을 충족한 프레임이 촬영된 뒤 경보음이 마이크에 잡힐 때까지 걸린 시간입니다. 카메라를 사용한 네 차례 시험에서 처리 속도는 24.59에서 25 FPS였습니다. 제안 때 목표는 10 FPS였습니다. 경보 지연 목표는 3초였고, 소리를 검출한 세 차례는 109에서 166밀리초였습니다. 나머지 한 차례는 첫 600밀리초 안에 검출되지 않았습니다. 이 수치는 주의 1초와 음악 경보를 적용하기 전, 같은 시험 버전에서 측정한 값입니다.")
    for x,head,big,unit,goal,desc in [(66,"카메라 영상 처리 속도","24.59–25.00","FPS","제안 목표   10 FPS 이상","카메라 입력으로 4회 측정"),(663,"위험 기준에 도달한 프레임 촬영부터 경보음 검출까지","109–166","ms","제안 목표   3초 이내","4회 중 3회 검출 · 1회는 600 ms 이내 미검출")]:
        s.box(x,224,549,5,BLUE);s.text(x,249,559,47,head,24,bold=True)
        s.text(x,324,555,101,big,68,BLUE,True);s.text(x+2,433,537,39,unit,26,BLUE,True)
        s.text(x,512,554,49,goal,28,bold=True);s.text(x,572,560,38,desc,19,MUTED)
    s.text(66,640,1140,34,"측정 버전 32013e9  ·  수학 미션 2회, 음성 미션 2회  ·  900 Hz 시험 경보음",18,MUTED)
    slides.append(s)

    s=standard("멀티태스킹 구조와 프로세스별 역할","추론이나 전사가 끝나기를 기다리는 동안에도 상태등은 깜빡여야 하고 리모컨도 입력을 받아야 합니다. 그래서 영상과 음성을 자식 프로세스로 분리했습니다. 영상 쪽 파이프로는 촬영 시각과 얼굴 유무, 눈 점수가 들어옵니다. 음성 쪽에서는 먼저 녹음 시작과 종료를 알리고, Whisper가 전사를 마치면 단어를 보냅니다. 메인 제어기는 poll로 파이프와 리모컨을 함께 확인하면서 LCD와 경보를 갱신합니다. 입력을 모으고 장치 상태를 바꾸는 곳은 C 제어기 한 곳입니다.")
    diagram_node(s,66,209,437,90,"Python 영상 프로세스","카메라 입력 · Face Landmarker 추론")
    diagram_node(s,66,381,437,90,"C 음성 프로세스","마이크 녹음 · whisper-cli 실행")
    diagram_node(s,66,562,437,76,"whisper-cli","영어 단어 전사")
    s.arrow(503,255,792,255,BLUE)
    s.text(531,212,251,37,"파이프 · 영상 분석 결과",20,BLUE,True)
    s.arrow(503,426,792,426,BLUE)
    s.text(517,379,270,38,"파이프 · 녹음 상태와 인식 결과",19,BLUE,True)
    s.arrow(154,471,154,561,BLUE)
    s.text(167,496,125,35,"녹음 WAV",19,MUTED)
    s.arrow(484,561,484,472,BLUE)
    s.text(307,496,173,35,"파이프 · 인식 단어",18,BLUE,True)

    s.box(793,209,406,262,BLUE)
    s.text(816,248,365,68,"C 메인 제어기",40,WHITE,True)
    s.text(817,350,357,42,"poll로 파이프와 IR 입력 처리",24,WHITE)
    s.arrow(996,471,996,561,BLUE)
    diagram_node(s,793,562,406,76,"장치 제어","LCD · 상태등 · 스피커")
    slides.append(s)

    s=standard("프로세스 간 파이프 통신","")
    stages=[(212,"영상 프로세스"),(491,"C 메인 제어기"),(805,"음성 프로세스"),(1100,"whisper-cli")]
    for x,name in stages:
        s.box(x-108,182,216,58,BLUE if x==491 else PALE)
        s.text(x-95,190,201,40,name,24,WHITE if x==491 else INK,True)
        s.box(x-1,240,2,372,LINE)
    s.arrow(212,327,490,327,BLUE)
    s.text(221,251,272,34,"얼굴 유무 · 좌우 눈 점수",20,BLUE,True)
    s.text(221,287,272,30,"촬영 시각 · 추론 완료 시각",18,MUTED)
    s.arrow(805,410,492,410,BLUE)
    s.text(519,359,277,38,"녹음 시작·종료 신호",22,BLUE,True)
    s.arrow(1100,490,806,490,BLUE)
    s.text(824,443,275,36,"영어 단어 전사 결과",22,BLUE,True)
    s.arrow(805,572,492,572,BLUE)
    s.text(519,523,278,36,"인식한 단어",22,BLUE,True)
    s.text(66,634,1150,43,"C 제어기는 눈 감김 점수로 경보 단계를 정하고, 녹음 상태와 인식 결과로 LCD·경보음 및 미션 해제를 제어합니다.",20,MUTED)
    slides.append(s)

    s=standard("통합 과정의 문제와 수정 사항","각 기능을 한 장치에 통합한 뒤에는 각 기능을 따로 시험했을 때 보이지 않던 문제가 나왔습니다. 첫째, 실제 두 회차에서 첫 판정부터 눈 감김률이 90퍼센트를 넘어서 주의음을 건너뛰었습니다. 위험 판정은 기억해 두되 주의를 최소 1초 거치도록 바꿨습니다. 둘째, 미션을 띄운 뒤에도 카메라가 계속 돌았습니다. 시험 입력으로 재현해 보니 2초 동안 추론이 50번 더 실행됐습니다. 그래서 미션 진입 때 영상 프로세스를 종료하고, 실물 음성 시험에서 정답 전까지 다시 뜨지 않는 것을 확인했습니다.")
    s.text(66,183,480,46,"발생한 문제",23,MUTED,True)
    s.text(655,183,550,46,"수정 사항",23,MUTED,True)
    for i,(issue,res,detail) in enumerate([
        ("첫 위험 판정에서 주의 경고음 누락","주의 단계 최소 1초 유지","위험 판정을 보존한 뒤 위험 미션으로 전환"),
        ("음성 미션 중에도 카메라 추론 지속","미션 진입 시 영상 프로세스 종료","정답 확인 후 카메라 감시 재개"),
        ("마이크 준비 전에 ‘녹음 중’ 표시","첫 음성 샘플 수신 후 준비 신호 전송","C 제어기가 준비 신호를 받으면 LCD에 표시")]):
        y=242+i*125;rule(s,66,y,1148)
        s.text(66,y+25,494,62,issue,28,bold=True)
        s.arrow(565,y+58,620,y+58,BLUE)
        s.text(655,y+12,548,46,res,26,BLUE,True)
        s.text(655,y+66,548,36,detail,21,MUTED)
    slides.append(s)

    s=Slide("실물 시연 영상",
        "이 영상은 팀에서 촬영한 실제 장치입니다. 카메라와 LCD가 붙은 본체, 경보를 내는 스피커를 함께 볼 수 있습니다. 위험 단계에 들어갔을 때 장치의 소리와 화면이 어떻게 바뀌는지 보시면 됩니다.",BLUE)
    s.text(66,77,610,45,"임베디드시스템 2조",25,WHITE,True)
    s.text(62,213,620,91,"실물 시연 영상",65,WHITE,True)
    s.text(68,341,586,53,"졸음 경보 작동 및 미션 수행",29,WHITE)
    s.box(67,473,403,73,WHITE);s.text(81,480,375,58,"▶   영상 재생    /    59초",29,BLUE,True,VIDEO)
    s.photo(682,92,525,525,"demo.jpg","팀 시연 영상으로 이동",(.21,.02,.79,.98),VIDEO)
    slides.append(s)

    s=standard("팀원별 담당 업무",
        "정선우는 얼굴 특징 추론과 스피커 제어를 맡았고, 구근호는 Whisper와 음성 미션을 구현하고 마이크와 케이스를 조립했습니다. 박성민은 리모컨 신호를 키에 매핑하고 곱셈 미션을 구현했습니다. 정지유는 최종 배선, C 메인 제어기와 LCD를 맡아 각 기능을 통합하고 Pi에서 실물 시험을 진행했습니다.")
    for i,(name,t) in enumerate([("정선우","Face Landmarker 기반 눈 감김 분석 · 스피커 제어"),("구근호","Whisper 기반 음성 미션 구현 · 음성 입력부 통합 및 장치 외함 제작"),("박성민","IR 리모컨 입력 처리 및 키 매핑 · 곱셈 미션 구현"),("정지유","시스템 통합 구현 · 회로도 구성")]):
        y=193+107*i;rule(s,66,y,1148);s.text(66,y+19,232,64,name,39,BLUE,True);s.text(308,y+22,910,59,t,28,bold=True)
    slides.append(s)

    s=standard("소스 코드 및 라즈베리파이 시험 기록",
        "구현 코드와 시험 로그는 팀의 embedded_system 저장소에서 볼 수 있습니다. C에는 메인 제어기와 단계 판정, 장치 제어, 음성 처리가 들어 있고, 파이썬은 영상 추론과 시험 도구에 사용했습니다. 저희가 만든 장치는 눈 감김을 발견하는 것에서 시작해 경보를 울리고, 실제 응답을 확인한 뒤 감시를 다시 시작하는 데까지 Pi 한 대에서 처리합니다.")
    s.photo(66,176,713,475,"repository.png","구현 저장소 첫 화면과 오른쪽 Languages 영역",link=SOURCE)
    s.text(814,185,394,52,"EmbeddedTeam02Org",26,MUTED)
    s.text(811,242,400,65,"embedded_system",36,BLUE,True,SOURCE)
    s.photo(813,339,390,146,"languages.png","구현 저장소 Languages 비율",link=SOURCE)
    s.text(813,530,402,45,"소스 코드  ↗",25,BLUE,True,SOURCE)
    s.text(813,586,402,43,"실측 보고서  ↗",25,BLUE,True,SOURCE+"/blob/main/results/REPORT.md")
    slides.append(s)

    s=standard("완성 장치의 외관과 내부 배선","이상으로 발표를 마치겠습니다. 감사합니다.")
    s.photo(66,186,558,415,"exterior.jpg","팀 완성품의 정면, 외장 마이크와 스피커",(.04,.16,.96,.86))
    s.photo(656,186,558,415,"interior.jpg","케이스를 연 상태의 제어 장치와 배선",(.02,.22,.98,.86))
    s.text(66,613,556,52,"장치 외관",28,BLUE,True)
    s.text(656,613,556,52,"케이스 내부 및 배선",28,BLUE,True)
    slides.append(s)
    return slides
