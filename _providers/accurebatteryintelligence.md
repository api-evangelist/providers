---
access_model:
  confidence: low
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The authenticated API gateway behind the ACCURE battery analytics platform. Established by probe, not by documentation: the platform single-page application at accure-platform.com declares VITE_AUTH0_'
  name: ACCURE Battery Intelligence Platform API
  slug: accurebatteryintelligence-platform
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/accurebatteryintelligence/security/accurebatteryintelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accurebatteryintelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.accure.net/
- group: company
  title: ''
  type: Blog
  url: https://www.accure.net/company/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.accure.net/company/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.accure.net/privacy
- group: start
  title: ''
  type: Login
  url: https://accure-platform.com
- group: auth
  href: https://artifacts.apis.io/accurebatteryintelligence/authentication/accurebatteryintelligence-authentication.yml
  title: ''
  type: Authentication
  url: authentication/accurebatteryintelligence-authentication.yml
- group: agent
  href: https://artifacts.apis.io/accurebatteryintelligence/well-known/accurebatteryintelligence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/accurebatteryintelligence-well-known.yml
- group: design
  href: https://artifacts.apis.io/accurebatteryintelligence/conformance/accurebatteryintelligence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/accurebatteryintelligence-conformance.yml
- group: auth
  href: https://artifacts.apis.io/accurebatteryintelligence/conformance/accurebatteryintelligence-conformance.yml
  title: ''
  type: Compliance
  url: conformance/accurebatteryintelligence-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/accurebatteryintelligence/plans/accurebatteryintelligence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accurebatteryintelligence-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/accurebatteryintelligence/rate-limits/accurebatteryintelligence-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/accurebatteryintelligence-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/accurebatteryintelligence/llms/accurebatteryintelligence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accurebatteryintelligence-llms.txt
- group: other
  href: https://artifacts.apis.io/accurebatteryintelligence/privacy/accurebatteryintelligence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accurebatteryintelligence-privacy-policy.yml
coverage:
  checked: '2026-09-06'
  detail: ACCURE's only API is the gateway behind its customer platform — accure-platform.com is an Auth0-protected SPA and its gateway at gateway.accure-platform.com answers every anonymous request with an nginx 403 or a Fastify JSON 404 — and there is no developer portal, reference or spec anywhere on accure.net, whose 216-URL sitemap contains no developer, API, docs or pricing page at all.
  evidence:
  - status: 403
    url: https://gateway.accure-platform.com/openapi.json
  - status: 404
    url: https://gateway.accure-platform.com/swagger.json
  - status: 200
    url: https://accure-platform.com/
  - status: 200
    url: https://www.accure.net/sitemap.xml
  reason: customer-only-docs
  state: gated
created: '2026-09-06'
description: ACCURE Battery Intelligence GmbH (Aachen, Germany, founded 2020) builds cloud battery analytics software for grid-scale battery energy storage systems (BESS), electric vehicle fleets and stationary storage. Its platform ingests telemetry from BMS, EMS and PCS systems and applies predictive models for safety, performance, state-of-charge accuracy, lifetime and warranty management. The customer-facing product is the ACCURE platform at accure-platform.com, an Auth0-protected single-page application backed by an API gateway at gateway.accure-platform.com. ACCURE states the platform offers open REST and OPC-UA interfaces, SFTP and API endpoints for historical BMS logs, single sign-on and webhooks, but publishes no public developer portal, API reference or machine-readable contract.
image: https://cdn.prod.website-files.com/67f3b2b2af7509d6ee127613/67f3b2b2af7509d6ee127a0b_ACCURE_favicon.png
layout: provider
modified: '2026-09-06'
name: ACCURE Battery Intelligence
nav: Providers
network: true
overview: 'ACCURE Battery Intelligence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Battery, Energy Storage, and Analytics.


  ACCURE Battery Intelligence''s developer surface includes engineering blog, support, authentication, and 11 more developer resources.'
plans:
- name: ACCURE Battery Intelligence Plans Pricing
  plan_count: 0
  slug: accurebatteryintelligence-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: ACCURE Battery Intelligence Rate Limits
  slug: accurebatteryintelligence-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 13.2
      score: 16.5
      weight: 0.15
    base: 19.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.68
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 19.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/accurebatteryintelligence/accurebatteryintelligence-2026-10-11T092552.png
security:
- kind: authentication
  name: ACCURE Battery Intelligence Authentication
  slug: accurebatteryintelligence-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ACCURE Battery Intelligence Domain Security
  slug: accurebatteryintelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: accurebatteryintelligence
tags:
- Company
- Energy
- Battery
- Energy Storage
- Analytics
- Artificial Intelligence
- IoT
- Electric Vehicles
- Germany
website: https://www.accure.net/
---
