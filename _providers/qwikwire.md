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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Aqwire Connect (Access) API is a developer-facing payments API that lets merchants integrate their application with Aqwire to create cross-border payment transactions. The reference documentation '
  name: Aqwire Connect API
  slug: aqwire-connect-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://aqwire.co/news/
- group: auth
  href: https://artifacts.apis.io/qwikwire/security/qwikwire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qwikwire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aqwire.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.aqwire.io
- group: docs
  title: ''
  type: APIReference
  url: https://developers.aqwire.io
- group: start
  title: ''
  type: SignUp
  url: https://app.aqwire.io
- group: start
  title: ''
  type: Login
  url: https://app.aqwire.io
- group: operate
  title: ''
  type: Support
  url: https://aqwire.zohodesk.com/portal/en/home
- group: operate
  title: ''
  type: HelpCenter
  url: https://aqwire.zohodesk.com/portal/en/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aqwire.co/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aqwire.co/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/qwikwire/terms/qwikwire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qwikwire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qwikwire/privacy/qwikwire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qwikwire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qwikwire/eligibility/qwikwire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qwikwire-eligibility.yml
created: '2026-07-17'
description: Qwikwire, now operating as Aqwire, is a Philippine-founded cross-border payments company backed by 500 Global that bridges international payers with Philippine recipients, with a primary focus on the real estate sector. The platform lets overseas home buyers and investors pay property developers in multiple currencies while handling collection, reconciliation, and delivery of Philippine pesos to local bank accounts. Aqwire for Enterprise provides a payment dashboard for creating payment links, tracking transactions in real time, running auto-debit enrollments, and receiving daily automated reports, plus the Aqwire Connect (Access) API so merchants can integrate payment transaction creation into their own applications. This profile was surfaced as a portfolio company of 500 Global and enriched by the API Evangelist pipeline.
image: https://aqwire.io/assets/logo-brand.png
layout: provider
modified: '2026-10-06'
name: Qwikwire
nav: Providers
network: true
overview: 'Qwikwire is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Cross-Border Payments, Real Estate, and Fintech.


  Qwikwire''s developer surface includes engineering blog, API reference, signup flow, support, and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 16.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 33.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.1
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qwikwire/qwikwire-2026-09-02T152737.png
security:
- kind: domain-security
  name: Qwikwire Domain Security
  slug: qwikwire-domain-security
  summary_line: TLSv1.3 · DMARC
slug: qwikwire
tags:
- Company
- Payments
- Cross-Border Payments
- Real Estate
- Fintech
- Philippines
- Multi-Currency
- Remittances
website: https://aqwire.io
---
