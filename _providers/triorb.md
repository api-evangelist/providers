---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 9
  name: TriOrb Agentic Access
  operation_count: 49
  slug: triorb-agentic-access
  summary_line: 49 operations · 28 acting · 9 human-in-the-loop
api_count: 2
apis:
- baseURL: http://{robotIp}:8080
  baseurl_source: declared
  description: '**複数 AMR の協調制御** 協調グループの作成・バインド・削除、協調リフトの昇降制御など、複数台 AMR の連携動作に関する API 群です。'
  name: TriOrb Collab API
  slug: triorb-collab-api
- baseURL: http://{robotIp}:8080
  baseurl_source: declared
  description: '**AMR 直接制御** モータ励磁の ON/OFF、相対位置指定での移動、相対速度（ジョグ走行）での移動など、自律移動を介さずに AMR を動かす手動制御系 API 群です。'
  name: TriOrb Control API
  slug: triorb-control-api
- baseURL: http://{robotIp}:8080
  baseurl_source: declared
  description: '**自律移動 / タスク実行** 絶対座標への単発移動、登録済みルート（タスク）の実行・停止・一時停止・再開、実行結果の取得を行います。'
  name: TriOrb Navigation API
  slug: triorb-navigation-api
- baseURL: http://{robotIp}:8080
  baseurl_source: declared
  description: '**ロボット状態の取得** バッテリ残量、電源電圧、モータ励磁・移動状態、エラー状態などの動作ステータスをビットフラグ付きで取得します。'
  name: TriOrb Status API
  slug: triorb-status-api
- baseURL: http://{robotIp}:8080
  baseurl_source: declared
  description: '**システム情報 / 管理** バージョン、エラー・警告一覧、ネットワーク情報の取得および再起動・シャットダウン・AMRパッケージ再起動などの管理系操作を行います。'
  name: TriOrb System API
  slug: triorb-system-api
- baseURL: http://{robotIp}:8080
  baseurl_source: declared
  description: '**自己位置推定 (VSLAM) 関連** 地図の一覧取得・読み込み・初期化、マップ固定モードの切替、使用カメラの選択、現在の推定位置の取得を行います。'
  name: TriOrb Vslam API
  slug: triorb-vslam-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/triorb/agentic-access/triorb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/triorb-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/triorb/rules/triorb-rules.yml
  title: ''
  type: Spectral
  url: rules/triorb-rules.yml
- group: design
  href: https://artifacts.apis.io/triorb/json-ld/triorb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/triorb-context.jsonld
- group: design
  href: https://artifacts.apis.io/triorb/vocabulary/triorb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/triorb-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/triorb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/triorb/data-model/triorb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/triorb-data-model.yml
- group: operate
  href: https://artifacts.apis.io/triorb/changelog/triorb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/triorb-changelog.yml
- group: design
  href: https://artifacts.apis.io/triorb/conventions/triorb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/triorb-conventions.yml
- group: auth
  href: https://artifacts.apis.io/triorb/authentication/triorb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/triorb-authentication.yml
- group: operate
  href: https://artifacts.apis.io/triorb/lifecycle/triorb-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/triorb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/triorb/lifecycle/triorb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/triorb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/triorb/errors/triorb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/triorb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/triorb/conformance/triorb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/triorb-conformance.yml
- group: other
  href: https://artifacts.apis.io/triorb/overlays/triorb-robot-controller-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/triorb-robot-controller-overlay.yaml
- group: other
  href: https://artifacts.apis.io/triorb/hosts/triorb-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/triorb-hosts.yml
- group: build
  href: https://artifacts.apis.io/triorb/integrations/triorb-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/triorb-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://triorb.co.jp
- group: auth
  href: https://artifacts.apis.io/triorb/security/triorb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triorb-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TriOrb-Inc
- group: operate
  title: ''
  type: Support
  url: https://triorb.co.jp/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://triorb.co.jp/faq/
- group: company
  title: ''
  type: Newsroom
  url: https://triorb.co.jp/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://triorb.co.jp/privacy/
- group: company
  title: ''
  type: Careers
  url: https://recruit.triorb.co.jp/
created: '2026-12-23'
description: 'TriOrb Inc. (株式会社TriOrb, Japan) is a mobility-platform robotics company that builds ball-driven omnidirectional mobile platforms: three spheres driven by three motors let a robot move freely in any direction, cross steps, gratings and rail grooves, position to the millimeter and carry heavy loads. Its solutions target factory production lines, including AMR transport without facility modification, multi-robot cooperative transport of long and heavy items in place of cranes and lifts, and mobile manipulator arms that dock precisely at equipment, toward reconfigurable production systems. TriOrb publishes open-source ROS 2 and robotics tooling on GitHub; no public web API is documented on its site.'
image: https://triorb.co.jp/wp/wp-content/uploads/2026/05/ogp.jpg
json_schemas:
- name: Body_group_create_collab_group_create_post
  property_count: 3
  slug: triorb-body-group-create-collab-group-create-post
- name: CollabBind
  property_count: 5
  slug: triorb-collab-bind
- name: FilePath
  property_count: 2
  slug: triorb-file-path
- name: RelativeVelocityRequest
  property_count: 3
  slug: triorb-relative-velocity-request
- name: RobotStatusResponse
  property_count: 9
  slug: triorb-robot-status-response
- name: TaskExecutionRequest
  property_count: 5
  slug: triorb-task-execution-request
jsonld:
- class_count: 39
  name: Triorb Context
  property_count: 70
  slug: triorb-context
layout: provider
modified: '2026-12-25'
name: TriOrb
nav: Providers
network: true
overview: 'TriOrb publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Collab API, Control API, Navigation API, and 3 more. Tagged areas include Company, Robotics, Autonomous Mobile Robots, Omnidirectional Mobility, and Manufacturing.


  The TriOrb catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TriOrb''s developer surface includes changelog, authentication, support, FAQ, and 20 more developer resources.'
plans:
- name: TriOrb Plans Pricing
  plan_count: 0
  slug: triorb-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: TriOrb Rate Limits
  slug: triorb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: TriOrb API Rules
  rule_count: 50
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 10
  slug: triorb-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.68
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 67.1
    developer_ergonomics: 27.3
    discoverability: 67.9
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TriOrb Authentication
  slug: triorb-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TriOrb Domain Security
  slug: triorb-domain-security
  summary_line: TLSv1.3
skill_count: 5
skills:
- name: triorb-check-robot-health
  slug: triorb-check-robot-health
  url: https://artifacts.apis.io/triorb/skills/triorb-check-robot-health.md
- name: triorb-collaborative-lift
  slug: triorb-collaborative-lift
  url: https://artifacts.apis.io/triorb/skills/triorb-collaborative-lift.md
- name: triorb-drive-to-pose
  slug: triorb-drive-to-pose
  url: https://artifacts.apis.io/triorb/skills/triorb-drive-to-pose.md
- name: triorb-load-map-and-localize
  slug: triorb-load-map-and-localize
  url: https://artifacts.apis.io/triorb/skills/triorb-load-map-and-localize.md
- name: triorb-run-navigation-task
  slug: triorb-run-navigation-task
  url: https://artifacts.apis.io/triorb/skills/triorb-run-navigation-task.md
slug: triorb
tags:
- Company
- Robotics
- Autonomous Mobile Robots
- Omnidirectional Mobility
- Manufacturing
- Factory Automation
- ROS 2
- Physical AI
- Japan
website: https://triorb.co.jp
---
