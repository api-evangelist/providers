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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Turvo Agentic Access
  operation_count: 24
  slug: turvo-agentic-access
  summary_line: 24 operations · 13 acting
api_count: 1
apis:
- baseURL: https://publicapi.turvo.com/v1
  baseurl_source: declared
  description: Customers, shippers, and business partners.
  name: Turvo Accounts API
  slug: turvo-accounts-api
- baseURL: https://publicapi.turvo.com/v1
  baseurl_source: declared
  description: OAuth 2.0 token exchange for the Public API.
  name: Turvo Authentication API
  slug: turvo-authentication-api
- baseURL: https://publicapi.turvo.com/v1
  baseurl_source: declared
  description: Transportation providers hauling freight.
  name: Turvo Carriers API
  slug: turvo-carriers-api
- baseURL: https://publicapi.turvo.com/v1
  baseurl_source: declared
  description: Facility and address master used as shipment stops.
  name: Turvo Locations API
  slug: turvo-locations-api
- baseURL: https://publicapi.turvo.com/v1
  baseurl_source: declared
  description: Customer demand records planned into shipments.
  name: Turvo Orders API
  slug: turvo-orders-api
- baseURL: https://publicapi.turvo.com/v1
  baseurl_source: declared
  description: Freight loads - the core shipment object in Turvo.
  name: Turvo Shipments API
  slug: turvo-shipments-api
- baseURL: https://publicapi.turvo.com/v1
  baseurl_source: declared
  description: Real-time location updates and status milestones on a shipment.
  name: Turvo Tracking API
  slug: turvo-tracking-api
artifact_total: 23
collections:
- collection_type: open
  name: Turvo Public Accounts API
  slug: open-turvo-accounts-api
- collection_type: open
  name: Turvo Public Accounts Authentication API
  slug: open-turvo-authentication-api
- collection_type: open
  name: Turvo Public Accounts Carriers API
  slug: open-turvo-carriers-api
- collection_type: open
  name: Turvo Public Accounts Locations API
  slug: open-turvo-locations-api
- collection_type: open
  name: Turvo Public Accounts Orders API
  slug: open-turvo-orders-api
- collection_type: open
  name: Turvo Public Accounts Shipments API
  slug: open-turvo-shipments-api
- collection_type: open
  name: Turvo Public Accounts Tracking API
  slug: open-turvo-tracking-api
- collection_type: open
  name: Turvo Public API
  slug: open-turvo
common:
- group: company
  title: ''
  type: Blog
  url: https://turvo.com/resources/articles/
- group: company
  title: ''
  type: BlogRSS
  url: https://turvo.com/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://turvo.com/pricing/
- group: other
  href: https://artifacts.apis.io/turvo/capabilities/turvo-capability-edges.yml
  title: Turvo Business Capability Map
  type: CapabilityMap
  url: capabilities/turvo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/turvo/agentic-access/turvo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/turvo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/turvo/security/turvo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turvo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/turvo/authentication/turvo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/turvo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/turvo
- group: company
  title: ''
  type: Website
  url: https://turvo.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.turvo.com/hc/en-us/sections/12970447299987-API-Documentation
- group: commercial
  href: https://artifacts.apis.io/turvo/plans/turvo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/turvo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/turvo/rate-limits/turvo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/turvo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/turvo/finops/turvo-finops.yml
  title: ''
  type: FinOps
  url: finops/turvo-finops.yml
created: '2026-07-05'
description: Turvo is a collaborative cloud transportation management system (TMS) that unifies shippers, freight brokers, and carriers on a single real-time platform. Its self-service Public API is a JSON REST interface (base https://publicapi.turvo.com) secured with OAuth 2.0 plus a per-tenant API key, covering shipments, orders, locations, accounts (customers), and carriers, with event-driven webhooks for status changes and location updates. API credentials and the interactive reference are provisioned per tenant from the API profile inside the Turvo application, so the surface is self-serve for Turvo customers rather than openly public.
finops:
- has_sources: true
  method: generated
  name: Turvo Finops
  primary_unit: ''
  service_category: Logistics and Supply Chain Software
  slug: turvo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/turvo.png
layout: provider
modified: '2026-10-06'
name: Turvo
nav: Providers
network: true
overview: 'Turvo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Accounts API, Authentication API, Carriers API, and 4 more. Tagged areas include Logistics, Transportation Management System, TMS, Supply Chain, and Freight.


  The Turvo catalog on APIs.io includes 1 Spectral governance ruleset.


  Turvo''s developer surface includes engineering blog, pricing, authentication, documentation, and 9 more developer resources.'
plans:
- name: Turvo Plans Pricing
  plan_count: 2
  slug: turvo-plans-pricing
- name: Turvo Price Estimates
  plan_count: 0
  slug: turvo-price-estimates
random_paper: 16
rate_limits:
- limit_count: 3
  name: Turvo Rate Limits
  slug: turvo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Turvo API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: turvo-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.92
      facet: regulatory
      mean: 20.4
      score: 7.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 60.6
    developer_ergonomics: 26.7
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/turvo/turvo-2026-09-02T164550.png
security:
- kind: authentication
  name: Turvo Authentication
  slug: turvo-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Turvo Domain Security
  slug: turvo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: turvo
tags:
- Logistics
- Transportation Management System
- TMS
- Supply Chain
- Freight
- Shipments
- Carrier
website: https://turvo.com
---
