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
  href: https://artifacts.apis.io/juvo/security/juvo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juvo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/juvo/well-known/juvo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/juvo-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.juvo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.juvo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.juvo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.juvo.com/
- group: company
  title: ''
  type: Careers
  url: https://www.juvo.com/careers
- group: company
  title: ''
  type: Blog
  url: https://www.juvo.com/news-and-events
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/juvo
created: '2026-07-17'
description: Juvo is a San Francisco based fintech company, founded in 2014, that provides Financial Identity as a Service (FiDaaS). In partnership with mobile network operators, Juvo uses data science, machine learning, and game mechanics to analyze anonymous prepaid mobile subscriber behavior and build proprietary Identity Scores for the roughly 68% of adults worldwide who lack a formal credit history. Its Identity Stack exposes an API for carriers to derive customer analytics and insights, and powers airtime lending and cash-loan products. Juvo has built over 150 million financial profiles and works with operators and partners including Mastercard, Claro, T-Mobile, Vivo, and TIM across Latin America and beyond. Developer documentation is published on a Stoplight-hosted portal at developers.juvo.com.
image: https://cdn.prod.website-files.com/5f860f5be9fa8ab23a4a198f/5f860f5be9fa8a38c34a1ab3_Favicon_Juvologo_256px.png
layout: provider
modified: '2026-07-19'
name: Juvo
nav: Providers
network: true
overview: 'Juvo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Identity, Credit Scoring, and Financial Services.


  Juvo''s developer surface includes documentation, API reference, engineering blog, and 6 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.89
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 15.1
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.9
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
screenshot: https://apis.io/screenshots/juvo/juvo-2026-07-25T223348.png
security:
- kind: domain-security
  name: Juvo Domain Security
  slug: juvo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: juvo
tags:
- Company
- Fintech
- Financial Identity
- Credit Scoring
- Financial Services
- Mobile
- Underbanked
- Machine Learning
- Financial Inclusion
website: https://www.juvo.com/
---
