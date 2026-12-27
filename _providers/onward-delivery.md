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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Versioned (v1) REST API for Onward Delivery's final-mile logistics platform, documented on Theneo. Covers orders, draft manifests, partners, subscriptions, routes, jobs, activity ingest, events, and w
  name: Onward Delivery API
  slug: onward-delivery-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://onwarddelivery.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.onwarddelivery.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.onwarddelivery.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.onwarddelivery.com/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.onwarddelivery.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.onwarddelivery.com/changelog/onward-delivery/new-api-test
- group: design
  title: ''
  type: Webhooks
  url: https://docs.onwarddelivery.com/
- group: company
  title: ''
  type: Blog
  url: https://www.onwarddelivery.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onwarddelivery.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.onwarddelivery.com/im-a-broker
- group: start
  title: ''
  type: Login
  url: https://app.onwarddelivery.com/shipper/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onwarddelivery.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onwarddelivery.com/shipper-privacy-notice
- group: operate
  title: ''
  type: Support
  url: mailto:customerservice@onwarddelivery.com
- group: agent
  href: https://artifacts.apis.io/onward-delivery/llms/onward-delivery-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onward-delivery-llms.txt
- group: auth
  href: https://artifacts.apis.io/onward-delivery/security/onward-delivery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onward-delivery-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/onward-delivery/terms/onward-delivery-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onward-delivery-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onward-delivery/privacy/onward-delivery-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onward-delivery-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onward-delivery/eligibility/onward-delivery-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onward-delivery-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onward-delivery/ai-preferences/onward-delivery-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onward-delivery-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/onward-delivery/data-license/onward-delivery-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onward-delivery-data-license.yml
created: '2026-07-17'
description: 'Onward Delivery is a Denver, Colorado final-mile logistics platform, backed by Techstars, that specializes in "big and bulky" deliveries by smart-matching shippers and brokers with a nationwide network of 1,000+ box-truck carriers to better utilize otherwise-empty truck capacity. The company operates a real developer surface: a Theneo-hosted API reference at docs.onwarddelivery.com documenting a versioned (v1) REST API at api.onwarddelivery.com, organized into demand, supply, and WMS surfaces. Documented operations cover orders (create, list, update, cancel, price, order status, and manifest submission), draft manifests (create, get, list), partners (create, get, list, update, delete), subscriptions (create, get, list, update, delete), routes, jobs, activity ingest, events, and webhook management. Shipper and carrier applications run at app.onwarddelivery.com, and the platform advertises 100+ live integrations with final-mile TMS and dispatch partners.'
image: https://cdn.prod.website-files.com/64402c2c8413960fc3e268ed/64402c2c8413961d0ce26927_Logo-new-green.png
layout: provider
modified: '2026-07-20'
name: Onward Delivery
nav: Providers
network: true
overview: 'Onward Delivery is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Final Mile, Last Mile Delivery, and Freight.


  Onward Delivery''s developer surface includes documentation, API reference, authentication, changelog, engineering blog, pricing, signup flow, and 14 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 20.4
      score: 12.1
      weight: 0.15
    base: 20.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 19.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onward-delivery/onward-delivery-2026-08-07T190433.png
security:
- kind: domain-security
  name: Onward Delivery Domain Security
  slug: onward-delivery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onward-delivery
tags:
- Company
- Logistics
- Final Mile
- Last Mile Delivery
- Freight
- Shipping
- Transportation
- Supply Chain
- Carrier
website: https://onwarddelivery.com/
---
