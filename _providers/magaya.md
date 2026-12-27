---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Magaya Agentic Access
  operation_count: 14
  slug: magaya-agentic-access
  summary_line: 14 operations · 4 acting
api_count: 1
apis:
- baseURL: https://SYSTEMID.magayacloud.com/api
  baseurl_source: declared
  description: Accounts-receivable invoices and their charge lines.
  name: Magaya Invoices API
  slug: magaya-invoices-api
- baseURL: https://SYSTEMID.magayacloud.com/api
  baseurl_source: declared
  description: Item and commodity master data referenced across transactions.
  name: Magaya Items API
  slug: magaya-items-api
- baseURL: https://SYSTEMID.magayacloud.com/api
  baseurl_source: declared
  description: Air, ocean, and ground shipment records and their tracking events.
  name: Magaya Shipments API
  slug: magaya-shipments-api
- baseURL: https://SYSTEMID.magayacloud.com/api
  baseurl_source: declared
  description: Generic Magaya transaction documents - orders, bookings, quotes, releases.
  name: Magaya Transactions API
  slug: magaya-transactions-api
- baseURL: https://SYSTEMID.magayacloud.com/api
  baseurl_source: declared
  description: Cargo received into a Magaya-managed warehouse and inventory balances.
  name: Magaya Warehouse Receipts API
  slug: magaya-warehouse-receipts-api
artifact_total: 18
collections:
- collection_type: open
  name: Magaya API (Modeled) Invoices API
  slug: open-magaya-invoices-api
- collection_type: open
  name: Magaya API (Modeled) Invoices Items API
  slug: open-magaya-items-api
- collection_type: open
  name: Magaya API (Modeled) Invoices Shipments API
  slug: open-magaya-shipments-api
- collection_type: open
  name: Magaya API (Modeled) Invoices Transactions API
  slug: open-magaya-transactions-api
- collection_type: open
  name: Magaya API (Modeled) Invoices Warehouse Receipts API
  slug: open-magaya-warehouse-receipts-api
- collection_type: open
  name: Magaya API (Modeled)
  slug: open-magaya
common:
- group: company
  title: ''
  type: Blog
  url: https://www.magaya.com/insights-by-magaya/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.magaya.com/feed/
- group: other
  href: https://artifacts.apis.io/magaya/capabilities/magaya-capability-edges.yml
  title: Magaya Business Capability Map
  type: CapabilityMap
  url: capabilities/magaya-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/magaya/agentic-access/magaya-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/magaya-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/magaya/security/magaya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magaya-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/magaya/authentication/magaya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/magaya-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/magaya-dev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/magaya-corporation-inc-
- group: company
  title: ''
  type: Website
  url: https://www.magaya.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.magaya.com/s/document-item?language=en_US&bundleId=magaya-api
- group: docs
  title: ''
  type: APIReference
  url: https://developer.qwykportals.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.magaya.com/start-here/
- group: commercial
  href: https://artifacts.apis.io/magaya/plans/magaya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magaya-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/magaya/rate-limits/magaya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/magaya-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/magaya/finops/magaya-finops.yml
  title: ''
  type: FinOps
  url: finops/magaya-finops.yml
created: '2026-07-05'
description: Magaya is a logistics and supply chain software company whose cloud Digital Freight Platform runs freight forwarding, warehouse management, customs compliance, rate management, and a digital customer experience portal. Magaya exposes programmatic access to the logistics objects inside a customer's system - Shipments, Warehouse Receipts, Invoices, Items, and financial Transactions - through the Magaya API (a SOAP/XML Web Service) and the newer Magaya Open API collection of web services, plus a REST Digital Freight Portal API inherited from the Qwyk acquisition. API access is gated behind a Magaya subscription and a dedicated API user configured in the customer's own tenant (base URL of the form https://SYSTEMID.magayacloud.com/api); the reference documentation is public but runtime access requires a licensed system, so the resource paths below are honestly modeled from Magaya's published object model rather than confirmed against an open self-serve reference.
finops:
- has_sources: true
  method: generated
  name: Magaya Finops
  primary_unit: ''
  service_category: Logistics and Supply Chain Software
  slug: magaya-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/magaya.png
layout: provider
modified: '2026-10-06'
name: Magaya
nav: Providers
network: true
overview: 'Magaya publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Invoices API, Items API, Shipments API, and 2 more. Tagged areas include Logistics, Supply Chain, Freight Forwarding, Warehouse Management, and Shipping.


  The Magaya catalog on APIs.io includes 1 Spectral governance ruleset.


  Magaya''s developer surface includes engineering blog, authentication, documentation, API reference, signup flow, and 10 more developer resources.'
plans:
- name: Magaya Plans Pricing
  plan_count: 2
  slug: magaya-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Magaya Rate Limits
  slug: magaya-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Magaya API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: magaya-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.24
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 29.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/magaya/magaya-2026-07-25T225839.png
security:
- kind: authentication
  name: Magaya Authentication
  slug: magaya-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Magaya Domain Security
  slug: magaya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: magaya
tags:
- Logistics
- Supply Chain
- Freight Forwarding
- Warehouse Management
- Shipping
- Customs
- Transportation
website: https://www.magaya.com/
---
