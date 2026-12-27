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
  url: https://www.leadstate.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leadstate.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leadstate.com/privacypolicy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reelprop
- group: agent
  href: https://artifacts.apis.io/leadstate-incorporated/llms/leadstate-incorporated-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadstate-incorporated-llms.txt
- group: auth
  href: https://artifacts.apis.io/leadstate-incorporated/security/leadstate-incorporated-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadstate-incorporated-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/leadstate-incorporated/terms/leadstate-incorporated-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leadstate-incorporated-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leadstate-incorporated/privacy/leadstate-incorporated-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leadstate-incorporated-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leadstate-incorporated/eligibility/leadstate-incorporated-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leadstate-incorporated-eligibility.yml
created: '2026-07-17'
description: Leadstate Incorporated is a New York City based real estate and design technology company, founded in 2021 and backed by 500 Global, that builds AI and AR tooling for how spaces are planned, developed, designed, and marketed. Its consumer-facing products are ReelProp, which turns static property photography and interior design sketches into marketing video reels, and RealMe In, which generates and manipulates 3D assets. The published product surface covers Photo-to-Video and Sketch-to-Video generation, CADgpt text-to-3D model generation, Image-to-3D asset conversion, and FloorPlan-to-3D visualization. As of this enrichment pass the company publishes no public developer portal, API reference, OpenAPI definition, SDK, or machine-readable developer surface of any kind, so this profile records verified company identity and web properties only.
image: https://www.leadstate.com/preview.jpg
layout: provider
modified: '2026-07-19'
name: Leadstate
nav: Providers
network: true
overview: Leadstate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Artificial Intelligence, and Generative Video.
random_paper: 6
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leadstate-incorporated/leadstate-incorporated-2026-07-25T224719.png
security:
- kind: domain-security
  name: Leadstate Domain Security
  slug: leadstate-incorporated-domain-security
  summary_line: TLSv1.3 · HSTS
slug: leadstate-incorporated
tags:
- Company
- Real Estate
- PropTech
- Artificial Intelligence
- Generative Video
- 3D Visualization
- Interior Design
website: https://www.leadstate.com/
---
