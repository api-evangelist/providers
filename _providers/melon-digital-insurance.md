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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://melon.sa/blog/
- group: auth
  href: https://artifacts.apis.io/melon-digital-insurance/security/melon-digital-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/melon-digital-insurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://melon.sa
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/melon-digital-insurance/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/MelonDigitalSA
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/melonsaudi/
- group: other
  title: ''
  type: Email
  url: mailto:info@melon.sa
created: '2026-07-17'
description: Melon is a digital-first insurance agency based in Saudi Arabia, building modern Insurtech products for individuals across the Kingdom. The company has received preliminary approval from the Saudi Insurance Authority (IA) to operate as a digital insurance agency, with final licensing pending, and is currently pre-launch ("launching soon"). Melon uses technology and AI to deliver transparent, fair pricing, simple policies, and a seamless, fully digital customer experience. It is backed by 500 Global. As of this enrichment pass, Melon publishes only a marketing landing page (melon.sa) with no public developer portal, API documentation, or machine-readable API surface.
image: https://melon.sa/favicon.png
layout: provider
modified: '2026-10-06'
name: Melon Digital Insurance
nav: Providers
network: true
overview: 'Melon Digital Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Digital Insurance, and Saudi Arabia.


  Melon Digital Insurance''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 16.6
      score: 2.8
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.21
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/melon-digital-insurance/melon-digital-insurance-2026-08-07T172450.png
security:
- kind: domain-security
  name: Melon Digital Insurance Domain Security
  slug: melon-digital-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: melon-digital-insurance
tags:
- Company
- Insurance
- Insurtech
- Digital Insurance
- Saudi Arabia
- Fintech
- Artificial Intelligence
website: https://melon.sa
---
