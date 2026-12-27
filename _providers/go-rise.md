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
  href: https://artifacts.apis.io/go-rise/security/go-rise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/go-rise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gorise.co
- group: company
  title: ''
  type: Blog
  url: https://www.gorise.co/our-story/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.gorise.co/rise_contact.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gorise.co/rise_terms_condition.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gorise.co/rise_privacy_policy.php
- group: commercial
  href: https://artifacts.apis.io/go-rise/terms/go-rise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/go-rise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/go-rise/privacy/go-rise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/go-rise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/go-rise/eligibility/go-rise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/go-rise-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/go-rise/data-license/go-rise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/go-rise-data-license.yml
created: '2026-07-17'
description: Rise (gorise.co) is a Dubai-based fintech platform that gives migrant workers control over their finances across both their home and host countries. Through a mobile app for iOS and Android, Rise offers bank accounts, insurance, savings and investment options, "Pay Later" installment services, and remittance and money-transfer capabilities. The company partners with regulated financial institutions including United Arab Bank and insurance providers such as AXA Gulf, and is headquartered in DMCC, Jumeirah Lakes Towers, Dubai, UAE. Rise is a portfolio company of 500 Global and has raised funding led by MEVP. This is a consumer financial-services product with no public developer/API surface at the time of enrichment.
image: https://www.gorise.co/images/favicon.png
layout: provider
modified: '2026-07-19'
name: Go Rise
nav: Providers
network: true
overview: 'Go Rise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Financial Services, and Remittances.


  Go Rise''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 16.6
      score: 7.7
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.39
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/go-rise/go-rise-2026-07-25T215952.png
security:
- kind: domain-security
  name: Go Rise Domain Security
  slug: go-rise-domain-security
  summary_line: TLSv1.3
slug: go-rise
tags:
- Company
- Fintech
- Banking
- Financial Services
- Remittances
- Migrant
- Insurance
- Mobile
website: https://gorise.co
---
