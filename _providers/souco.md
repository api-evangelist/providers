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
  url: https://souco.space
- group: start
  title: ''
  type: Login
  url: https://app.souco.space/login/cargo-owner
- group: start
  title: ''
  type: SignUp
  url: https://souco.space/warehouse-provider/
- group: commercial
  title: ''
  type: Pricing
  url: https://souco.space/service/simulation/
- group: company
  title: ''
  type: Blog
  url: https://souco.space/columns/
- group: operate
  title: ''
  type: Support
  url: https://souco.space/faq/warehouse-user/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://souco.space/terms_of_souco_system/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://souco.space/privacy_policy/
- group: auth
  href: https://artifacts.apis.io/souco/security/souco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/souco-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/souco/terms/souco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/souco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/souco/privacy/souco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/souco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/souco/eligibility/souco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/souco-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/souco/data-license/souco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/souco-data-license.yml
created: '2026-07-17'
description: Souco (株式会社souco / souco Co., Ltd.) operates a warehouse-sharing marketplace and logistics resource optimization platform in Japan, connecting cargo owners with available space across a nationwide network of 3,000+ warehouses spanning all 47 prefectures. Businesses can secure short- or long-term storage on demand for a wide range of cargo — food ingredients, apparel, machinery, and documents — under ambient, refrigerated, frozen, or temperature-controlled conditions, with pickup and delivery coordination handled by the platform. Alongside the sharing marketplace, souco offers a rental-warehouse search portal, transportation services, and the Optis engine for optimizing logistics networks, plus consulting and DX support for the logistics industry. The company is backed by 500 Global and Sumitomo Corporation's corporate venture arm. souco is a customer-facing logistics platform and does not currently publish a public developer API, SDKs, or developer documentation; its digital
  surface is a login-gated web application at app.souco.space.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/souco.png
layout: provider
modified: '2026-07-21'
name: Souco
nav: Providers
network: true
overview: 'Souco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Warehousing, Supply Chain, and Marketplace.


  Souco''s developer surface includes signup flow, pricing, engineering blog, support, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/souco/souco-2026-09-02T160239.png
security:
- kind: domain-security
  name: Souco Domain Security
  slug: souco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: souco
tags:
- Company
- Logistics
- Warehousing
- Supply Chain
- Marketplace
- Storage
- Transportation
- Japan
website: https://souco.space
---
