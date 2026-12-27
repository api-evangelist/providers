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
  url: https://feezback.com/blog/
- group: company
  title: ''
  type: Website
  url: https://feezback.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feezback.com/%d7%9e%d7%93%d7%99%d7%a0%d7%99%d7%95%d7%aa-%d7%a4%d7%a8%d7%98%d7%99%d7%95%d7%aa/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feezback.com/%d7%aa%d7%a0%d7%90%d7%99-%d7%a9%d7%99%d7%9e%d7%95%d7%a9/
- group: auth
  title: ''
  type: Compliance
  url: https://feezback.com/en/
- group: design
  href: https://artifacts.apis.io/feezback/conformance/feezback-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feezback-conformance.yml
- group: auth
  href: https://artifacts.apis.io/feezback/security/feezback-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feezback-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/feezback/terms/feezback-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/feezback-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/feezback/privacy/feezback-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/feezback-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/feezback/compliance/feezback-compliance.yml
  title: ''
  type: Attestations
  url: compliance/feezback-compliance.yml
- group: other
  href: https://artifacts.apis.io/feezback/eligibility/feezback-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/feezback-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/feezback/data-license/feezback-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/feezback-data-license.yml
created: '2026-07-17'
description: FeezBack is an Israeli open-banking fintech, founded in 2016, that builds the technological infrastructure and consumer products enabling financial players to compete in Israel's open-banking ecosystem. Its products cover account-to- account payment initiation (direct bank payments with no card-processing fees integrated into sales and point-of-sale flows), aggregated financial data for underwriting and risk assessment, and financial analysis for investment portfolio and risk allocation. FeezBack holds a Bank of Israel financial information service provider (AIS) license and a payment initiation (PIS) approval, and is ISO 27001 certified for information security. The company describes an API-based integration model for partners but publishes no public developer portal, API reference, or SDKs at this time.
image: https://feezback.com/wp-content/uploads/2025/02/logo-feezback.svg
layout: provider
modified: '2026-10-06'
name: FeezBack
nav: Providers
network: true
overview: 'FeezBack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Open Banking, Payments, and Payment Initiation.


  FeezBack''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 20.4
      score: 14.7
      weight: 0.15
    base: 15.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.69
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 14.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/feezback/feezback-2026-07-25T214329.png
security:
- kind: domain-security
  name: FeezBack Domain Security
  slug: feezback-domain-security
  summary_line: TLSv1.3 · DMARC
slug: feezback
tags:
- Company
- Fintech
- Open Banking
- Payments
- Payment Initiation
- Financial Data
- Israel
website: https://feezback.com/
---
