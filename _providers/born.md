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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.born.com/
- group: company
  title: ''
  type: Press
  url: https://www.born.com/press
- group: company
  title: ''
  type: Careers
  url: https://join.com/companies/slay
- group: auth
  href: https://artifacts.apis.io/born/security/born-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/born-domain-security.yml
created: '2026-07-17'
description: 'Born (formerly Slay) is a Berlin-based consumer AI company founded in 2022 by Fabian Kamberi (CEO), Jannis Ringwald, and Stefan Quernhorst. Born builds AI characters and companions designed for shared, social experiences rather than isolating one-to-one chatbots. Its flagship product Pengu is a co-parented virtual pet with more than 15 million registered users, and the company is expanding into a multi-character platform called Friends and a photorealistic voice-and-video companion experience called Life. Since 2022 Born has launched five consumer social apps that reached #1 globally on the App Store. It raised a $15M Series A in September 2025 (participants include Accel, Tencent, and Laton Ventures), bringing total funding to roughly $25M. Born is a consumer mobile-app maker and publishes no public developer API, SDK, or documentation surface at this time.'
image: https://framerusercontent.com/images/ezC0QintlpBkhhMKBBlJeffL12U.png
layout: provider
modified: '2026-07-18'
name: Born
nav: Providers
network: true
overview: Born is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Artificial Intelligence, AI Companion, and Mobile App.
random_paper: 33
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.22
      facet: regulatory
      mean: 17.9
      score: 3.1
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.78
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/born/born-2026-07-25T203641.png
security:
- kind: domain-security
  name: Born Domain Security
  slug: born-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: born
tags:
- Company
- Consumer
- Artificial Intelligence
- AI Companion
- Mobile App
- Social
- Gaming
website: https://www.born.com/
---
