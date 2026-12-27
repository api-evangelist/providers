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
  type: Blog
  url: https://ssfcu.org/investments/articles
- group: start
  title: ''
  type: Login
  url: https://ssfcu.org/login
- group: auth
  href: https://artifacts.apis.io/security-service-fcu/security/security-service-fcu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/security-service-fcu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ssfcu.org/
- group: operate
  title: ''
  type: Support
  url: https://ssfcu.org/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ssfcu.org/enrollment/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ssfcu.org/account-services/disclosures-and-terms#privacy
- group: commercial
  href: https://artifacts.apis.io/security-service-fcu/terms/security-service-fcu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/security-service-fcu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/security-service-fcu/eligibility/security-service-fcu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/security-service-fcu-eligibility.yml
created: '2026-07-23'
description: 'Security Service Federal Credit Union (SSFCU), headquartered in San Antonio, Texas, is a member-owned, not-for-profit financial cooperative federally chartered and insured by the National Credit Union Administration (NCUA). It is one of the largest credit unions in the United States, serving members across Texas, Colorado, and Utah with consumer and business banking, deposit accounts, credit cards, auto and mortgage lending, and investment services through branches, online banking, and mobile apps. Its open-finance posture is the norm for a US credit union: there is no first-party public developer portal or downloadable API specification, and no public FDX or CFPB Section 1033 data-access API is documented. Consumer-permissioned account data is reachable only indirectly through third-party aggregators, and any API capability is delivered through its core banking provider rather than a self-serve developer program.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Security Service Federal Credit Union
nav: Providers
network: true
overview: 'Security Service Federal Credit Union is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Credit Union, and Open Finance.


  Security Service Federal Credit Union''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 13.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/security-service-fcu/security-service-fcu-2026-09-02T154721.png
security:
- kind: domain-security
  name: Security Service Federal Credit Union Domain Security
  slug: security-service-fcu-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: security-service-fcu
tags:
- Financial Services
- Banking
- United States
- Credit Union
- Open Finance
website: https://ssfcu.org/
---
