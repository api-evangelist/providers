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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Logiwa Integration API is an RPC-over-HTTP interface with 81 documented operations covering products and kits, shipment orders and order details, purchase orders, receipt orders and receiving, inv
  name: Logiwa Integration API
  slug: logiwa-integration-api
- description: Logiwa's outbound event surface. Eleven documented topics deliver order status, receipt and purchase order status, inventory change, location update, movement, receipt, shipment tracking and consolida
  name: Logiwa Webhooks
  slug: logiwa-webhooks
artifact_total: 14
asyncapis:
- description: ''
  name: Logiwa Webhooks
  slug: logiwa-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.logiwa.com/blog/feed
- group: company
  title: ''
  type: Website
  url: https://www.logiwa.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.logiwa.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.logiwa.com/?id=5df0d8bfe6466c2eec992f31
- group: docs
  title: ''
  type: APIReference
  url: https://developer.logiwa.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.logiwa.com/?id=5df0d8bfe6466c2eec992f31
- group: company
  title: ''
  type: Blog
  url: https://www.logiwa.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.logiwa.com/contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.logiwa.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.logiwa.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/logiwa/authentication/logiwa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/logiwa-authentication.yml
- group: auth
  href: https://artifacts.apis.io/logiwa/scopes/logiwa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/logiwa-scopes.yml
- group: design
  href: https://artifacts.apis.io/logiwa/conventions/logiwa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/logiwa-conventions.yml
- group: design
  href: https://artifacts.apis.io/logiwa/errors/logiwa-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/logiwa-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/logiwa/rate-limits/logiwa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/logiwa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/logiwa/plans/logiwa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/logiwa-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/logiwa/lifecycle/logiwa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/logiwa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/logiwa/conformance/logiwa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logiwa-conformance.yml
- group: auth
  href: https://artifacts.apis.io/logiwa/security/logiwa-trust-center.yml
  title: ''
  type: Compliance
  url: security/logiwa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/logiwa/security/logiwa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/logiwa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/logiwa/security/logiwa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logiwa-domain-security.yml
- group: design
  href: https://artifacts.apis.io/logiwa/data-model/logiwa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/logiwa-data-model.yml
- group: build
  href: https://artifacts.apis.io/logiwa/packages/logiwa-packages.yml
  title: ''
  type: Packages
  url: packages/logiwa-packages.yml
- group: design
  href: https://artifacts.apis.io/logiwa/asyncapi/logiwa-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/logiwa-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/logiwa/well-known/logiwa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/logiwa-well-known.yml
- group: agent
  href: https://artifacts.apis.io/logiwa/llms/logiwa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logiwa-llms.txt
- group: agent
  href: https://artifacts.apis.io/logiwa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/logiwa/privacy/logiwa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/logiwa-privacy-policy.yml
created: '2026-08-25'
description: 'Logiwa is a Chicago-based cloud fulfillment software company whose flagship product, Logiwa IO, is a warehouse management and fulfillment management system (WMS/FMS) built for high-volume B2C and DTC brands, wholesalers and third-party logistics providers (3PLs). Logiwa exposes a documented Integration API covering products, shipment orders, purchase orders, receipt orders, inventory, locations, count plans, documents, warehouse tasks, transaction history and 3PL billing, plus an eleven-topic webhook surface for order, inventory, movement and shipment tracking events. The API is an RPC-over-POST design: 81 documented operations, all reached by POST to /en/api/IntegrationApi/{Method} on a per-tenant host, authenticated with an OAuth 2.0 password grant that yields a bearer token. Logiwa publishes no OpenAPI, AsyncAPI or other machine-readable contract, and no first-party SDKs; the reference is a JavaScript-rendered developer portal and API credentials are provisioned by sales
  rather than self-service.'
finops:
- has_sources: true
  method: derived
  name: Logiwa Finops
  primary_unit: ''
  service_category: ''
  slug: logiwa-finops
  template: true
image: https://developer.logiwa.com/Content/img/logiwa_new_logo.png
layout: provider
modified: '2026-10-06'
name: Logiwa
nav: Providers
network: true
overview: 'Logiwa is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Warehouse Management, Fulfillment, Logistics, and Supply Chain.


  The Logiwa catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Logiwa''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, authentication, and 21 more developer resources.'
plans:
- name: Logiwa Plans Pricing
  plan_count: 0
  slug: logiwa-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 6
  name: Logiwa Rate Limits
  slug: logiwa-rate-limits
scopes:
- name: Logiwa Scopes
  scope_count: 3
  slug: logiwa-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    base: 42.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.29
  coverage:
    artifact_dirs: 26
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 44.3
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/logiwa/logiwa-2026-09-02T150306.png
security:
- kind: authentication
  name: Logiwa Authentication
  slug: logiwa-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Logiwa Domain Security
  slug: logiwa-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Logiwa Vulnerability Disclosure
  slug: logiwa-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Logiwa Trust Center
  slug: logiwa-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: logiwa-carrier-partner-integration
  slug: logiwa-carrier-partner-integration
  url: https://artifacts.apis.io/logiwa/skills/logiwa-carrier-partner-integration.md
- name: logiwa-inventory-sync
  slug: logiwa-inventory-sync
  url: https://artifacts.apis.io/logiwa/skills/logiwa-inventory-sync.md
- name: logiwa-order-intake-and-fulfillment
  slug: logiwa-order-intake-and-fulfillment
  url: https://artifacts.apis.io/logiwa/skills/logiwa-order-intake-and-fulfillment.md
slug: logiwa
tags:
- Company
- Warehouse Management
- Fulfillment
- Logistics
- Supply Chain
- Inventory
- Order Management
- Third Party Logistics
- E-Commerce
- Shipping
- Webhook
- Software-as-a-Service
website: https://www.logiwa.com/
---
