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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Uber Direct Agentic Access
  operation_count: 3
  slug: uber-direct-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Uber Direct API (DaaS) for quoting, creating, tracking, and managing deliveries through the Uber courier network. Includes Direct, Organizations, Courier Pick & Pack, Refund, and Business Location Man
  name: Uber Direct API
  slug: uber-direct-api
- baseURL: https://api.uber.com/v1/customers
  baseurl_source: declared
  description: The Customers API from Uber Direct — 2 operation(s) for customers.
  name: Uber Direct Customers API
  phrasing_intents:
  - id: createDeliveryQuote
    intent: Get a quote to deliver an item
    question: How much will it cost to deliver an item from my store to a customer?
  - id: createDelivery
    intent: Create a delivery from a quote
    question: How do I turn a delivery quote into an actual delivery?
  - id: listDeliveries
    intent: List a customer's deliveries
    question: What deliveries have I created for a customer?
  phrasing_ops: 3
  slug: uber-direct-customers-api
artifact_total: 12
collections:
- collection_type: open
  name: Uber Direct Customers API
  slug: open-uber-direct-customers-api
- collection_type: open
  name: Uber Direct API
  slug: open-uber-direct
common:
- group: other
  href: https://artifacts.apis.io/uber-direct/capabilities/uber-direct-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/uber-direct-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/uber-direct/agentic-access/uber-direct-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uber-direct-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uber-direct/security/uber-direct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uber-direct-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uber-direct/authentication/uber-direct-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uber-direct-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uber-direct/scopes/uber-direct-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/uber-direct-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uber
- group: company
  title: ''
  type: Website
  url: https://www.uber.com/us/en/business/services/deliveries/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.uber.com/docs/deliveries
- group: commercial
  href: https://artifacts.apis.io/uber-direct/plans/uber-direct-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uber-direct-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uber-direct/rate-limits/uber-direct-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uber-direct-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uber-direct/finops/uber-direct-finops.yml
  title: ''
  type: FinOps
  url: finops/uber-direct-finops.yml
created: '2026-05-08'
description: Uber Direct is Uber's last-mile delivery-as-a-service platform that lets merchants dispatch couriers via the Uber network for on-demand and scheduled deliveries.
finops:
- has_sources: true
  method: generated
  name: Uber Direct Finops
  primary_unit: ''
  service_category: Logistics
  slug: uber-direct-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uber-direct.png
layout: provider
modified: '2026-05-08'
name: Uber Direct
nav: Providers
network: true
overview: 'Uber Direct publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Customers API, and 1 more. Tagged areas include Logistics, Last Mile Delivery, Couriers, Fulfillment, and DaaS.


  The Uber Direct catalog on APIs.io includes 1 Spectral governance ruleset.


  Uber Direct''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Uber Direct Plans Pricing
  plan_count: 1
  slug: uber-direct-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Uber Direct Rate Limits
  slug: uber-direct-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Uber Direct API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: uber-direct-rules
scopes:
- name: Uber Direct Scopes
  scope_count: 1
  slug: uber-direct-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.83
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 25.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uber-direct/uber-direct-2026-06-20T195931.png
security:
- kind: authentication
  name: Uber Direct Authentication
  slug: uber-direct-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Uber Direct Domain Security
  slug: uber-direct-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uber-direct
tags:
- Logistics
- Last Mile Delivery
- Couriers
- Fulfillment
- DaaS
website: https://www.uber.com/us/en/business/services/deliveries/
---
