---
layout: page
title: Work
title_ko: 연구와 작업
code: "02"
eyebrow: RESEARCH / SYSTEMS / EXPERIMENTS
eyebrow_ko: RESEARCH / SYSTEMS / EXPERIMENTS
description: A work index rather than a portfolio gallery — the problems, platforms, and engineering threads I am actively building around.
description_ko: 포트폴리오 갤러리보다 실제로 진행 중인 문제, 플랫폼, 실험과 엔지니어링 흐름을 기록하는 작업 인덱스입니다.
permalink: /projects/
---

<div class="lang-en">
<section class="work-dossier" id="patient-transfer">
  <div class="work-dossier-code">W.01 / ACTIVE</div>
  <div class="work-dossier-main">
    <h2>Patient-transfer mobile platform</h2>
    <p class="work-dossier-question">How should a dual steer-drive platform with passive casters begin moving when its initial mechanical state is unfavorable?</p>
    <p>Current focus: initial steering state, caster alignment, direction selection, steering timing, feasible initial curvature, path deviation, jerk, and stable recovery.</p>
  </div>
  <div class="work-dossier-meta"><span>Navigation</span><span>Control</span><span>State estimation</span><span>ROS 2</span></div>
</section>

<section class="work-dossier" id="prediction">
  <div class="work-dossier-code">W.02 / 2026</div>
  <div class="work-dossier-main">
    <h2>Autonomous-driving trajectory prediction</h2>
    <p class="work-dossier-question">Predicting long-horizon future motion of dynamic agents from short history and HD-map context.</p>
    <p>Competition work around data pipelines, baseline reproduction, model development, evaluation, and efficient training on an RTX 3090 server.</p>
  </div>
  <div class="work-dossier-meta"><span>Trajectory prediction</span><span>Deep learning</span><span>HD map</span><span>Motion forecasting</span></div>
</section>

<section class="work-dossier" id="navigation-stack">
  <div class="work-dossier-code">W.03 / SYSTEM</div>
  <div class="work-dossier-main">
    <h2>3D LiDAR navigation stack</h2>
    <p class="work-dossier-question">Connecting 3D mapping and localization to reliable 2D navigation on real robots.</p>
    <p>GLIM mapping, FAST-LIO2 localization, PCD-to-occupancy-map conversion, TF, Nav2 costmaps, planners, controllers, and field validation.</p>
  </div>
  <div class="work-dossier-meta"><span>GLIM</span><span>FAST-LIO2</span><span>Nav2</span><span>LiDAR</span></div>
</section>

<section class="work-dossier" id="robot-systems">
  <div class="work-dossier-code">W.04 / LAB</div>
  <div class="work-dossier-main">
    <h2>Robot systems & embedded integration</h2>
    <p class="work-dossier-question">The engineering layer that decides whether a robotics algorithm ever reaches the floor.</p>
    <p>Motor drivers, CAN communication, Jetson systems, sensors, Docker environments, remote development, and practical robot bring-up.</p>
  </div>
  <div class="work-dossier-meta"><span>CAN</span><span>Jetson</span><span>Sensors</span><span>Linux</span></div>
</section>

<div class="work-note">This index is intentionally alive. Projects can split into papers, merge into systems, or disappear when the experiment says they should.</div>
</div>

<div class="lang-ko">
<section class="work-dossier">
  <div class="work-dossier-code">W.01 / ACTIVE</div>
  <div class="work-dossier-main">
    <h2>환자 이송 모바일 플랫폼</h2>
    <p class="work-dossier-question">초기 기계 상태가 불리한 상황에서 passive caster를 가진 dual steer-drive 플랫폼은 어떻게 안정적으로 움직임을 시작해야 할까?</p>
    <p>현재는 초기 조향 상태, caster 정렬, 주행 방향 선택, 조향 타이밍, 초기 곡률 실행 가능성, 경로 편차, jerk, 안정적인 복구 동작을 중심으로 연구하고 있습니다.</p>
  </div>
  <div class="work-dossier-meta"><span>Navigation</span><span>Control</span><span>State estimation</span><span>ROS 2</span></div>
</section>

<section class="work-dossier">
  <div class="work-dossier-code">W.02 / 2026</div>
  <div class="work-dossier-main">
    <h2>자율주행 궤적 예측</h2>
    <p class="work-dossier-question">짧은 과거 움직임과 HD map 문맥을 바탕으로 주변 동적 객체의 장기 미래 궤적을 예측합니다.</p>
    <p>대회 환경을 기준으로 데이터 파이프라인 구축, baseline 재현, 모델 개발, 평가, RTX 3090 서버에서의 효율적인 학습 환경을 다룹니다.</p>
  </div>
  <div class="work-dossier-meta"><span>Trajectory prediction</span><span>Deep learning</span><span>HD map</span><span>Motion forecasting</span></div>
</section>

<section class="work-dossier">
  <div class="work-dossier-code">W.03 / SYSTEM</div>
  <div class="work-dossier-main">
    <h2>3D LiDAR 내비게이션 스택</h2>
    <p class="work-dossier-question">3D mapping과 localization을 실제 로봇의 안정적인 2D navigation으로 연결하는 시스템을 구성합니다.</p>
    <p>GLIM mapping, FAST-LIO2 localization, PCD-to-occupancy-map 변환, TF, Nav2 costmap, planner, controller와 실제 주행 검증을 포함합니다.</p>
  </div>
  <div class="work-dossier-meta"><span>GLIM</span><span>FAST-LIO2</span><span>Nav2</span><span>LiDAR</span></div>
</section>

<section class="work-dossier">
  <div class="work-dossier-code">W.04 / LAB</div>
  <div class="work-dossier-main">
    <h2>로봇 시스템 및 임베디드 통합</h2>
    <p class="work-dossier-question">좋은 로봇 알고리즘이 실제 바닥 위에서 움직이기 위해 필요한 시스템 엔지니어링을 다룹니다.</p>
    <p>모터 드라이버, CAN 통신, Jetson 시스템, 센서, Docker 환경, 원격 개발, 실제 로봇 bring-up과 시스템 통합을 기록합니다.</p>
  </div>
  <div class="work-dossier-meta"><span>CAN</span><span>Jetson</span><span>Sensors</span><span>Linux</span></div>
</section>

<div class="work-note">이 인덱스는 완성된 포트폴리오가 아니라 계속 변하는 작업 기록입니다. 프로젝트가 논문으로 분리되거나 다른 시스템과 합쳐질 수도 있고, 실험 결과에 따라 사라질 수도 있습니다.</div>
</div>
