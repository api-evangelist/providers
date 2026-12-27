---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://boomtrain.com'', ''status'': 308, ''note'': ''declared website redirects to https://www.zetaglobal.com/athena/ — a different registrable domain (boomtrain.com -> zetaglobal.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/boomtrain/security/boomtrain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boomtrain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boomtrain.com
created: '2026-07-17'
description: BoomTrain was a machine-learning marketing technology startup that used AI to power personalized, cross-channel messaging (email, web, and push notifications) for brands, predicting individual content and send-time recommendations for each consumer. Backed by 500 Global (formerly 500 Startups) among others, BoomTrain raised roughly $15M before being acquired by Zeta Global in July 2017 (reportedly $35-40M), which folded its machine-learning, decisioning, and personalization technology into the Zeta Marketing Platform. The boomtrain.com domain now redirects to Zeta Global; there is no standalone BoomTrain developer portal, public API, or documentation surface. This profile is retained as a historical company record in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/boomtrain.png
layout: provider
modified: '2026-07-18'
name: BoomTrain
nav: Providers
network: true
overview: BoomTrain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Personalization, Machine Learning, and Artificial Intelligence.
random_paper: 11
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boomtrain/boomtrain-2026-07-25T203619.png
security:
- kind: domain-security
  name: BoomTrain Domain Security
  slug: boomtrain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: boomtrain
tags:
- Company
- Marketing
- Personalization
- Machine Learning
- Artificial Intelligence
- Email
- Customer Engagement
- Acquired
website: https://boomtrain.com
---
