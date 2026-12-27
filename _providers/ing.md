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
api_count: 1
apis:
- description: The ING Developer Portal provides a marketplace of APIs covering Open Banking (PSD2 Account Information and Payment Initiation), payments, and bank-as-a-service capabilities. Third-party providers can
  name: ING Developer Portal APIs
  slug: ing-developer-portal
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://ing.com/newsroom/news
- group: auth
  href: https://artifacts.apis.io/ing/security/ing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ing-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ing-bank
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ing
- group: company
  title: ''
  type: Website
  url: https://www.ing.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.ing.com/
- group: other
  title: ''
  type: Marketplace
  url: https://developer.ing.com/api-marketplace/marketplace
created: '2026-05-05'
description: A Dutch multinational banking and financial services corporation headquartered in Amsterdam. Provides retail banking, direct banking, commercial banking, and wholesale banking services to millions of customers across Europe and globally. Operates a public Developer Portal exposing Open Banking, PSD2, and payment-related APIs for third-party developers and fintech partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ing.png
layout: provider
modified: '2026-10-06'
name: ING
nav: Providers
network: true
overview: 'ING is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Banks, European Banking, Open Banking, and PSD2.


  ING''s developer surface includes engineering blog, developer portal, and 5 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.39
      facet: regulatory
      mean: 20.4
      score: 4.5
      weight: 0.15
    base: 8.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.27
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ing/ing-2026-06-20T183349.png
security:
- kind: domain-security
  name: ING Domain Security
  slug: ing-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ing
tags:
- Finance
- Banks
- European Banking
- Open Banking
- PSD2
website: https://www.ing.com/
---
