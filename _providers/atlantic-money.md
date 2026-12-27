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
  url: https://atlantic.money/
- group: operate
  title: ''
  type: Support
  url: https://support.atlantic.money/
- group: company
  title: ''
  type: Blog
  url: https://news.atlantic.money/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atlantic.money/l/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atlantic.money/l/user-agreement
- group: start
  title: ''
  type: SignUp
  url: https://app.atlantic.money/
- group: auth
  href: https://artifacts.apis.io/atlantic-money/security/atlantic-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlantic-money-domain-security.yml
created: '2026-07-17'
description: Atlantic Money is a London-based fintech, founded in 2020 by Robinhood alumni and backed by Index Ventures, offering international money transfers at a flat GBP 3 fee with the live mid-market exchange rate and no FX markup. The service supports transfers across ten currencies with direct bank deposits and standard or express delivery, for both consumers and businesses, and is authorized and regulated by the UK FCA as a payment institution. Atlantic Money is a consumer- and business-facing mobile and web application; it publishes no public developer API, OpenAPI, or SDK surface, so this network profile is limited to company identity, website property links, and probed domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atlantic-money.png
layout: provider
modified: '2026-07-18'
name: Atlantic Money
nav: Providers
network: true
overview: 'Atlantic Money is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Money Transfer, Payments, and Foreign Exchange.


  Atlantic Money''s developer surface includes support, engineering blog, signup flow, and 4 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 19.5
      score: 11.9
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.48
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atlantic-money/atlantic-money-2026-07-25T201543.png
security:
- kind: domain-security
  name: Atlantic Money Domain Security
  slug: atlantic-money-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: atlantic-money
tags:
- Company
- Fintech
- Money Transfer
- Payments
- Foreign Exchange
- Remittances
- Financial Services
- FCA Regulated
website: https://atlantic.money/
---
