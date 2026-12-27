---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://pellego.com
- group: start
  title: ''
  type: SignUp
  url: https://app.pellego.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.pellego.com/login
- group: auth
  href: https://artifacts.apis.io/pellego/security/pellego-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pellego-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.davinci.pellego.com/static/resources/TermsofService.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pellego.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/pellego/terms/pellego-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pellego-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pellego/privacy/pellego-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pellego-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pellego/eligibility/pellego-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pellego-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pellego/data-license/pellego-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pellego-data-license.yml
created: '2026-07-17'
description: Pellego is a real estate technology and brokerage platform serving real estate professionals including agents, contractors, flippers, landlords, lenders, and wholesalers. It offers property analysis software (comparable sales analysis, rehab calculators, and investment filtering), a 100% commission brokerage for agents who hang their license, an agent marketplace connecting investors with experienced agents, and deal discovery for flips, rentals, and assumable loans. Surfaced as a 500 Global portfolio company and added to the API Evangelist network. No public API surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pellego.png
layout: provider
modified: '2026-07-20'
name: Pellego
nav: Providers
network: true
overview: 'Pellego is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Brokerage, and Real Estate Investment.


  Pellego''s developer surface includes signup flow and 9 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pellego/pellego-2026-09-02T150949.png
security:
- kind: domain-security
  name: Pellego Domain Security
  slug: pellego-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pellego
tags:
- Company
- Real Estate
- PropTech
- Brokerage
- Real Estate Investment
- Property Analysis
website: https://pellego.com
---
