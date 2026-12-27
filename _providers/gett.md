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
    event_surface_described: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Gett Agentic Access
  operation_count: 17
  slug: gett-agentic-access
  summary_line: 17 operations · 9 acting
api_count: 1
apis:
- baseURL: https://business-api.gett.com
  baseurl_source: declared
  description: OAuth 2.0 token management
  name: Gett Authentication API
  slug: gett-authentication-api
- baseURL: https://business-api.gett.com
  baseurl_source: declared
  description: Employee account management
  name: Gett Employee Management API
  slug: gett-employee-management-api
- baseURL: https://business-api.gett.com
  baseurl_source: declared
  description: Receipt retrieval and financial operations
  name: Gett Finance API
  slug: gett-finance-api
- baseURL: https://business-api.gett.com
  baseurl_source: declared
  description: Ride booking and management operations
  name: Gett Orders API
  slug: gett-orders-api
- baseURL: https://business-api.gett.com
  baseurl_source: declared
  description: Available ride products and services
  name: Gett Products API
  slug: gett-products-api
- baseURL: https://business-api.gett.com
  baseurl_source: declared
  description: Webhook subscription management
  name: Gett Webhooks API
  slug: gett-webhooks-api
artifact_total: 29
collections:
- collection_type: open
  name: Gett Business Authentication API
  slug: open-gett-authentication-api
- collection_type: open
  name: Gett Business Authentication Employee Management API
  slug: open-gett-employee-management-api
- collection_type: open
  name: Gett Business Authentication Finance API
  slug: open-gett-finance-api
- collection_type: open
  name: Gett Business Authentication Orders API
  slug: open-gett-orders-api
- collection_type: open
  name: Gett Business Authentication Products API
  slug: open-gett-products-api
- collection_type: open
  name: Gett Business Authentication Webhooks API
  slug: open-gett-webhooks-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.gett.com/blog/
- group: other
  href: https://artifacts.apis.io/gett/capabilities/gett-capability-edges.yml
  title: Gett Business Capability Map
  type: CapabilityMap
  url: capabilities/gett-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://gett.com
- group: agent
  href: https://artifacts.apis.io/gett/agentic-access/gett-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gett-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gett/security/gett-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gett-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gett/security/gett-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gett-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gett/authentication/gett-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gett-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.gett.com/docs/introduction
- group: auth
  title: ''
  type: Authentication
  url: https://developer.gett.com/docs/authorization
- group: operate
  title: ''
  type: StatusPage
  url: https://gett2.statuspage.io/
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/gett/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/gett/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/gett/refs/heads/main/finops/finops.yml
- group: other
  href: https://artifacts.apis.io/gett/compliance/gett-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gett-compliance.yml
created: '2026-06-13'
description: Gett is a corporate ground transportation platform offering a REST API for booking on-demand and pre-scheduled rides, managing business travel accounts, handling employee records, accessing order receipts, and integrating with expense management systems. The API supports multi-passenger, multi-stop, and multi-dropoff scenarios and connects businesses with a global supplier network of taxis, black cars, and private-hire vehicles.
examples:
- key_count: 3
  name: Create Order Request
  slug: create-order-request
- key_count: 3
  name: Create Order Response
  slug: create-order-response
- key_count: 3
  name: Oauth Token Request
  slug: oauth-token-request
- key_count: 3
  name: Oauth Token Response
  slug: oauth-token-response
- key_count: 3
  name: Webhook Event
  slug: webhook-event
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gett.png
json_schemas:
- name: Employee
  property_count: 9
  slug: employee
- name: Order
  property_count: 16
  slug: order
- name: WebhookSubscription
  property_count: 7
  slug: webhook-subscription
jsonld:
- class_count: 19
  name: context Context
  property_count: 10
  slug: context
layout: provider
modified: '2026-10-06'
name: Gett
nav: Providers
network: true
overview: 'Gett publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Employee Management API, Finance API, and 3 more. Tagged areas include Ground Transportation, Corporate Travel, Ride Booking, Business Travel, and Expense Management.


  The Gett catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gett''s developer surface includes engineering blog, authentication, documentation, and 11 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 36
rate_limits:
- limit_count: 1
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Gett — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: gett-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.55
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.3
    catalog_earned_first_party: 0.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 59.9
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gett/gett-2026-06-20T181812.png
security:
- kind: authentication
  name: Gett Authentication
  slug: gett-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gett Domain Security
  slug: gett-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gett Trust Center
  slug: gett-trust-center
  summary_line: ISO 27001, ISO 27018, PCI DSS, GDPR
slug: gett
tags:
- Ground Transportation
- Corporate Travel
- Ride Booking
- Business Travel
- Expense Management
website: https://gett.com
---
