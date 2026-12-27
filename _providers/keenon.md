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
- group: other
  href: https://artifacts.apis.io/keenon/hosts/keenon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keenon-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keenon.com/en/privacy_policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.keenon.com/en/news
- group: auth
  href: https://artifacts.apis.io/keenon/security/keenon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keenon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.keenon.com/
coverage:
  checked: '2026-12-05'
  detail: No public API documentation or machine-readable contract was found on the provider's website or API host.
  evidence:
  - status: 404
    url: https://api.keenon.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-04'
description: Keenon Robotics Co., Ltd. develops and manufactures smart service robots for commercial and industrial use. Their portfolio includes humanoid robots, service robots for hospitality, retail, healthcare, and logistics, as well as AI-driven automation platforms. The company focuses on reliable hardware, advanced perception, and seamless integration with enterprise systems, aiming to improve operational efficiency and user experience across various sectors worldwide.
image: https://storage.keenon.cn/assets/site/keenon-static/static.keenon.com/assets/images/common/ogLogo.jpg
layout: provider
modified: '2026-12-04'
name: Keenon
nav: Providers
network: true
overview: Keenon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Service Robots, Automation, and Artificial Intelligence.
random_paper: 0
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keenon/keenon-2026-12-08T222553.png
security:
- kind: domain-security
  name: Keenon Domain Security
  slug: keenon-domain-security
  summary_line: TLSv1.2 · DMARC
slug: keenon
tags:
- Company
- Robotics
- Service Robots
- Automation
- Artificial Intelligence
- Frontier Tech
- Delivery Robots
- Hardware
- Embodied AI
website: https://www.keenon.com/
---
