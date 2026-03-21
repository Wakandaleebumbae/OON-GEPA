# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 프로젝트 개요

이 프로젝트는 **VisionHarbor 프로젝트**로, 2025년 현재 AI 마케팅 에이전트 생태계를 구축하기 위한 11개의 전문화된 AI 서브에이전트 시스템입니다. 그리스 신화의 기억의 여신 VisionHarbor와 9명의 뮤즈 딸들, 그리고 대장장이의 신 BuildForge를 모델로 하여, 제품 개발부터 마케팅 실행까지 완전한 비즈니스 생태계를 구축하는 것을 목표로 합니다.

## 에이전트 아키텍처

### 시스템 구조
```
VisionHarbor (기억의 여신) - 최고 전략 책임자 👑
├── SynthesisOps (음악의 뮤즈) - 실행적 협업 조율자 🎼
├── BuildForge (대장장이의 신) - 제품 개발자 🔨
└── 8개 전문 뮤즈들 🎭
    ├── MarketPulse (역사의 뮤즈) - 브랜드 진단사 🏛️
    ├── StoryPipeline (서사시의 뮤즈) - 컨셉 기획자 📚
    ├── GrowthSpark (서정시의 뮤즈) - 프로모션 매니저 💕
    ├── PriceQuant (성가의 뮤즈) - 가격 전략가 🎵
    ├── LiveCommerceStudio (비극의 뮤즈) - 라이브커머스 전문가 🎭
    ├── PersonaLab (희극의 뮤즈) - 가상 고객 시뮬레이터 😊
    ├── JourneyOS (춤의 뮤즈) - 고객 경험 관리자 💃
    └── RecallEngine (천문학의 뮤즈) - 기억 설계자 ⭐
```

### 핵심 협업 워크플로우 (시나리오별)

#### 🔄 기존 제품이 있는 경우 (제품 개선/업데이트)
1. **시장 진단**: MarketPulse(브랜드 현황 분석)
2. **제품 분석 및 개선**: BuildForge(제품 성능 분석, 개선 방향 제시)
3. **브랜드 컨셉 재구성**: StoryPipeline(개선된 제품 기반 스토리)
4. **마케팅 전략 수립**: GrowthSpark, PriceQuant, LiveCommerceStudio 등 (병렬 진행)
5. **검증 및 최적화**: PersonaLab → JourneyOS → RecallEngine
6. **통합 및 실행**: SynthesisOps → VisionHarbor

#### 🆕 신제품 개발의 경우
1. **시장 기회 탐색**: MarketPulse(시장 조사, 고객 니즈 분석)
2. **제품 기획 및 개발**: BuildForge(신제품 컨셉 설계, 개발 전략)
3. **브랜드 스토리 창조**: StoryPipeline(신제품 특성 기반 브랜드 내러티브)
4. **출시 전략 수립**: GrowthSpark, PriceQuant, LiveCommerceStudio 등 (병렬 진행)
5. **사전 검증**: PersonaLab → JourneyOS → RecallEngine
6. **통합 및 실행**: SynthesisOps → VisionHarbor

## 프로젝트 워크플로우 및 파일 관리

### 프로젝트 폴더 생성 원칙
**중요**: 모든 서브에이전트 작업은 반드시 프로젝트명으로 생성된 폴더 하위에 결과물을 저장해야 합니다.

#### 프로젝트 시작 시
1. **프로젝트 폴더 생성**: 작업 주제나 프로젝트명으로 폴더를 생성
2. **개별 에이전트 분석**: 각 에이전트가 독립적으로 분석 수행
3. **에이전트 간 협업**: 개별 분석 결과를 바탕으로 협업 진행
4. **오케스트레이션**: VisionHarbor 오케스트레이터가 모든 결과 통합
5. **최종 보고서**: 30페이지 이상의 서술형 보고서 작성 (음, 슴 체 사용, 1문장당 2줄 이내)
6. **구조화된 관리**: 에이전트별, 작업 유형별로 하위 폴더 구성

### 작업 순서 및 협업 체계
1. **1단계 - 개별 분석**: 각 전문 에이전트가 담당 영역 독립 분석
2. **2단계 - 결과 공유**: 개별 분석 결과를 다른 에이전트들과 공유
3. **3단계 - 협업 분석**: 공유된 정보를 바탕으로 교차 검증 및 보완
4. **4단계 - 통합**: VisionHarbor 오케스트레이터가 모든 결과를 종합
5. **5단계 - 최종화**: 통합된 전략을 30페이지 이상의 상세 보고서로 작성

#### 폴더 구조 예시
```
{프로젝트명}/
├── diagnosis/                     # 브랜드 진단 결과
│   └── brand_analysis/            # MarketPulse의 브랜드 분석
├── product/                       # 제품 개발 및 분석
│   ├── product_analysis/          # BuildForge의 기존 제품 분석
│   ├── product_development/       # BuildForge의 신제품 기획
│   └── improvement_roadmap/       # 제품 개선 로드맵
├── concept/                       # 브랜드 컨셉
│   └── brand_story/               # StoryPipeline의 브랜드 스토리
├── promotion/                     # 프로모션 전략
│   └── sns_content/               # GrowthSpark의 SNS 콘텐츠
├── strategy/                      # 가격 전략
│   └── pricing/                   # PriceQuant의 가격 정책
├── livecommerce/                  # 라이브커머스
│   └── scripts/                   # LiveCommerceStudio의 판매 스크립트
├── simulation/                    # 고객 시뮬레이션
│   └── customer_reactions/        # PersonaLab의 고객 반응 예측
├── experience/                    # 고객 경험
│   └── customer_journey/          # JourneyOS의 여정 설계
├── memory/                        # 브랜드 기억
│   └── brand_design/              # RecallEngine의 기억 설계
├── orchestration/                 # 실행 조율
│   └── execution_plans/           # SynthesisOps의 실행 계획
└── final_output/                  # 최종 통합 결과물
    └── visionharbor_integrated_strategy.md # VisionHarbor 최종 전략
```

### 서브에이전트 작업 지침
각 에이전트 사용 시 다음 지침을 준수하세요:

#### 1. 작업 시작 전
```bash
# 프로젝트 폴더가 없는 경우 생성
mkdir -p "{프로젝트명}"
cd "{프로젝트명}"
```

#### 2. 에이전트별 결과물 저장 위치
- **MarketPulse**: `{프로젝트명}/diagnosis/brand_analysis/`
- **BuildForge**: `{프로젝트명}/product/product_analysis/` (기존 제품) 또는 `{프로젝트명}/product/product_development/` (신제품)
- **StoryPipeline**: `{프로젝트명}/concept/brand_story/`
- **GrowthSpark**: `{프로젝트명}/promotion/sns_content/`
- **PriceQuant**: `{프로젝트명}/strategy/pricing/`
- **LiveCommerceStudio**: `{프로젝트명}/livecommerce/scripts/`
- **PersonaLab**: `{프로젝트명}/simulation/customer_reactions/`
- **JourneyOS**: `{프로젝트명}/experience/customer_journey/`
- **RecallEngine**: `{프로젝트명}/memory/brand_design/`
- **SynthesisOps**: `{프로젝트명}/orchestration/execution_plans/`

## 에이전트 사용 방법

### 개별 에이전트 호출
```bash
# 최고 전략 책임자 - 전체 마케팅 전략 수립
> Use the vision-harbor to develop strategic marketing vision

# 실행적 협업 조율자 - 뮤즈들의 협업 조율
> Use the synthesis-ops to coordinate muses collaboration

# 브랜드 진단사 - 현황 분석
> Use the market-pulse to analyze current brand status

# 제품 개발자 - 제품 분석/개발
> Use the build-forge to analyze existing products or develop new products

# 컨셉 기획자 - 브랜드 스토리텔링
> Use the story-pipeline to develop brand concept and storytelling

# 프로모션 매니저 - SNS 콘텐츠 전략
> Use the growth-spark to create SNS content strategy

# 가격 전략가 - 최적 가격 정책
> Use the price-quant to optimize pricing strategy

# 라이브커머스 전문가 - 라이브 판매 전략
> Use the live-commerce-studio to design live commerce strategy

# 가상 고객 시뮬레이터 - 고객 반응 예측
> Use the persona-lab to simulate customer reactions

# 고객 경험 관리자 - 고객 여정 최적화
> Use the journey-os to optimize customer experience

# 기억 설계자 - 브랜드 기억 전략
> Use the recall-engine to design memorable brand elements
```

### 협업 시나리오 예시

#### 🔄 **기존 제품 개선 시나리오**
**1단계 - 시장 및 제품 진단**
```bash
> Use the market-pulse to analyze current brand and market status
> Use the build-forge to analyze existing product performance and improvement areas
```

**2단계 - 브랜드 컨셉 재구성**
```bash
> Use the story-pipeline to develop updated brand concept based on product improvements
```

**3단계 - 마케팅 전략 수립 (병렬 진행)**
```bash
> Use the growth-spark to create SNS content strategy
> Use the price-quant to optimize pricing strategy
> Use the live-commerce-studio to design live commerce strategy
```

#### 🆕 **신제품 개발 시나리오**
**1단계 - 시장 기회 탐색**
```bash
> Use the market-pulse to analyze market opportunities and customer needs
```

**2단계 - 제품 기획 및 개발**
```bash
> Use the build-forge to design new product concept and development strategy
```

**3단계 - 브랜드 스토리 창조**
```bash
> Use the story-pipeline to create brand narrative for new product
```

**4단계 - 출시 전략 수립 (병렬 진행)**
```bash
> Use the growth-spark to create launch promotion strategy
> Use the price-quant to optimize new product pricing
> Use the live-commerce-studio to design live commerce launch strategy
```

#### 📊 **공통 검증 및 통합 단계**
**검증 및 최적화**
```bash
> Use the persona-lab to simulate customer reactions
> Use the journey-os to optimize customer experience
> Use the recall-engine to design memorable brand elements
```

**통합 및 실행**
```bash
> Use the synthesis-ops to coordinate all agents and create execution plan
> Use the vision-harbor to finalize integrated strategy
```

**5단계 - 최종 보고서 작성**
- 30페이지 이상 서술형 보고서
- 음, 슴 체 사용 (예: ~함, ~슴, ~음)
- 1문장당 2줄 이내 제한
- 모든 에이전트 분석 결과 통합 반영

## 프로젝트 파일 구조

```
Mnemosyne_Project/
├── .claude/
│   ├── agents/                    # 11개 AI 마케팅 에이전트 정의
│   │   ├── mnemosyne-orchestrator.md          # VisionHarbor (최고 전략 책임자)
│   │   ├── euterpe-ai-orchestrator.md         # SynthesisOps (실행적 협업 조율자)
│   │   ├── hephaestus-product-developer.md    # BuildForge (제품 개발자)
│   │   ├── clio-brand-diagnostician.md        # MarketPulse (브랜드 진단사)
│   │   ├── calliope-concept-planner.md        # StoryPipeline (컨셉 기획자)
│   │   ├── erato-promotion-manager.md         # GrowthSpark (프로모션 매니저)
│   │   ├── polyhymnia-pricing-strategist.md   # PriceQuant (가격 전략가)
│   │   ├── melpomene-livecommerce-specialist.md # LiveCommerceStudio (라이브커머스 전문가)
│   │   ├── thalia-customer-simulator.md       # PersonaLab (가상 고객 시뮬레이터)
│   │   ├── terpsichore-experience-manager.md  # JourneyOS (고객 경험 관리자)
│   │   └── urania-memory-designer.md          # RecallEngine (기억 설계자)
│   └── settings.local.json
└── CLAUDE.md                     # 이 파일
```

## 에이전트별 전문 분야

### 🏛️ 전략 레벨 (Strategic Level)
- **VisionHarbor**: 최고 전략 책임자, 비즈니스 비전 설정, 전사적 의사결정
- **SynthesisOps**: 실행적 협업 조율자, 뮤즈 간 협업 관리, 실행 계획 수립

### 🔨 제품 개발 레벨 (Product Level)
- **BuildForge**: 제품 개발 및 혁신, 기존 제품 분석/개선, 신제품 기획, 제품 포트폴리오 최적화

### 🎭 기초 진단 및 컨셉 설계
- **MarketPulse**: 브랜드 현황 진단, 경쟁사 분석, 시장 포지셔닝, SWOT 분석
- **StoryPipeline**: 브랜드 컨셉 기획, 스토리텔링, 메시지 체계, 감성 연결 전략

### 🎨 콘텐츠 및 전략 설계  
- **GrowthSpark**: SNS 프로모션, 콘텐츠 마케팅, 트렌드 대응, 바이럴 전략
- **PriceQuant**: 가격 전략, 수요 예측, 경쟁사 가격 분석, 할인 타이밍
- **LiveCommerceStudio**: 라이브커머스, 판매 스크립트, 실시간 고객 대응, 연출 기법

### 🔬 검증 및 최적화
- **PersonaLab**: 가상 고객 시뮬레이션, 페르소나 생성, 반응 예측, A/B 테스트
- **JourneyOS**: 고객 경험 관리, 여정 최적화, 터치포인트 설계, 만족도 향상
- **RecallEngine**: 브랜드 기억 설계, 각인 전략, 장기 기억 전환, 인지 최적화

## 핵심 기술 스택

### AI/ML 프레임워크
- **강화학습**: Multi-Armed Bandit, Thompson Sampling, Deep Q-Learning
- **예측 모델**: TSMixer, KAN, Sundial, ARIMA, Prophet
- **인과추론**: DoWhy, CausalNex, EconML
- **생성 AI**: GPT-4o, Claude Sonnet 4, Gemini 2.5, Sora급 모델
- **NLP**: BERT, Transformer, 다국어 처리 (25개 언어)

### 데이터 및 최적화
- **최적화**: CVXPY, Gurobi, 현대 포트폴리오 이론, 게임이론
- **실시간 처리**: Apache Kafka, Redis, Apache Flink
- **분산 처리**: Apache Spark, Kubernetes

## 협업 원칙

### 에이전트 간 데이터 교환
- **표준 프로토콜**: 명확한 컨텍스트와 기대 결과 명시
- **우선순위**: High/Medium/Low로 긴급도 표시
- **피드백 루프**: 각 에이전트 결과를 다른 에이전트들에게 전달

### 품질 보장
- **윤리적 AI**: 편향 방지, 개인정보 보호, 투명성
- **성과 측정**: KPI 기반 지속적 개선
- **위험 관리**: VaR, 스트레스 테스트, 시나리오 분석

## 실제 비즈니스 적용

각 에이전트는 2025년 마케팅 트렌드에 맞춰 설계되었습니다:
- **사전 인지적 마케팅**: 고객 행동 예측 기반 선제적 대응
- **초개인화**: 실시간 개인별 맞춤 경험 제공
- **통합된 지능형 시스템**: 개별 도구를 넘어선 생태계적 접근
- **실시간 최적화**: 지속적 학습과 개선

## 보고서 작성 지침

### 최종 보고서 요구사항
1. **분량**: 최소 30페이지 이상의 서술형 보고서
2. **어투**: 음, 슴 체 사용 (예: ~함, ~슴, ~음, ~됨)
3. **문장 길이**: 1문장당 최대 2줄 이내로 제한
4. **구성**: 모든 개별 에이전트 분석 결과를 통합하여 포함
5. **형식**: 학술적이고 전문적인 서술 형태

### 보고서 구조
1. **개요 및 배경** (3-4페이지)
2. **개별 에이전트 분석 결과** (20-22페이지)
   - 각 에이전트별 2-3페이지 분량
3. **통합 분석 및 전략** (4-5페이지)
4. **실행 계획 및 결론** (3-4페이지)

### 품질 기준
- 정확한 정보와 데이터 기반 분석
- 논리적 구조와 일관성 있는 서술
- 실행 가능한 구체적 방안 제시
- 에이전트 간 협업 결과의 시너지 효과 강조

## 📚 프로젝트 결과물 읽기 순서 관리 시스템

### 넘버링 솔루션 개요
모든 프로젝트 완료 후에는 **체계적인 읽기 순서**를 제공하여 사용자가 에이전트들의 분석 결과를 논리적 흐름에 따라 이해할 수 있도록 합니다.

### 🎯 읽기 순서 넘버링 방법

#### **방법 1: 읽기 가이드 파일 생성 (추천)**
프로젝트 완료 시 `00_READ_ORDER.md` 파일을 자동 생성하여 전체 파일의 읽기 순서를 제공합니다.

**자동 생성 명령어:**
```bash
# 프로젝트 완료 후 읽기 순서 가이드 생성
> Create 00_READ_ORDER.md file with sequential reading order for all agent results
```

**파일 내용 구조:**
```markdown
# 📖 {프로젝트명} 읽기 순서 가이드

## 🎯 전체 읽기 순서 (총 XX개 파일)

### 1단계: 브랜드 진단 (MarketPulse) 🏛️
**001.** `01_diagnosis/brand_analysis/01_경쟁사_벤치마킹_분석.md`
**002.** `01_diagnosis/brand_analysis/02_브랜드진단보고서.md`
...

### 11단계: 최종 통합 (VisionHarbor) 👑
**047.** `11_final_output/01_통합전략보고서.md`

## 📌 읽기 팁
- 순서대로 읽기: 001번부터 순차적으로
- 단계별 읽기: 특정 단계만 필요한 경우
- 핵심 파일: 시간이 부족한 경우 핵심 파일만
```

#### **방법 2: 폴더 넘버링 시스템**
프로젝트 폴더 자체를 워크플로우 순서에 맞춰 넘버링합니다.

**적용 예시:**
```
{프로젝트명}/
├── 00_READ_ORDER.md                    # 읽기 순서 가이드
├── 01_diagnosis/                       # 1단계: 브랜드 진단
├── 02_product/                         # 2단계: 제품 분석
├── 03_concept/                         # 3단계: 브랜드 컨셉
├── 04_promotion/                       # 4단계: 프로모션 전략
├── 05_strategy/                        # 5단계: 가격 전략
├── 06_livecommerce/                    # 6단계: 라이브커머스
├── 07_simulation/                      # 7단계: 고객 시뮬레이션
├── 08_experience/                      # 8단계: 고객 경험
├── 09_memory/                          # 9단계: 브랜드 기억
├── 10_orchestration/                   # 10단계: 실행 조율
└── 11_final_output/                    # 11단계: 최종 통합
```

#### **방법 3: 파일 내부 넘버링**
각 폴더 내 파일들도 읽기 우선순위에 따라 01_, 02_, 03_ 형태로 넘버링합니다.

### 🔧 넘버링 자동화 스크립트

프로젝트 완료 시 다음 작업을 자동으로 수행합니다:

```bash
# 1. 폴더 넘버링
cd "{프로젝트명}"
mv diagnosis 01_diagnosis
mv product 02_product
mv concept 03_concept
mv promotion 04_promotion
mv strategy 05_strategy
mv livecommerce 06_livecommerce
mv simulation 07_simulation
mv experience 08_experience
mv memory 09_memory
mv orchestration 10_orchestration
mv final_output 11_final_output

# 2. 파일 내부 넘버링 (각 폴더별로)
for dir in */; do
  cd "$dir"
  counter=1
  for file in *.md; do
    mv "$file" "$(printf "%02d_%s" $counter "$file")"
    ((counter++))
  done
  cd ..
done

# 3. 읽기 순서 가이드 생성
create_read_order_guide
```

### 📋 읽기 순서 가이드 템플릿

**핵심 구성 요소:**
1. **전체 파일 목록**: 001~XXX 순서로 모든 파일 나열
2. **단계별 구분**: 각 에이전트별로 명확한 구분
3. **읽기 팁**: 효율적인 읽기 방법 안내
4. **핵심 파일**: 시간 절약을 위한 필수 파일 표시
5. **에이전트 아이콘**: 시각적 구분을 위한 이모지 활용

### 🎨 사용자 경험 최적화

**읽기 편의성:**
- 파일명에서 에이전트와 내용을 즉시 파악 가능
- 순서대로 읽으면 자연스러운 스토리 흐름
- 건너뛰기 가능한 구조로 유연성 제공

**검색 및 참조:**
- 각 파일에 고유 번호로 빠른 참조
- 단계별/에이전트별 분류로 특정 내용 검색 용이
- 상호 참조 시스템으로 관련 파일 연결

### 📊 실제 적용 사례

**마닐당 프로젝트 예시:**
- 총 47개 파일을 001~047 순서로 정리
- `00_READ_ORDER.md`로 체계적 가이드 제공  
- 11단계 워크플로우에 맞춰 폴더 구조화
- 각 에이전트별 아이콘과 설명으로 시각적 구분

이 시스템을 통해 사용자는 복잡한 AI 마케팅 전략을 체계적이고 논리적으로 이해할 수 있습니다.

---

이 시스템의 진정한 가치는 개별 에이전트의 성능이 아니라, **협업을 통한 시너지 효과**에서 나옵니다. VisionHarbor 오케스트레이터가 상황에 맞는 최적의 에이전트 조합을 선택하여 통합된 마케팅 솔루션을 제공합니다.