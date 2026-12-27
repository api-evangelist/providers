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
  url: https://www.flow48.com/blog
- group: company
  title: ''
  type: Website
  url: https://flow48.com
- group: start
  title: ''
  type: SignUp
  url: https://ssob.flow48.com
- group: operate
  title: ''
  type: Support
  url: https://flow48.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flow48.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flow48.com/privacy
- group: auth
  href: https://artifacts.apis.io/flow48/security/flow48-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flow48-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/flow48/terms/flow48-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flow48-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flow48/privacy/flow48-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flow48-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flow48/eligibility/flow48-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flow48-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/flow48/data-license/flow48-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flow48-data-license.yml
created: '2026-07-17'
description: Flow48 is an SME financing platform founded in March 2022 and backed by Speedinvest that provides non-dilutive, collateral-free capital to small and medium businesses across the GCC and wider MENA region, with a focus on the e-commerce and food & beverage sectors. Its two core products are revenue-based financing, which converts a business's future revenues into upfront capital repaid as a share of sales, and invoice financing, which accelerates cash locked in unpaid invoices. Flow48 markets funding decisions and disbursement within 24 to 48 hours with flexible repayment and no equity surrender. The company operates a self-service borrower onboarding portal but does not currently publish a public developer program, API reference, or SDKs.
image: https://flow48.com/favicon.png
layout: provider
modified: '2026-10-06'
name: Flow48
nav: Providers
network: true
overview: 'Flow48 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Embedded Finance, and SME Lending.


  Flow48''s developer surface includes engineering blog, signup flow, support, and 8 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.87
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flow48/flow48-2026-07-25T214829.png
security:
- kind: domain-security
  name: Flow48 Domain Security
  slug: flow48-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: flow48
tags:
- Company
- Fintech
- Financial Services
- Embedded Finance
- SME Lending
- Revenue-Based Financing
- Invoice Financing
- MENA
- Speedinvest Portfolio
website: https://flow48.com
---
