---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: RecVue Agentic Access
  operation_count: 21
  slug: recvue-agentic-access
  summary_line: 21 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.recvue.com/api/v2.0
  baseurl_source: declared
  description: OAuth2 client-credentials token issuance.
  name: RecVue Authentication API
  slug: recvue-authentication-api
- baseURL: https://api.recvue.com/api/v2.0
  baseurl_source: declared
  description: Bill runs and invoice generation.
  name: RecVue Billing API
  slug: recvue-billing-api
- baseURL: https://api.recvue.com/api/v2.0
  baseurl_source: declared
  description: Dated billing schedule records.
  name: RecVue Billing Schedules API
  slug: recvue-billing-schedules-api
- baseURL: https://api.recvue.com/api/v2.0
  baseurl_source: declared
  description: Customer accounts, sites, and contacts.
  name: RecVue Customers API
  slug: recvue-customers-api
- baseURL: https://api.recvue.com/api/v2.0
  baseurl_source: declared
  description: Invoices and adjustments (AR integration).
  name: RecVue Invoices API
  slug: recvue-invoices-api
- baseURL: https://api.recvue.com/api/v2.0
  baseurl_source: declared
  description: Order and order-line lifecycle (order-to-cash).
  name: RecVue Orders API
  slug: recvue-orders-api
- baseURL: https://api.recvue.com/api/v2.0
  baseurl_source: declared
  description: Price lists, tier pricing, and pricing rules.
  name: RecVue Pricing API
  slug: recvue-pricing-api
- baseURL: https://api.recvue.com/api/v2.0
  baseurl_source: declared
  description: Asynchronous concurrent programs (bill runs, revenue, exports).
  name: RecVue Programs API
  slug: recvue-programs-api
- baseURL: https://api.recvue.com/api/v2.0
  baseurl_source: declared
  description: ASC 606 / IFRS 15 revenue-contract configuration.
  name: RecVue Revenue Recognition API
  slug: recvue-revenue-recognition-api
- baseURL: https://api.recvue.com/api/v2.0
  baseurl_source: declared
  description: Usage/delivery ingestion for consumption billing.
  name: RecVue Usage API
  slug: recvue-usage-api
artifact_total: 28
collections:
- collection_type: open
  name: RecVue Authentication API
  slug: open-recvue-authentication-api
- collection_type: open
  name: RecVue Authentication Billing API
  slug: open-recvue-billing-api
- collection_type: open
  name: RecVue Authentication Billing Schedules API
  slug: open-recvue-billing-schedules-api
- collection_type: open
  name: RecVue Authentication Customers API
  slug: open-recvue-customers-api
- collection_type: open
  name: RecVue Authentication Invoices API
  slug: open-recvue-invoices-api
- collection_type: open
  name: RecVue Authentication Orders API
  slug: open-recvue-orders-api
- collection_type: open
  name: RecVue Authentication Pricing API
  slug: open-recvue-pricing-api
- collection_type: open
  name: RecVue Authentication Programs API
  slug: open-recvue-programs-api
- collection_type: open
  name: RecVue Authentication Revenue Recognition API
  slug: open-recvue-revenue-recognition-api
- collection_type: open
  name: RecVue Authentication Usage API
  slug: open-recvue-usage-api
- collection_type: open
  name: RecVue API
  slug: open-recvue
common:
- group: auth
  href: https://artifacts.apis.io/recvue/security/recvue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recvue-domain-security.yml
- group: other
  href: https://artifacts.apis.io/recvue/capabilities/recvue-capability-edges.yml
  title: RecVue Business Capability Map
  type: CapabilityMap
  url: capabilities/recvue-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/recvue/agentic-access/recvue-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recvue-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/recvue/authentication/recvue-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recvue-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/recvue
- group: company
  title: ''
  type: Website
  url: https://www.recvue.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.recvue.com/
- group: commercial
  href: https://artifacts.apis.io/recvue/plans/recvue-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recvue-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/recvue/rate-limits/recvue-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/recvue-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/recvue/finops/recvue-finops.yml
  title: ''
  type: FinOps
  url: finops/recvue-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.recvue.com/resources/
created: '2026-07-11'
description: RecVue is an enterprise revenue management platform (RevOS - the Revenue Operating System) that unifies complex billing, revenue recognition, order-to-cash, usage-based monetization, and partner settlements for the office of the CFO. It automates recurring, usage, milestone, and hybrid billing models and recognizes revenue in compliance with ASC 606 and IFRS 15, with performance-obligation tracking, allocation, deferral, and audit trails. RecVue is API-first and exposes a documented, RESTful developer API (JSON, OAuth2 client-credentials, a Bulk API for large data sets, and official Node, Ruby, JavaScript, and Python client libraries) covering orders, order lines, bill runs, billing schedules, pricing, usage/deliveries, customers, invoices/adjustments, and revenue contracts. The platform is enterprise/sales-gated for provisioning (production and sandbox tenants), but the API reference is public at developer.recvue.com.
finops:
- has_sources: true
  method: generated
  name: RecVue Finops
  primary_unit: ''
  service_category: Financial Applications and Revenue Management
  slug: recvue-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/recvue.png
layout: provider
modified: '2026-07-11'
name: RecVue
nav: Providers
network: true
overview: 'RecVue publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authentication API, Billing API, Billing Schedules API, and 7 more. Tagged areas include Revenue Recognition, ASC 606, Billing, Order-to-Cash, and Revenue Management.


  The RecVue catalog on APIs.io includes 1 Spectral governance ruleset.


  RecVue''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: RecVue Plans Pricing
  plan_count: 1
  slug: recvue-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: RecVue Rate Limits
  slug: recvue-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: RecVue API Rules
  rule_count: 62
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 6
  slug: recvue-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 28.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.45
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 47.4
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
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
    score: 22.2
screenshot: https://apis.io/screenshots/recvue/recvue-2026-09-02T153111.png
security:
- kind: authentication
  name: RecVue Authentication
  slug: recvue-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: RecVue Domain Security
  slug: recvue-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: recvue
tags:
- Revenue Recognition
- ASC 606
- Billing
- Order-to-Cash
- Revenue Management
- Usage-Based Billing
- Partner Settlements
- IFRS 15
- Subscription Billing
- Enterprise
website: https://www.recvue.com/
---
