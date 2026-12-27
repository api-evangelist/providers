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
- description: The seller-side REST API behind Reebelo's Cobalt vendor back-office. Authenticated with a Reebelo-issued x-api-key header, it exposes offer management (list offers, look up an offer by SKU, create/upd
  name: Reebelo Vendor Integration API (Cobalt)
  slug: reebelo-vendor-api
artifact_total: 6
asyncapis:
- description: ''
  name: Reebelo Webhooks
  slug: reebelo-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/reebelo/rate-limits/reebelo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reebelo-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://reebelo.com/blogs
- group: company
  title: ''
  type: Website
  url: https://reebelo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cobalt.reebelo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cobalt.reebelo.com/documentation/home
- group: docs
  title: ''
  type: APIReference
  url: https://cobalt.reebelo.com/documentation/custom-api
- group: start
  title: ''
  type: GettingStarted
  url: https://cobalt.reebelo.com/documentation/home
- group: start
  title: ''
  type: Login
  url: https://cobalt.reebelo.com/
- group: operate
  title: ''
  type: Support
  url: https://reebelo.com/help
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.reebelo.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reebelo.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reebelo.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/reebelo/plans/reebelo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reebelo-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/reebelo/authentication/reebelo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reebelo-authentication.yml
- group: design
  href: https://artifacts.apis.io/reebelo/conformance/reebelo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reebelo-conformance.yml
- group: design
  href: https://artifacts.apis.io/reebelo/lifecycle/reebelo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reebelo-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/reebelo/llms/reebelo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reebelo-llms.txt
- group: build
  href: https://artifacts.apis.io/reebelo/packages/reebelo-packages.yml
  title: ''
  type: Packages
  url: packages/reebelo-packages.yml
- group: auth
  href: https://artifacts.apis.io/reebelo/security/reebelo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reebelo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/reebelo/terms/reebelo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reebelo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reebelo/privacy/reebelo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reebelo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reebelo/eligibility/reebelo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reebelo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reebelo/ai-preferences/reebelo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reebelo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reebelo/data-license/reebelo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reebelo-data-license.yml
created: '2026-08-26'
description: 'Reebelo is a marketplace for certified refurbished consumer technology — smartphones, laptops, tablets, smartwatches, gaming and home electronics — sold by a vetted network of third-party refurbishers at up to 70% below new, with a 12-month warranty and a 30-day trial. Founded in 2019 and operating in the United States, Australia, New Zealand and Singapore, Reebelo positions refurbished tech as the sustainable alternative to new-device purchase. Its developer surface is seller-facing rather than buyer-facing: the Cobalt vendor back-office publishes a REST integration API on https://a.reebelo.com that lets a refurbisher list and reprice offers, pull orders, push carrier tracking and IMEI numbers, and upload seller invoices, alongside hosted-CSV feed and order-forwarding webhook alternatives for vendors without API resources.'
image: https://edge.reebelo.com/images/opengraph.png
layout: provider
modified: '2026-10-06'
name: Reebelo
nav: Providers
network: true
overview: 'Reebelo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Refurbished Electronics, Marketplace, E-Commerce, Consumer Electronics, and Reverse Logistics.


  The Reebelo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Reebelo''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, and 18 more developer resources.'
plans:
- name: Reebelo Plans Pricing
  plan_count: 0
  slug: reebelo-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Reebelo Rate Limits
  slug: reebelo-rate-limits
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 29.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.86
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 29.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reebelo/reebelo-2026-09-02T153209.png
security:
- kind: authentication
  name: Reebelo Authentication
  slug: reebelo-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Reebelo Domain Security
  slug: reebelo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reebelo
tags:
- Refurbished Electronics
- Marketplace
- E-Commerce
- Consumer Electronics
- Reverse Logistics
- Circular Economy
- Retail
- Inventory
- Order
- Seller Integration
website: https://reebelo.com/
---
