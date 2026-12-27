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
  href: https://artifacts.apis.io/homefirst/security/homefirst-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homefirst-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.homefirstindia.com/
- group: company
  title: ''
  type: Blog
  url: https://homefirstindia.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://homefirstindia.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://homefirstindia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homefirstindia.com/privacy
- group: commercial
  href: https://artifacts.apis.io/homefirst/terms/homefirst-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/homefirst-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/homefirst/privacy/homefirst-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/homefirst-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/homefirst/eligibility/homefirst-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/homefirst-eligibility.yml
created: '2026-07-17'
description: HomeFirst (Home First Finance Company India Limited) is an affordable-housing finance company headquartered in Mumbai, India, that provides home loans, self-construction and resale loans, loans against property, shop loans, and renovation/top-up loans to first-time and lower- to middle-income home buyers across India, marketing itself as "India's Home Loan Expert" with approval within 48 hours. It is a technology-led lender operating consumer-facing customer and connector portals and mobile apps, and is a publicly listed company backed by Bessemer Venture Partners. It was surfaced as a Bessemer portfolio company and added to the API Evangelist network; it publishes no public developer portal, API documentation, or machine-readable API artifacts at this time, so this profile captures its public web/identity and domain-security posture only.
image: https://homefirst-website-prod-mum.s3.ap-south-1.amazonaws.com/assets/images/icons/homeFirstLogo.svg
layout: provider
modified: '2026-07-19'
name: HomeFirst
nav: Providers
network: true
overview: 'HomeFirst is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Financial Services, Housing Finance, and Home Loans.


  HomeFirst''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homefirst/homefirst-2026-07-25T221405.png
security:
- kind: domain-security
  name: HomeFirst Domain Security
  slug: homefirst-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: homefirst
tags:
- Company
- Consumer
- Financial Services
- Housing Finance
- Home Loans
- Mortgage
- Lending
- India
- Fintech
website: https://www.homefirstindia.com/
---
