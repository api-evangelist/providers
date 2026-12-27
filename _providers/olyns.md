---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/olyns/security/olyns-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olyns-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://olyns.com/
- group: company
  title: ''
  type: About
  url: https://olyns.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://olyns.com/news
- group: operate
  title: ''
  type: Support
  url: https://olyns.com/app/support
- group: start
  title: ''
  type: SignUp
  url: https://olyns.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://olyns.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://olyns.com/privacy-policy
- group: operate
  title: ''
  type: ContactUs
  url: https://olyns.com/contact-us
- group: agent
  href: https://artifacts.apis.io/olyns/llms/olyns-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/olyns-llms.txt
- group: design
  href: https://artifacts.apis.io/olyns/conformance/olyns-conformance.yml
  title: ''
  type: Conformance
  url: conformance/olyns-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/olyns/plans/olyns-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/olyns-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/olyns/rate-limits/olyns-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/olyns-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/olyns/terms/olyns-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/olyns-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/olyns/privacy/olyns-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/olyns-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/olyns/eligibility/olyns-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/olyns-eligibility.yml
coverage:
  checked: '2026-08-26'
  detail: Olyns ships software only as an end-user product — a consumer wallet SPA at app.olyns.com and a sign-in-gated self-service ad portal at ads.olyns.com — and its only API host, api.olyns.com, is a private application backend that answers GET /health with 200 but returns a hard 404 for /openapi.json, /swagger.json, /docs, /redoc, /graphql, /api-docs, ?wsdl and every /.well-known/* path, with no developer portal, API reference, SDK or published contract anywhere on the sitemap.
  evidence:
  - status: 200
    url: https://api.olyns.com/health
  - status: 404
    url: https://api.olyns.com/openapi.json
  - status: 404
    url: https://api.olyns.com/graphql
  - status: 404
    url: https://api.olyns.com/.well-known/agent-card.json
  - status: 404
    url: https://olyns.com/llms.txt
  - status: 404
    url: https://olyns.com/.well-known/security.txt
  - status: 404
    url: https://api.github.com/orgs/olyns
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: Olyns is a Silicon Valley company, founded in 2019, that operates an AI-powered reverse vending and retail media network built around the Olyns Cube — a self-serve kiosk that accepts beverage containers and rigid plastic packaging, uses computer vision to identify and sort each item at the point of deposit, pays the consumer their deposit (CRV) refund electronically, and carries a 55-inch screen that Olyns sells as digital-out-of-home advertising inventory. Cubes are placed with supermarkets, big-box retailers, pharmacies and gas stations, and the advertising side is sold both directly and programmatically through Screenverse. Olyns ships consumer and operations software — a mobile/web wallet app at app.olyns.com and a self-service ad portal at ads.olyns.com — but publishes no public API, developer portal, SDK or machine-readable contract of any kind.
image: https://cdn.prod.website-files.com/60abbd1fb2acc04328ed01e7/60b7cf28487dad27361d72ed_olyns-icon-256.png
layout: provider
modified: '2026-08-26'
name: Olyns
nav: Providers
network: true
overview: 'Olyns is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recycling, Sustainability, Circular Economy, and Retail Media.


  Olyns'' developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
plans:
- name: Olyns Plans Pricing
  plan_count: 0
  slug: olyns-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Olyns Rate Limits
  slug: olyns-rate-limits
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 16.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.35
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/olyns/olyns-2026-09-02T150841.png
security:
- kind: domain-security
  name: Olyns Domain Security
  slug: olyns-domain-security
  summary_line: TLSv1.3
slug: olyns
tags:
- Company
- Recycling
- Sustainability
- Circular Economy
- Retail Media
- Digital Out Of Home
- Advertising
- Artificial Intelligence
- Reverse Vending
- Consumer
website: https://olyns.com/
---
