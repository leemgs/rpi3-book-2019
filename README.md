<p align="center">
  <img src="assets/repo-logo.svg" alt="rpi3-book-2019 logo" width="100%">
</p>

# 따라해 보는 라즈베리파이3 활용 예제

과거에는 소프트웨어 개발자들이 소프트웨어에 관련된 개발을 주로 해왔기 때문에 깊이 있는 하드웨어 지식이 필요하지 않았다. 그러나 최근에 소프트웨어를 탑재하는 하드웨어의 범위가 넓어지면서 소프트웨어 개발자도 하드웨어 지식을 알고 있어야 하드웨어를 효과적으로 제어할 수 있는 소프트웨어를 개발할 수 있게 되었다. 최근에 소프트웨어 개발자들이 쉽게 접할 수 있는 개발 보드들(예제: 라즈베리파이, 아두이노(Arduino), UDOO 등) 이 출시되었다. 

이러한 하드웨어들의 중심에 라즈베리파이가 있다. 라즈베리파이는 영국 잉글랜드의 라즈베리파이 재단이 학교와 개발도상국에서 기초 컴퓨터 과학의 교육을 증진시키기 위해 개발한 신용카드 크기의 싱글 보드 컴퓨터이다. 그리고, 라즈베리파이를 만든 라즈베리파이 재단은 재단의 CEO인 에벤 업톤(Eben Christopher Upton)과 다른 공동설립자들이 교사, 대학교, 그리고 아이들에게 컴퓨터에 대한 영감을 주려고 노력하는 컴퓨터 열광자들을 모아 만든 곳이다. 라즈베리파이는 비 영리적인 목적을 추구하고 있기 때문에 저비용으로 자신의 임베디드(Embeded) 솔루션을 만들려고 하는 학생, 개발자, Start-up(초보) 에게 매우 인기가 많다. www.raspberrypi.org 웹사이트에서 무료로 많은 정보들을 접할 수 있다. 

 
![IoT Proejct with RPi3](rpi3-proejct-example.png)

## 저장소 소개

이 저장소는 책 "따라해 보는 라즈베리파이3 활용 예제"(2019)의 장(chapter)별 예제 소스와 자료를 모아 둔 곳이다.
별도의 빌드 시스템이나 패키지 설정은 없으며, 각 예제 파일을 라즈베리파이(또는 PC)에서 직접 실행하는 방식이다.

## 디렉터리 구성

| 경로 | 내용 |
|---|---|
| `chapter01/` | 라즈베리파이 설치·원격 접속(Etcher, MobaXterm, VNC 등) 참조 사이트와 부품 쇼핑몰 목록 (`README.md`) |
| `chapter02/` | 파이썬 기초 예제: `lib-path.py`(sys.path), `readline-test.py`, `readlines-test.py`(파일 읽기), `run-module.py.py`(명령행 인자) |
| `chapter03/` | 배시(bash) 셸 스크립트 기초 예제: 변수(`variable.sh`, `export-mytest.sh`, `var_type_test.sh`), 배열(`array_test.sh`), 조건문(`if_test.sh`, `case_test.sh`), 반복문(`for_test.sh`), 함수(`function.sh`), 출력·주석(`hello.sh`, `comment.sh`) |
| `chapter04/` | 온습도 센서용 `Adafruit_Python_DHT-master.zip` 라이브러리, 경보음 파일 `police_s.wav` |
| `chapter05/` | 응용 예제: PyQt4 + espeak 말하는 알람시계(`alarm.py`, `alarm.ui`), OpenCV 미소 인식(`smile_detection/`), 1-Wire 온도센서 값을 MySQL에 저장·차트로 표시(`temperature_save.php`, `temperature_display.php`), OpenWeatherMap 날씨 표시(`weather-station.php`), `openvino-pi-object-detection.zip` |
| `chapter06/6-1/` | Google Assistant 라이브러리 + GPIO(25번 핀) LED 연동 예제 (`main.py/main.py`), 오디오 설정 `chapter06/asound.conf` |
| `chapter06/6-2/` | TensorFlow 소스 압축본 (`github-b0noI-tensorflow-master.zip`) |
| `chapter06/6-3/` | TensorFlow 객체 인식(`Object_detection_picamera.py`), 반려동물 감지기(`Pet_detector.py`), `card_model.zip` |
| `chapter06/6-4/` | Movidius NCS 기반 보안 카메라(`security_cam*.py`, `security-picam.py`), LoRa 송수신(`Tegwyns_LoRa_Beacon.py`, `LORAWAN_RECEIVER_06.ino`, `pySX127x-master.tar.gz`, `rpi-lora-tranceiver-master.zip`), PCB/거버 파일 |

`chapter05`, `chapter06`의 일부 예제(알람시계, TensorFlow 객체 인식, Pet Detector, Movidius 보안 카메라 등)는 파일 머리말에 적힌 원저자의 공개 예제를 가져온 것이다.

## 요구 사항

- Raspberry Pi 3 + Raspbian(Raspberry Pi OS), Python 3, bash
- 예제별 추가 패키지(각 파일의 `import` 참고)
  - `chapter05/alarm.py`: PyQt4, python-espeak
  - `chapter05/smile_detection/`: OpenCV(`cv2`), numpy
  - `chapter05/*.php`: 웹 서버 + PHP(mysqli, curl 확장), MySQL/MariaDB(`rpi` 데이터베이스, `temperature` 테이블), 1-Wire 온도센서(DS18B20 등)
  - `chapter06/6-1`: `google-assistant-library`, `google-auth`, `RPi.GPIO`
  - `chapter06/6-3`: TensorFlow Object Detection API, `picamera`, OpenCV (Pet_detector는 Twilio)
  - `chapter06/6-4`: Movidius NCSDK(`mvnc`), OpenCV, pySX127x(LoRa)

## 실행 방법

```bash
# 2장: 파이썬 예제 (파일 경로 D:/myfile.txt 는 실행 환경에 맞게 수정)
python3 chapter02/lib-path.py
python3 chapter02/run-module.py.py https://www.raspberrypi.org

# 3장: 셸 스크립트 예제 (variable.sh 는 자신의 폴더에 있는 export-mytest.sh 를 호출)
bash chapter03/hello.sh
bash chapter03/variable.sh
bash chapter03/for_test.sh

# 5장: 미소 인식 (haarcascade XML 파일이 있는 폴더에서 실행, ESC/q 로 종료)
(cd chapter05/smile_detection && python3 smile_detection.py)

# 6장: Google Assistant + LED (OAuth2 인증 정보 파일 경로 지정)
python3 chapter06/6-1/main.py/main.py --credentials ~/.config/google-oauthlib-tool/credentials.json
```

`chapter03/if_test.sh`는 책 본문의 생략 부분을 채운 실행 가능한 조건문 예제이다.

## 설정

- `chapter05/temperature_save.php`, `temperature_display.php`: `$mysql_host`, `$mysql_user`, `$mysql_db` 를 자신의 DB 계정에 맞게 수정한다. DB 비밀번호는 파일에 쓰지 않고 웹 서버의 환경 변수 `MYSQL_PASSWORD`로 지정한다.
- `chapter05/weather-station.php`: `$apiKey`(OpenWeatherMap API key), `$cityId` 를 입력한다.
- `chapter06/6-3/Pet_detector.py`: 환경 변수 `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `MY_DIGITS`, `TWILIO_DIGITS` 를 사용한다.
- `chapter06/asound.conf`: 마이크(`hw:1,0`)/스피커(card 0) ALSA 설정 예시.

## 테스트

자동화된 테스트는 없다. 문법 확인은 다음과 같이 할 수 있다.

```bash
python3 -m py_compile chapter02/*.py chapter05/smile_detection/*.py
for script in chapter03/*.sh; do bash -n "$script" || exit 1; done
php -l chapter05/temperature_display.php
```
