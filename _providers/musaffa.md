---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API returning Shariah-compliance screening for stocks and ETFs — a compliance status and 0-5 ranking per ticker, a full screening report with revenue breakdown and interest-bearing securities/deb
  name: Musaffa B2B Shariah Compliance API
  slug: musaffa-b2b-shariah-compliance-api
artifact_total: 7
asyncapis:
- description: ''
  name: Musaffa Screening Webhooks
  slug: musaffa-screening-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/musaffa/security/musaffa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/musaffa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://musaffa.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://musaffa.com/for-business/
- group: docs
  title: ''
  type: Documentation
  url: https://api.musaffa.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.musaffa.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://musaffa.com/for-business/
- group: start
  title: ''
  type: SignUp
  url: https://musaffa.com/authentication/register/
- group: start
  title: ''
  type: Login
  url: https://musaffa.com/authentication/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://musaffa.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://musaffa.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://musaffa.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://musaffa.com/news/
- group: auth
  href: https://artifacts.apis.io/musaffa/authentication/musaffa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/musaffa-authentication.yml
- group: operate
  href: https://artifacts.apis.io/musaffa/rate-limits/musaffa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/musaffa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/musaffa/plans/musaffa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/musaffa-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/musaffa/errors/musaffa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/musaffa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/musaffa/conventions/musaffa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/musaffa-conventions.yml
- group: design
  href: https://artifacts.apis.io/musaffa/conformance/musaffa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/musaffa-conformance.yml
- group: design
  href: https://artifacts.apis.io/musaffa/lifecycle/musaffa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/musaffa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/musaffa/asyncapi/musaffa-screening-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/musaffa-screening-webhooks.yml
- group: design
  href: https://artifacts.apis.io/musaffa/data-model/musaffa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/musaffa-data-model.yml
- group: build
  href: https://artifacts.apis.io/musaffa/packages/musaffa-packages.yml
  title: ''
  type: Packages
  url: packages/musaffa-packages.yml
- group: agent
  href: https://artifacts.apis.io/musaffa/llms/musaffa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/musaffa-llms.txt
- group: commercial
  href: https://artifacts.apis.io/musaffa/terms/musaffa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/musaffa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/musaffa/privacy/musaffa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/musaffa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/musaffa/eligibility/musaffa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/musaffa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/musaffa/ai-preferences/musaffa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/musaffa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/musaffa/data-license/musaffa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/musaffa-data-license.yml
created: '2026-08-26'
description: 'Musaffa is a New York-headquartered Islamic fintech that operates a halal investing platform and sells its underlying Shariah-compliance dataset to other businesses as the Musaffa B2B API. The company screens 120,000+ stocks and ETFs across 70+ global exchanges against an AAOIFI-based methodology and exposes the results — compliance status, a 0-5 compliance ranking, revenue breakdown, interest-bearing securities and debt ratios, dividend purification amounts and related securities — through a versioned REST API at platform.musaffa.com, plus an outbound webhook that pushes compliance-status changes to a subscriber URL. The B2B API is documented publicly at api.musaffa.com (v1, v2 and the current v3) but the API itself is sold through a demo/sales process: credentials are a client ID plus a shared secret issued per client, and there is no self-service signup for the API.'
finops:
- has_sources: true
  method: derived
  name: Musaffa Finops
  primary_unit: ''
  service_category: ''
  slug: musaffa-finops
  template: true
image: https://musaffa.com/assets/images/header/musaffa-logo-black.webp
layout: provider
modified: '2026-08-26'
name: Musaffa
nav: Providers
network: true
overview: 'Musaffa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Islamic Finance, Shariah Compliance, Halal Investing, Stock Screening, and Financial Data.


  The Musaffa catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Musaffa''s developer surface includes documentation, API reference, pricing, signup flow, support, engineering blog, authentication, and 21 more developer resources.'
plans:
- name: Musaffa Plans Pricing
  plan_count: 3
  slug: musaffa-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Musaffa Rate Limits
  slug: musaffa-rate-limits
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    base: 41.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.82
  coverage:
    artifact_dirs: 27
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 41.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/musaffa/musaffa-2026-09-02T150701.png
security:
- kind: authentication
  name: Musaffa Authentication
  slug: musaffa-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Musaffa Domain Security
  slug: musaffa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: musaffa
tags:
- Islamic Finance
- Shariah Compliance
- Halal Investing
- Stock Screening
- Financial Data
- ETFs
- Market Data
- Fintech
- Investing
- Compliance
- Zakat
- Company
website: https://musaffa.com/
---
