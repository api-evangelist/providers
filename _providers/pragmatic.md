---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The first-party JSON API behind portal.pragmaticsemi.com, the Pragmatic Customer Portal. Discovered by reading the portal's own published JavaScript bundle, which sets REACT_APP_BASE_URL to https://ap
  name: Pragmatic Customer Portal API
  slug: customer-portal-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/pragmatic/security/pragmatic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pragmatic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pragmaticsemi.com/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/pragmatic-stock
- group: company
  title: ''
  type: Blog
  url: https://www.pragmaticsemi.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.pragmaticsemi.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pragmaticsemi.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pragmaticsemi.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://portal.pragmaticsemi.com/
- group: company
  title: ''
  type: Investors
  url: https://www.pragmaticsemi.com/investors
- group: company
  title: ''
  type: Careers
  url: https://talent.pragmaticsemi.com/
- group: agent
  href: https://artifacts.apis.io/pragmatic/llms/pragmatic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pragmatic-llms.txt
- group: auth
  href: https://artifacts.apis.io/pragmatic/authentication/pragmatic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pragmatic-authentication.yml
- group: design
  href: https://artifacts.apis.io/pragmatic/errors/pragmatic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pragmatic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pragmatic/conventions/pragmatic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pragmatic-conventions.yml
- group: design
  href: https://artifacts.apis.io/pragmatic/lifecycle/pragmatic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pragmatic-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/pragmatic/plans/pragmatic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pragmatic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pragmatic/rate-limits/pragmatic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pragmatic-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/pragmatic/packages/pragmatic-packages.yml
  title: ''
  type: Packages
  url: packages/pragmatic-packages.yml
- group: commercial
  href: https://artifacts.apis.io/pragmatic/terms/pragmatic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pragmatic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pragmatic/privacy/pragmatic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pragmatic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pragmatic/eligibility/pragmatic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pragmatic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pragmatic/ai-preferences/pragmatic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pragmatic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pragmatic/data-license/pragmatic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pragmatic-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Pragmatic ships a real, live first-party JSON API - api-portal.pragmaticsemi.com/v1/, the backend of its Customer Portal, found by reading the portal's own JavaScript bundle - but publishes no reference, no OpenAPI and no developer portal for it; GET /v1/auth/login/ answers 405 Method Not Allowed, proving the route exists while every route beyond it needs an authenticated foundry-customer session.
  evidence:
  - status: 405
    url: https://api-portal.pragmaticsemi.com/v1/auth/login/
  - status: 404
    url: https://api-portal.pragmaticsemi.com/openapi.json
  - status: 200
    url: https://portal.pragmaticsemi.com/
  - status: 202
    url: https://www.pragmaticsemi.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-26'
description: Pragmatic Semiconductor Limited is a UK semiconductor manufacturer that designs and produces FlexICs - ultra-thin, physically flexible integrated circuits built on thin-film transistor (TFT) technology rather than conventional crystalline silicon. Founded in 2010 by Richard Price and Scott White and headquartered at Cambridge Science Park with manufacturing at Pragmatic Park in Sedgefield, County Durham, the company operates the Pragmatic FlexIC Foundry, a service that takes third-party custom flexible IC designs from tape-out to delivery in roughly six weeks. Product lines include the FlexIC Platform Gen 3 mixed-signal flexible ASIC design flow, Pragmatic NFC Connect and Pragmatic NFC Protect. The company raised a $231M Series D in 2023. Its only network-reachable API surface is the undocumented, authentication-gated backend of its customer portal; it publishes no developer program, no machine-readable contract and no public API reference.
layout: provider
modified: '2026-08-26'
name: Pragmatic
nav: Providers
network: true
overview: 'Pragmatic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Hardware, Manufacturing, and Flexible Electronics.


  Pragmatic''s developer surface includes engineering blog, support, authentication, and 20 more developer resources.'
plans:
- name: Pragmatic Plans Pricing
  plan_count: 0
  slug: pragmatic-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Pragmatic Rate Limits
  slug: pragmatic-rate-limits
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 14.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.28
  coverage:
    artifact_dirs: 19
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pragmatic/pragmatic-2026-09-02T151855.png
security:
- kind: authentication
  name: Pragmatic Authentication
  slug: pragmatic-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pragmatic Domain Security
  slug: pragmatic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pragmatic
tags:
- Company
- Semiconductors
- Hardware
- Manufacturing
- Flexible Electronics
- Integrated Circuits
- Foundry
- NFC
- RFID
- IoT
- United Kingdom
website: https://www.pragmaticsemi.com/
---
