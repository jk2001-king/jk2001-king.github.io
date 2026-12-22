---
layout: post
title: "From navigation to execution uncertainty"
title_ko: "내비게이션에서 실행 불확실성 연구로"
date: 2026-12-22
category: Robotics
category_ko: 로보틱스
description: "A short research-direction note on why predicting a robot's actual response matters."
description_ko: "로봇의 실제 응답 예측이 중요한 이유와 현재 연구 방향을 정리합니다."
---

<div class="lang-en" markdown="1">
Robot navigation is not only about finding a collision-free route. The robot must also be able to execute it reliably under real mechanical and dynamic conditions.

Earlier work on caster-equipped mobility platforms and multi-steering path planning motivates a new question: can a robot infer its hidden execution state from recent commands and observations, then predict its future response and the confidence of that prediction?

The current Internal World Model research is at the preliminary validation stage. The longer-term interest is to connect execution feasibility to planning without losing the physical meaning provided by control theory.
</div>

<div class="lang-ko" markdown="1">
로봇 내비게이션은 충돌 없는 경로를 찾는 것뿐 아니라, 실제 기계적·동적 조건에서 그 경로를 안정적으로 실행하는 것까지 포함합니다.

캐스터가 있는 이동보조 플랫폼과 다중 조향 경로계획에 관한 기존 연구는 새로운 질문으로 이어집니다. 최근 명령과 관측으로부터 직접 관측하기 어려운 실행 상태를 추정하고 미래 응답 및 예측 신뢰도를 추정할 수 있을까요?

현재 Internal World Model은 사전 검증 단계입니다. 향후에는 제어 이론이 제공하는 물리적 해석을 유지하면서 실행 가능성에 대한 평가를 계획과 연결하는 방향에 관심을 가지고 있습니다.
</div>

