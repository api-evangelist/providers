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
  url: https://www.edmeinsurance.com
- group: company
  title: ''
  type: About
  url: https://www.edmeinsurance.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.edmeinsurance.com/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.edmeinsurance.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edmeinsurance.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.edmeinsurance.com/terms-of-usage
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/edme-insurance-brokers-ltd/
- group: auth
  href: https://artifacts.apis.io/edmeinsurance/security/edmeinsurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edmeinsurance-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/edmeinsurance/terms/edmeinsurance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/edmeinsurance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/edmeinsurance/privacy/edmeinsurance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edmeinsurance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/edmeinsurance/eligibility/edmeinsurance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/edmeinsurance-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/edmeinsurance/data-license/edmeinsurance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/edmeinsurance-data-license.yml
created: '2026-07-17'
description: Edme Insurance Brokers Ltd (formerly Aditya Birla Insurance Brokers, ABIBL) is an India-based composite insurance broker offering corporate, retail, and reinsurance solutions across 30+ industries including aviation, marine, energy, manufacturing, pharmaceuticals, technology, and the BFSI and FMCG sectors. The company provides tailored risk management, employee benefits, and claims advisory services, backed by digital customer portals for policy and claims management and employee benefits. Edme is a portfolio company of Norwest Venture Partners. This is a company profile in the API Evangelist network; Edme publishes no public developer program or API surface at this time.
image: https://www.edmeinsurance.com/assets/images/edme-logo-white.png
layout: provider
modified: '2026-07-19'
name: Edme Insurance Brokers
nav: Providers
network: true
overview: 'Edme Insurance Brokers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurance Brokerage, Reinsurance, and Risk Management.


  Edme Insurance Brokers'' developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edmeinsurance/edmeinsurance-2026-07-25T212856.png
security:
- kind: domain-security
  name: Edme Insurance Brokers Domain Security
  slug: edmeinsurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edmeinsurance
tags:
- Company
- Insurance
- Insurance Brokerage
- Reinsurance
- Risk Management
- Employee Benefits
- Corporate Insurance
- India
website: https://www.edmeinsurance.com
---
