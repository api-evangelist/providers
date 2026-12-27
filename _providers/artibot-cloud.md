---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/artibot-cloud/llms/artibot-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artibot-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/artibot-cloud/hosts/artibot-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artibot-cloud-hosts.yml
- group: auth
  href: https://artifacts.apis.io/artibot-cloud/security/artibot-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artibot-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://artibot.cloud/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.artibot.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://www.artibot.cloud/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.artibot.cloud/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.artibot.cloud/
- group: operate
  title: ''
  type: Support
  url: https://www.artibot.cloud/support
- group: company
  title: ''
  type: Blog
  url: https://www.artibot.cloud/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.artibot.cloud/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.artibot.cloud/signup
- group: start
  title: ''
  type: Login
  url: https://www.artibot.cloud/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.artibot.cloud/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.artibot.cloud/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://www.artibot.cloud/roadmap
created: '2026-11-01'
description: 智匠云是面向具身智能的零代码云训练平台，无需 AI 背景与 GPU 硬件，用自然语言描述任务即可生成仿真场景、训练机器人技能并一键部署。支持机械臂、人形机器人等多种本体，覆盖智能制造、物流仓储、餐饮服务等场景。该平台为个人开发者、科研团队与职业院校提供机器人技能训练、仿真验证与部署服务，倡导零代码零硬件，训练你的专属机器人。核心技术涉及具身智能、机器人技能训练、机器人仿真、强化学习、遥操作数据采集、机械臂控制。
image: https://www.artibot.cloud/favicon.svg
layout: provider
modified: '2026-11-01'
name: 智匠云
nav: Providers
network: true
overview: '智匠云 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Robotics, Embodied AI, and Automation.


  智匠云''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 9 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 15.1
      score: 3.4
      weight: 0.15
    base: 13.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 13.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 26.7
    discoverability: 55.4
    operational_transparency: 2.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/artibot-cloud/artibot-cloud-2026-12-08T192855.png
security:
- kind: domain-security
  name: 智匠云 Domain Security
  slug: artibot-cloud-domain-security
  summary_line: TLSv1.3
slug: artibot-cloud
tags:
- Company
- Artificial Intelligence
- Robotics
- Embodied AI
- Automation
- Cloud
website: https://artibot.cloud/
---
