---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Shipwell Agentic Access
  operation_count: 19
  slug: shipwell-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.shipwell.com/v2
  baseurl_source: declared
  description: Carriers, carrier relationships, and carrier assignments. (partly confirmed)
  name: Shipwell Carriers API
  slug: shipwell-carriers-api
- baseURL: https://api.shipwell.com/v2
  baseurl_source: declared
  description: Orders and purchase orders consolidated onto shipments. (modeled)
  name: Shipwell Orders API
  slug: shipwell-orders-api
- baseURL: https://api.shipwell.com/v2
  baseurl_source: declared
  description: Rates, quotes, RFQs, spot negotiations, and carrier bids. (modeled)
  name: Shipwell Quoting API
  slug: shipwell-quoting-api
- baseURL: https://api.shipwell.com/v2
  baseurl_source: declared
  description: Multimodal freight shipments - the central platform resource. (confirmed)
  name: Shipwell Shipments API
  slug: shipwell-shipments-api
- baseURL: https://api.shipwell.com/v2
  baseurl_source: declared
  description: Real-time supply-chain events and webhook subscriptions. (partly confirmed)
  name: Shipwell Events & Webhooks API
  slug: shipwell-events-webhooks-api
artifact_total: 18
collections:
- collection_type: open
  name: Shipwell v2 Core Carriers API
  slug: open-shipwell-carriers-api
- collection_type: open
  name: Shipwell v2 Core Carriers Events and Webhooks API
  slug: open-shipwell-events-and-webhooks-api
- collection_type: open
  name: Shipwell v2 Core Carriers Orders API
  slug: open-shipwell-orders-api
- collection_type: open
  name: Shipwell v2 Core Carriers Quoting API
  slug: open-shipwell-quoting-api
- collection_type: open
  name: Shipwell v2 Core Carriers Shipments API
  slug: open-shipwell-shipments-api
- collection_type: open
  name: Shipwell v2 Core API
  slug: open-shipwell
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.shipwell.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/shipwell/capabilities/shipwell-capability-edges.yml
  title: Shipwell Business Capability Map
  type: CapabilityMap
  url: capabilities/shipwell-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shipwell/agentic-access/shipwell-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shipwell-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shipwell/security/shipwell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipwell-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shipwell/authentication/shipwell-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipwell-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.shipwell.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shipwell
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shipwell.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.shipwell.com/request-a-demo
- group: commercial
  href: https://artifacts.apis.io/shipwell/plans/shipwell-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipwell-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shipwell/rate-limits/shipwell-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shipwell-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shipwell/finops/shipwell-finops.yml
  title: ''
  type: FinOps
  url: finops/shipwell-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.shipwell.com/blog
created: '2026-07-05'
description: Shipwell is an AI-powered transportation management system (TMS) and freight execution platform for shippers, brokers, and carriers. The Shipwell v2 Core API lets developers plan, rate, tender, book, track, and settle multimodal freight - parcel, LTL, truckload, intermodal, rail, and ocean - programmatically. It covers shipments, quoting and rating, carrier management, purchase orders and orders, documents, tenders, freight pay and audit, and a real-time events and webhooks surface. The production base URL is https://api.shipwell.com/v2 (the newer Orders API is served under https://api.shipwell.com without the /v2 prefix), with a fully separate sandbox at https://sandbox-api.shipwell.com/v2. Requests are authenticated with company-scoped API keys passed in the Authorization header. Access to the full platform and API is enterprise and contract-gated.
finops:
- has_sources: true
  method: generated
  name: Shipwell Finops
  primary_unit: ''
  service_category: Logistics and Supply Chain
  slug: shipwell-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shipwell.png
layout: provider
modified: '2026-10-06'
name: Shipwell
nav: Providers
network: true
overview: 'Shipwell publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Carriers API, Orders API, Quoting API, and 2 more. Tagged areas include Transportation Management, TMS, Freight, Logistics, and Shipping.


  The Shipwell catalog on APIs.io includes 1 Spectral governance ruleset.


  Shipwell''s developer surface includes authentication, documentation, signup flow, engineering blog, and 9 more developer resources.'
plans:
- name: Shipwell Plans Pricing
  plan_count: 3
  slug: shipwell-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Shipwell Rate Limits
  slug: shipwell-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Shipwell API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: shipwell-rules
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.67
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 22.0
    developer_ergonomics: 29.1
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 20.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shipwell/shipwell-2026-09-02T155238.png
security:
- kind: authentication
  name: Shipwell Authentication
  slug: shipwell-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Shipwell Domain Security
  slug: shipwell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shipwell
tags:
- Transportation Management
- TMS
- Freight
- Logistics
- Shipping
- Supply Chain
website: https://www.shipwell.com/
---
