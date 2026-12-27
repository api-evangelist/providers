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
  href: https://artifacts.apis.io/fundly/security/fundly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fundly.ai
- group: operate
  title: ''
  type: Support
  url: https://fundly.ai/support
- group: company
  title: ''
  type: Blog
  url: https://fundly.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fundly.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fundly.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/fundly/terms/fundly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fundly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fundly/privacy/fundly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fundly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fundly/eligibility/fundly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fundly-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fundly/data-license/fundly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fundly-data-license.yml
created: '2026-07-17'
description: Fundly is a Mumbai-based fintech platform purpose-built for India's pharmaceutical retail supply chain, offering embedded credit, B2B commerce, and payment solutions to pharma retailers and distributors. Its lending product provides unsecured working capital with interest charged only for the period funds are actually drawn, alongside B2B commerce tooling and payment rails tailored to the cash-flow cycles of the pharma industry. Backed by Accel, Fundly distributes primarily through native iOS and Android apps and works with RBI-regulated lending partners. No public API, developer portal, or technical documentation is currently published; this profile tracks the company for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fundly.png
layout: provider
modified: '2026-07-19'
name: Fundly
nav: Providers
network: true
overview: 'Fundly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Payments, and Pharmaceuticals.


  Fundly''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.12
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
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fundly/fundly-2026-07-25T215321.png
security:
- kind: domain-security
  name: Fundly Domain Security
  slug: fundly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fundly
tags:
- Company
- Fintech
- Lending
- Payments
- Pharmaceuticals
- Commerce
- India
- Credit
- B2B
website: https://fundly.ai
---
