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
  href: https://artifacts.apis.io/tars/hosts/tars-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tars-hosts.yml
- group: build
  href: https://artifacts.apis.io/tars/packages/tars-packages.yml
  title: ''
  type: SDKs
  url: packages/tars-packages.yml
- group: build
  href: https://artifacts.apis.io/tars/packages/tars-packages.yml
  title: ''
  type: Packages
  url: packages/tars-packages.yml
- group: auth
  href: https://artifacts.apis.io/tars/security/tars-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tars-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wiyh.tars-ai.com/
created: '2026-12-24'
description: TARS (它石智航, also reported as TARS Robotics) is a Shanghai-based embodied AI company founded in February 2025 by former autonomous-driving leaders from Huawei and Baidu. It describes itself as a full-stack embodied intelligence company building physical-world AI foundation models, robot hardware and integrated AI products, and is backed by HongShan (HSG), Hillhouse, Lanchi Ventures and Qiming Venture Partners. Its website at tars-ai.com currently serves only a site-under-maintenance page and it publishes no public developer API documentation.
layout: provider
modified: '2026-12-24'
name: TARS
nav: Providers
network: true
overview: TARS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Embodied AI, Robotics, Artificial Intelligence, and Foundation Models.
random_paper: 2
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 5.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TARS Domain Security
  slug: tars-domain-security
  summary_line: TLSv1.3
slug: tars
tags:
- Company
- Embodied AI
- Robotics
- Artificial Intelligence
- Foundation Models
- China
website: https://wiyh.tars-ai.com/
---
