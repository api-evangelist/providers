---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: raute-io Agentic Access
  operation_count: 9
  slug: raute-io-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://www.raute.io/api/v1
  baseurl_source: declared
  description: Read drivers and link them to ids in your own system.
  name: raute-io Drivers API
  phrasing_intents:
  - id: getDrivers
    intent: List drivers
    question: Which drivers are linked to my own system?
  - id: patchDriversById
    intent: Link a driver to an external id
    question: How do I link a driver to an id in my own system?
  phrasing_ops: 2
  slug: raute-io-drivers-api
- baseURL: https://www.raute.io/api/v1
  baseurl_source: declared
  description: Create, read, update and cancel delivery orders.
  name: raute-io Orders API
  phrasing_intents:
  - id: getOrders
    intent: List orders
    question: Which orders have I created?
  - id: postOrders
    intent: Create an order
    question: How do I add a stop to a delivery route?
  - id: getOrdersById
    intent: Read one order
    question: What are the details of a single order?
  - id: patchOrdersById
    intent: Update an order
    question: Can I change the delivery date of an order?
  - id: deleteOrdersById
    intent: Cancel an order
    question: How do I cancel an order I no longer need delivered?
  phrasing_ops: 5
  slug: raute-io-orders-api
- baseURL: https://www.raute.io/api/v1
  baseurl_source: declared
  description: Where an order is, its ETA and its driver.
  name: raute-io Tracking API
  phrasing_intents:
  - id: getOrdersByIdTracking
    intent: Track one order by Raute id
    question: Where is a specific order on its delivery route?
  - id: getOrdersTracking
    intent: Look up order tracking by external id
    question: Can I find an order's tracking using my own external id?
  phrasing_ops: 2
  slug: raute-io-tracking-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/raute-io/capabilities/raute-io-capability-edges.yml
  title: raute-io Business Capability Map
  type: CapabilityMap
  url: capabilities/raute-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/raute-io/mcp/raute-io-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/raute-io-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/raute-io/agentic-access/raute-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/raute-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/raute-io/plans/raute-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/raute-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/raute-io/rules/raute-io-rules.yml
  title: ''
  type: Spectral
  url: rules/raute-io-rules.yml
- group: design
  href: https://artifacts.apis.io/raute-io/json-ld/raute-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/raute-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/raute-io/vocabulary/raute-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/raute-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/raute-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/raute-io/data-model/raute-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/raute-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/raute-io/conventions/raute-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/raute-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/raute-io/authentication/raute-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/raute-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/raute-io/scopes/raute-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/raute-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/raute-io/errors/raute-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/raute-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/raute-io/conformance/raute-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/raute-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/raute-io/llms/raute-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raute-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/raute-io/well-known/raute-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raute-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/raute-io/hosts/raute-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raute-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/raute-io/vendors/raute-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/raute-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.raute.io/security/
- group: docs
  title: ''
  type: APIReference
  url: https://www.raute.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/raute-io/security/raute-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/raute-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/raute-io/security/raute-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raute-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://raute.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.raute.io/developer
- group: docs
  title: ''
  type: Documentation
  url: https://www.raute.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.raute.io/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.raute.io/support
- group: company
  title: ''
  type: Blog
  url: https://www.raute.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/raute-io
- group: operate
  title: ''
  type: Roadmap
  url: https://www.raute.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.raute.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.raute.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.raute.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.raute.io/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.raute.io/postman
- group: commercial
  href: https://artifacts.apis.io/raute-io/terms/raute-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/raute-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/raute-io/privacy/raute-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/raute-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/raute-io/eligibility/raute-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/raute-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/raute-io/data-license/raute-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/raute-io-data-license.yml
created: '2026-10-30'
description: Raute provides AI‑powered route planning and delivery management software for fleets of any size. Its platform uses artificial intelligence to read orders, optimise driver routes, and offer live tracking, supporting a free 7‑day trial without requiring a credit card. Founded in 2025, Raute serves US delivery operations across sectors such as medical equipment, food, and courier services, integrating with popular e‑commerce and logistics tools.
finops:
- has_sources: true
  method: derived
  name: raute-io Finops
  primary_unit: subscription
  service_category: ''
  slug: raute-io-finops
  template: false
image: https://www.raute.io/logo.png
json_schemas:
- name: Driver
  property_count: 6
  slug: raute-io-driver
- name: NewOrder
  property_count: 14
  slug: raute-io-new-order
- name: OrderPatch
  property_count: 10
  slug: raute-io-order-patch
- name: Order
  property_count: 31
  slug: raute-io-order
- name: Tracking
  property_count: 7
  slug: raute-io-tracking
jsonld:
- class_count: 7
  name: Raute Io Context
  property_count: 36
  slug: raute-io-context
layout: provider
modified: '2026-10-30'
name: raute-io
nav: Providers
network: true
overview: 'raute-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Drivers API, Orders API, and Tracking API. Tagged areas include Company, Logistics, Delivery, Route Planning, and Artificial Intelligence.


  The raute-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  raute-io''s developer surface includes authentication, API reference, documentation, getting-started guide, support, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: raute-io Plans Pricing
  plan_count: 3
  slug: raute-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: raute-io Rate Limits
  slug: raute-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: raute-io API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: raute-io-rules
scopes:
- name: raute-io Scopes
  scope_count: 3
  slug: raute-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 53.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.27
  coverage:
    artifact_dirs: 44
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 79.9
    developer_ergonomics: 27.2
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 60.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/raute-io/raute-io-2026-11-03T141940.png
security:
- kind: authentication
  name: raute-io Authentication
  slug: raute-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: raute-io Domain Security
  slug: raute-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: raute-io Vulnerability Disclosure
  slug: raute-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: orders
  slug: raute-io-orders-skill
  url: https://artifacts.apis.io/raute-io/skills/raute-io-orders-skill.md
slug: raute-io
tags:
- Company
- Logistics
- Delivery
- Route Planning
- Artificial Intelligence
- Fleet Management
website: https://raute.io/
---
