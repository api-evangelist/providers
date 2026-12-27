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
  href: https://artifacts.apis.io/vesta/security/vesta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vesta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vesta.com
- group: company
  title: ''
  type: Blog
  url: https://www.vesta.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vesta.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vesta.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.vesta.com/careers
- group: company
  title: ''
  type: Newsroom
  url: https://www.vesta.com/newsroom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usevesta
- group: other
  href: https://artifacts.apis.io/vesta/privacy/vesta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vesta-privacy-policy.yml
created: '2026-07-17'
description: Vesta is an AI-native mortgage Loan Origination System (LOS) — a modern, open system-of-record platform that orchestrates the loan manufacturing process through configurable software workflows and AI agents that run real loans end to end. Founded in 2020 by former Blend employees Mike Yu and Devon Yang and headquartered in San Francisco, Vesta gives mortgage lenders a cloud, API-and-integration-friendly LOS to replace legacy origination systems, connecting to the broader mortgage technology ecosystem. The company raised an Andreessen Horowitz (a16z)-led Series A. Vesta sells to lenders through a demo/partner-signup enterprise motion and does not currently expose a public self-serve developer API, portal, or documentation surface.
image: https://cdn.prod.website-files.com/659b0bff5243ed5b2c8a41a3/65dec6b5bf60c6a6b705ee30_Favicon%20250x250.png
layout: provider
modified: '2026-07-21'
name: Vesta
nav: Providers
network: true
overview: 'Vesta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Lending, Loan Origination System, and Fintech.


  Vesta''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.66
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vesta/vesta-2026-09-02T165816.png
security:
- kind: domain-security
  name: Vesta Domain Security
  slug: vesta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vesta
tags:
- Company
- Mortgage
- Lending
- Loan Origination System
- Fintech
- Financial Services
- AI Agents
- Real Estate
website: https://www.vesta.com
---
