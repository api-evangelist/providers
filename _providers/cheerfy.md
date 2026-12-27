---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://cheerfy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cheerfy.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cheerfy.com/es/cheerfy-loyalty/api-tarjeta-de-fidelizacion
- group: commercial
  title: ''
  type: Pricing
  url: https://www.en.cheerfy.com/pricing/loyalty
- group: company
  title: ''
  type: Blog
  url: https://www.en.cheerfy.com/academy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.en.cheerfy.com/legal/business-services
- group: operate
  title: ''
  type: Support
  url: https://www.en.cheerfy.com/contact
- group: start
  title: ''
  type: Login
  url: https://admin.cheerfy.com/login/
- group: auth
  href: https://artifacts.apis.io/cheerfy/security/cheerfy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cheerfy-domain-security.yml
- group: docs
  title: Coupons API (API Cupones)
  type: APIReference
  url: https://docs.cheerfy.com/es/cheerfy-loyalty/api-cupones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.en.cheerfy.com/legal/privacy-policy
- group: company
  title: ''
  type: BlogRSS
  url: https://www.en.cheerfy.com/academy?format=rss
- group: commercial
  href: https://artifacts.apis.io/cheerfy/plans/cheerfy-plans-pricing.yml
  title: Cheerfy Loyalty plans and pricing
  type: Plans
  url: plans/cheerfy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cheerfy/rate-limits/cheerfy-rate-limits.yml
  title: Rate limits (none published)
  type: RateLimits
  url: rate-limits/cheerfy-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/cheerfy/authentication/cheerfy-authentication.yml
  title: Authentication profile (probed)
  type: Authentication
  url: authentication/cheerfy-authentication.yml
- group: design
  href: https://artifacts.apis.io/cheerfy/errors/cheerfy-problem-types.yml
  title: Observed error shapes
  type: ErrorCatalog
  url: errors/cheerfy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cheerfy/conventions/cheerfy-conventions.yml
  title: API conventions
  type: Conventions
  url: conventions/cheerfy-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cheerfy/changelog/cheerfy-changelog.yml
  title: Product release notes
  type: ChangeLog
  url: changelog/cheerfy-changelog.yml
- group: design
  href: https://artifacts.apis.io/cheerfy/conformance/cheerfy-conformance.yml
  title: Standards conformance
  type: Conformance
  url: conformance/cheerfy-conformance.yml
- group: design
  href: https://artifacts.apis.io/cheerfy/lifecycle/cheerfy-lifecycle.yml
  title: API lifecycle posture
  type: Lifecycle
  url: lifecycle/cheerfy-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/cheerfy/llms/cheerfy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cheerfy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cheerfy/terms/cheerfy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cheerfy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cheerfy/privacy/cheerfy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cheerfy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cheerfy/eligibility/cheerfy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cheerfy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cheerfy/data-license/cheerfy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cheerfy-data-license.yml
coverage:
  checked: '2026-08-10'
  detail: Both API reference pages (docs.cheerfy.com/es/cheerfy-loyalty/api-tarjeta-de-fidelizacion and /api-cupones) 307-redirect into the app.gitbook.com JavaScript shell, which serves the same 9,883-byte empty page for every path, so the documented Loyalty Card and Coupons endpoints, their base URL and their parameters are unreadable by any machine — and the published API hostname api.cheerfy.com returns 503 on every path.
  evidence:
  - status: 307
    url: https://docs.cheerfy.com/es/cheerfy-loyalty/api-tarjeta-de-fidelizacion
  - status: 200
    url: https://app.gitbook.com/o/FE20ERj3uqOoV8gciG2a/sites/site_WNSZl/es/cheerfy-loyalty/api-cupones
  - status: 503
    url: https://api.cheerfy.com/openapi.json
  - status: 401
    url: https://webhook.cheerfy.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Cheerfy is a customer-engagement and digital-experience platform for restaurants and hospitality brands, bringing CRM and loyalty, online ordering, pay-at-table, self-service kiosks, and a multi-brand marketplace together in a single platform. It centralizes customer data from POS, bookings, Wi-Fi and payment systems, then drives automated SMS, email and push marketing, branded loyalty cards and wallet-ready digital coupons, feedback surveys, and real-time analytics. Cheerfy serves 200+ restaurant brands and publishes developer documentation for its Loyalty Card and Coupons APIs. Backed by Techstars, it was added to the API Evangelist network from a Techstars portfolio lead and enriched from its public developer surface.
image: https://static1.squarespace.com/static/5a5091d4ace86412c1ba7bdb/t/5a807b280852294ef6f2697a/1518369577961/Screen+Shot+2018-02-11+at+18.15.29.png?format=1500w
layout: provider
modified: '2026-08-10'
name: Cheerfy
nav: Providers
network: true
overview: 'Cheerfy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Hospitality, CRM, and Loyalty.


  Cheerfy''s developer surface includes documentation, API reference, pricing, engineering blog, support, authentication, changelog, and 18 more developer resources.'
plans:
- name: Cheerfy Plans Pricing
  plan_count: 3
  slug: cheerfy-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Cheerfy Rate Limits
  slug: cheerfy-rate-limits
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 19.5
      score: 19.9
      weight: 0.15
    base: 28.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.26
  coverage:
    artifact_dirs: 21
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 28.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cheerfy/cheerfy-2026-07-25T205137.png
security:
- kind: authentication
  name: Cheerfy Authentication
  slug: cheerfy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cheerfy Domain Security
  slug: cheerfy-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: cheerfy
tags:
- Company
- Restaurant
- Hospitality
- CRM
- Loyalty
- Customer Engagement
- Marketing Automation
- Online Ordering
- Payments
website: https://cheerfy.com/
---
