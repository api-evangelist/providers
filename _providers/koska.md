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
- group: auth
  href: https://artifacts.apis.io/koska/security/koska-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koska-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koska.jp
- group: other
  title: GenKan — cost management automation
  type: Product
  url: https://koska.jp
- group: other
  title: ながら記録 (Nagara Kiroku) — AI hands-free record keeping
  type: Product
  url: https://vscribe.koska.jp/
- group: company
  title: ''
  type: About
  url: https://koska.jp/info/
- group: company
  title: ''
  type: Blog
  url: https://vscribe.koska.jp/use-cases
- group: company
  title: ''
  type: News
  url: https://koska.jp/news/
- group: operate
  title: ''
  type: Support
  url: https://koska.jp/#contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://koska.jp/policy/
- group: agent
  href: https://artifacts.apis.io/koska/llms/koska-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koska-llms.txt
- group: other
  href: https://artifacts.apis.io/koska/privacy/koska-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/koska-privacy-policy.yml
created: '2026-07-17'
description: 'KOSKA Corporation (株式会社KOSKA) is a Tokyo-based manufacturing technology company, founded in October 2018, that applies cost accounting and IoT to the Japanese factory floor. Its flagship product GenKan (原価管理自動化サービス) automates cost management for high-mix low-volume manufacturers: RFID and power sensors installed on existing equipment capture work progress and consumption without changing operator behavior, then make processing cost, material cost, and electricity cost visible line by line, feeding real actual-cost figures and KPI setting back to the shop floor and management. A second product, ながら記録 (Nagara Kiroku / "vScribe"), is an AI record-keeping app for manufacturing, construction, and logistics sites — photograph a paper form and AI generates the input form, then operators record hands-free by speaking, with the AI parsing natural speech into structured records, inspections, and reports. KOSKA is led by CEO Kenichiro Sone (Forbes 30 Under 30 Asia 2021) and advised by
  Hiroshi Obata, former chair of the Japan Cost Accounting Association. As of this profile the company publishes no public developer API, SDK, or developer portal — it is a sensor-and-SaaS product company, not an API provider.'
image: https://koska.jp/static/b40c21d9df64d852e623c9c1daa4f44f/0a2f7/LOGO.png
layout: provider
modified: '2026-07-19'
name: Koska
nav: Providers
network: true
overview: 'Koska is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Cost Management, Cost Accounting, and Industrial IoT.


  Koska''s developer surface includes engineering blog, product news, support, and 8 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 9.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koska/koska-2026-07-25T224233.png
security:
- kind: domain-security
  name: Koska Domain Security
  slug: koska-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: koska
tags:
- Company
- Manufacturing
- Cost Management
- Cost Accounting
- Industrial IoT
- IoT
- RFID
- Artificial Intelligence
- Voice Recognition
- Manufacturing Execution
- Japan
website: https://koska.jp
---
