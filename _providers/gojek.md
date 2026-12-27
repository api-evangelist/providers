---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    idempotency: documented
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
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The GoBiz Partner Integration API is Gojek's merchant-side REST API. It covers outlet information and outlet linking, GoFood catalog sync and out-of-stock updates, order acceptance / rejection / food-
  name: GoBiz Partner Integration API
  slug: gobiz-partner-integration-api
artifact_total: 7
asyncapis:
- description: ''
  name: Gojek Gobiz Webhooks
  slug: gojek-gobiz-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/gojek/security/gojek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gojek-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gojek.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.gobiz.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.gobiz.com/docs/docs/intro/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.gobiz.com/docs/api/intro/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.gobiz.com/docs/docs/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://developer.gobiz.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://gojek.my.site.com/gobizmerchant/s/
- group: company
  title: ''
  type: Blog
  url: https://www.gojek.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gojek
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.gobiz.com/files/terms-and-condition/gobiz-developer-portal-v01.2022
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gojek.com/en-id/privacy-policies/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/gojek_stock/
- group: auth
  href: https://artifacts.apis.io/gojek/authentication/gojek-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gojek-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gojek/scopes/gojek-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gojek-scopes.yml
- group: design
  href: https://artifacts.apis.io/gojek/conventions/gojek-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gojek-conventions.yml
- group: design
  href: https://artifacts.apis.io/gojek/conventions/gojek-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gojek-conventions.yml
- group: design
  href: https://artifacts.apis.io/gojek/errors/gojek-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gojek-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gojek/asyncapi/gojek-gobiz-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gojek-gobiz-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gojek/lifecycle/gojek-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gojek-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gojek/conformance/gojek-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gojek-conformance.yml
- group: start
  href: https://artifacts.apis.io/gojek/sandbox/gojek-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gojek-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/gojek/rate-limits/gojek-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gojek-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gojek/plans/gojek-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gojek-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/gojek/packages/gojek-packages.yml
  title: ''
  type: Packages
  url: packages/gojek-packages.yml
- group: agent
  href: https://artifacts.apis.io/gojek/llms/gojek-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gojek-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gojek/terms/gojek-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gojek-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gojek/privacy/gojek-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gojek-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gojek/eligibility/gojek-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gojek-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gojek/ai-preferences/gojek-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gojek-ai-preferences.yml
created: '2026-08-22'
description: Gojek (PT Aplikasi Karya Anak Bangsa, part of GoTo Group) is Indonesia's on-demand super app, running ride hailing (GoRide, GoCar), food delivery (GoFood), parcel and logistics (GoSend, GoBox), shopping (GoMart, GoShop) and payments (GoPay) across Indonesia, Singapore and Vietnam. Its developer-facing surface is not the consumer app but the GoBiz Platform - the merchant operating system Gojek runs its restaurants and small businesses on - which publishes the GoBiz Partner Integration API at developer.gobiz.com. That REST API lets POS vendors, online-food aggregators and enterprise merchants link outlets, sync GoFood catalogs, accept/reject and mark orders ready, create SKU-level promotions, take QRIS payment transactions, pull MokaPOS reporting and subscribe to webhook notifications. It is OAuth 2.0 only - client credentials for direct merchant integrations and authorization code with OpenID Connect for facilitators - across sandbox (api.partner-sandbox.gobiz.co.id) and production
  (api.gobiz.co.id) environments. Gojek Engineering also runs a substantial open-source organisation at github.com/gojek (Heimdall, Courier, Ziggurat, Weaver, Darkroom, Clickstream).
image: https://developer.gobiz.com/img/favicon/apple-touch-icon.png
layout: provider
modified: '2026-08-22'
name: GoJek
nav: Providers
network: true
overview: 'GoJek is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Super App, Ride Hailing, Food Delivery, and Point-of-Sale.


  The GoJek catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  GoJek''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 23 more developer resources.'
plans:
- name: GoJek Plans Pricing
  plan_count: 0
  slug: gojek-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: GoJek Rate Limits
  slug: gojek-rate-limits
scopes:
- name: GoJek Scopes
  scope_count: 20
  slug: gojek-scopes
  summary_line: 20 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    base: 38.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.68
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 39.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gojek/gojek-2026-09-02T145618.png
security:
- kind: authentication
  name: GoJek Authentication
  slug: gojek-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: GoJek Domain Security
  slug: gojek-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: gojek
tags:
- Company
- Super App
- Ride Hailing
- Food Delivery
- Point-of-Sale
- Merchant Platform
- Payments
- QRIS
- Logistics
- Indonesia
- Southeast Asia
- Webhook
- OAuth
- Authentication
website: https://www.gojek.com/
---
