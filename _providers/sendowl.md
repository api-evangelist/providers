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
- description: The SendOwl REST API provides third-party applications access to a merchant account's products, bundles (packages), subscriptions, drip items, orders, discounts, discount codes and license keys. Reque
  name: SendOwl API
  slug: sendowl-api
artifact_total: 8
asyncapis:
- description: ''
  name: Sendowl Webhooks
  slug: sendowl-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/sendowl/security/sendowl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendowl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendowl.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.sendowl.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://help.sendowl.com/help
- group: docs
  title: ''
  type: APIReference
  url: https://dashboard.sendowl.com/developers/api/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sendowl.com/help/developer-overview-custom-integrations
- group: operate
  title: ''
  type: Support
  url: https://help.sendowl.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.sendowl.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SendOwl
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sendowl.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.sendowl.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sendowl.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sendowl.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://sendowl.status.io/
- group: commercial
  href: https://artifacts.apis.io/sendowl/plans/sendowl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendowl-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sendowl/rate-limits/sendowl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sendowl-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/sendowl/authentication/sendowl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendowl-authentication.yml
- group: design
  href: https://artifacts.apis.io/sendowl/conventions/sendowl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendowl-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendowl/errors/sendowl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendowl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendowl/lifecycle/sendowl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sendowl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sendowl/conformance/sendowl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendowl-conformance.yml
- group: build
  href: https://artifacts.apis.io/sendowl/packages/sendowl-packages.yml
  title: ''
  type: Packages
  url: packages/sendowl-packages.yml
- group: design
  href: https://artifacts.apis.io/sendowl/components/sendowl-components.yml
  title: ''
  type: Components
  url: components/sendowl-components.yml
- group: start
  href: https://artifacts.apis.io/sendowl/sandbox/sendowl-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sendowl-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sendowl/data-model/sendowl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendowl-data-model.yml
- group: design
  href: https://artifacts.apis.io/sendowl/asyncapi/sendowl-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sendowl-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sendowl/llms/sendowl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendowl-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sendowl/terms/sendowl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sendowl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sendowl/privacy/sendowl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sendowl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sendowl/eligibility/sendowl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sendowl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sendowl/ai-preferences/sendowl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sendowl-ai-preferences.yml
created: '2026-08-12'
description: SendOwl is a UK-based digital commerce platform that lets creators and small businesses sell digital products, subscriptions, memberships, license keys, drip-delivered courses and physical goods, with hosted checkout, automated file delivery, PDF stamping, affiliate programs, discount codes and EU VAT handling. It exposes a public REST API at api.sendowl.com covering products, bundles (packages), subscriptions, drip items, orders, discounts and licenses in both JSON and XML, authenticated with HTTP Basic using an account API key and secret, alongside an outbound webhook surface signed with HMAC-SHA256 and a browser-side sendowl.js library that drives the lightbox checkout and cart widget.
finops:
- has_sources: true
  method: derived
  name: SendOwl Finops
  primary_unit: plan billed annually
  service_category: ''
  slug: sendowl-finops
  template: false
image: https://www.sendowl.com/twitter-image.png
layout: provider
modified: '2026-08-12'
name: SendOwl
nav: Providers
network: true
overview: 'SendOwl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Digital Products, Payments, and Subscription.


  The SendOwl catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  SendOwl''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: SendOwl Plans Pricing
  plan_count: 7
  slug: sendowl-plans-pricing
- name: SendOwl Price Estimates
  plan_count: 0
  slug: sendowl-price-estimates
random_paper: 4
rate_limits:
- limit_count: 1
  name: SendOwl Rate Limits
  slug: sendowl-rate-limits
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 53.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.95
  coverage:
    artifact_dirs: 28
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 66.1
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 53.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sendowl/sendowl-2026-08-17T081759.png
security:
- kind: authentication
  name: SendOwl Authentication
  slug: sendowl-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SendOwl Domain Security
  slug: sendowl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sendowl
tags:
- Company
- E-Commerce
- Digital Products
- Payments
- Subscription
- Checkout
- Membership
- Licensing
- Creator Economy
- Webhook
website: https://sendowl.com/
---
