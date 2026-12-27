---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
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
    error_semantics: false
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Relay Delivery provides a REST API documented at https://docs.relay.delivery/api/v1.html and https://docs.relay.delivery/api/v2.html. The API offers order creation, status checks, and webhook events f
  name: Relay Delivery API
  slug: relay-delivery-api-2
- baseURL: https://api.relay.delivery/v1
  baseurl_source: declared
  description: Relay Delivery API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Relay Delivery API
  slug: relay-delivery-api
artifact_total: 6
asyncapis:
- description: ''
  name: Relay Delivery Webhooks
  slug: relay-delivery-webhooks
common:
- group: design
  href: https://artifacts.apis.io/relay-delivery/rules/relay-delivery-rules.yml
  title: ''
  type: Spectral
  url: rules/relay-delivery-rules.yml
- group: design
  href: https://artifacts.apis.io/relay-delivery/vocabulary/relay-delivery-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/relay-delivery-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/relay-delivery/asyncapi/relay-delivery-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/relay-delivery-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/relay-delivery/changelog/relay-delivery-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/relay-delivery-changelog.yml
- group: auth
  href: https://artifacts.apis.io/relay-delivery/authentication/relay-delivery-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relay-delivery-authentication.yml
- group: design
  href: https://artifacts.apis.io/relay-delivery/conformance/relay-delivery-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relay-delivery-conformance.yml
- group: other
  href: https://artifacts.apis.io/relay-delivery/hosts/relay-delivery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/relay-delivery-hosts.yml
- group: other
  href: https://artifacts.apis.io/relay-delivery/vendors/relay-delivery-vendors.yml
  title: ''
  type: Vendors
  url: vendors/relay-delivery-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.relay.delivery/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.relay.delivery/pricing-calculator
- group: docs
  title: ''
  type: Documentation
  url: https://docs.relay.delivery/
- group: auth
  href: https://artifacts.apis.io/relay-delivery/security/relay-delivery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relay-delivery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relay.delivery
coverage:
  checked: '2026-12-17'
  detail: Documentation pages list API endpoints but provide only HTML docs without a downloadable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.relay.delivery/api/v1.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Relay Delivery provides a logistics platform that consolidates orders from multiple e‑commerce and marketplace channels into a single dashboard, enabling merchants to fulfill, track, and manage shipments while reducing costs. The service integrates with popular storefronts, shipping carriers, and inventory systems, offering real‑time order syncing, automated label generation, and analytics to optimize delivery operations. By centralizing order data, Relay Delivery helps businesses scale efficiently without juggling disparate third‑party apps.
image: http://static1.squarespace.com/static/601ebc23252f67260bd1986f/t/60661a60b39841287d004c1e/1617304160602/social+share.png?format=1500w
layout: provider
modified: '2026-12-17'
name: Relay Delivery
nav: Providers
network: true
overview: 'Relay Delivery is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Shipping, and E-Commerce.


  The Relay Delivery catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Relay Delivery''s developer surface includes changelog, authentication, pricing, documentation, and 9 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Relay Delivery API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: relay-delivery-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 22.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.58
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 19.1
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Relay Delivery Authentication
  slug: relay-delivery-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Relay Delivery Domain Security
  slug: relay-delivery-domain-security
  summary_line: TLSv1.3 · HSTS
slug: relay-delivery
tags:
- Company
- Logistics
- Shipping
- E-Commerce
website: https://relay.delivery
---
