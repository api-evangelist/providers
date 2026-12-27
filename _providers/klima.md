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
- group: company
  title: ''
  type: Website
  url: https://klima.com/
- group: commercial
  title: ''
  type: LegalNotice
  url: https://klima.com/imprint/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getklima
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Klima_(application)
- group: other
  title: ''
  type: Acquisition
  url: https://www.wren.co/blog/wren-klima-acquisition
- group: agent
  href: https://artifacts.apis.io/klima/well-known/klima-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klima-well-known.yml
- group: auth
  href: https://artifacts.apis.io/klima/security/klima-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klima-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/klima/llms/klima-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klima-llms.txt
created: '2026-07-17'
description: Klima was a Berlin-based consumer climate-action company operated by Climate Labs GmbH, founded in 2019 by Markus Gilles, Jonas Brandau and Andreas Pursian-Ehrlich. Its mobile app let individuals calculate a personal carbon footprint from a lifestyle questionnaire, then offset those emissions through a subscription funding Gold Standard and Verified Carbon Standard projects, with in-app education and reduction tips layered on top. The company raised roughly USD 16.7M across a 2020 seed round and a EUR 10M 2022 Series A, backed by HV Capital, Keen Venture Partners, Headline, 468 Capital and Adjacent. Klima was acquired by Wren on April 30, 2025; klima.com is now a single-page wind-down notice and the company exposes no public API, developer portal, SDKs or machine-readable artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/klima.png
layout: provider
modified: '2026-07-19'
name: Klima
nav: Providers
network: true
overview: Klima is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Carbon Offsetting, Sustainability, and Consumer Applications.
random_paper: 6
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.77
  coverage:
    artifact_dirs: 5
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klima/klima-2026-07-25T223942.png
security:
- kind: domain-security
  name: Klima Domain Security
  slug: klima-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: klima
tags:
- Company
- Climate
- Carbon Offsetting
- Sustainability
- Consumer Applications
- Mobile
- Climate Tech
- Germany
- Acquired
website: https://klima.com/
---
