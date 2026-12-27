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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: SitesPlaced Agentic Access
  operation_count: 24
  slug: sitesplaced-com-agentic-access
  summary_line: 24 operations · 13 acting
api_count: 1
apis:
- baseURL: https://sitesplaced.com/api/v1
  baseurl_source: declared
  description: Which store a key belongs to.
  name: SitesPlaced Account API
  slug: sitesplaced-com-account-api
- baseURL: https://sitesplaced.com/api/v1
  baseurl_source: declared
  description: Prepare a cart on the store's SitesPlaced checkout.
  name: SitesPlaced Checkout API
  slug: sitesplaced-com-checkout-api
- baseURL: https://sitesplaced.com/api/v1
  baseurl_source: declared
  description: For plugins that connect another platform's shop. Connection key only, except the code exchange.
  name: SitesPlaced Connection API
  slug: sitesplaced-com-connection-api
- baseURL: https://sitesplaced.com/api/v1
  baseurl_source: declared
  description: This file.
  name: SitesPlaced Meta API
  slug: sitesplaced-com-meta-api
- baseURL: https://sitesplaced.com/api/v1
  baseurl_source: declared
  description: Read, send in, update and archive orders.
  name: SitesPlaced Orders API
  slug: sitesplaced-com-orders-api
- baseURL: https://sitesplaced.com/api/v1
  baseurl_source: declared
  description: The store's own catalogue, for headless sites. The store must be published.
  name: SitesPlaced Products API
  slug: sitesplaced-com-products-api
- baseURL: https://sitesplaced.com/api/v1
  baseurl_source: declared
  description: Order status for a shopper. Never returns a name, phone, email or address.
  name: SitesPlaced Tracking API
  slug: sitesplaced-com-tracking-api
- baseURL: https://sitesplaced.com/api/v1
  baseurl_source: declared
  description: Endpoints that receive order events.
  name: SitesPlaced Webhooks API
  slug: sitesplaced-com-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Sitesplaced Com Webhooks
  slug: sitesplaced-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sitesplaced-com/capabilities/sitesplaced-com-capability-edges.yml
  title: SitesPlaced Business Capability Map
  type: CapabilityMap
  url: capabilities/sitesplaced-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sitesplaced-com/agentic-access/sitesplaced-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sitesplaced-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sitesplaced-com/plans/sitesplaced-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sitesplaced-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sitesplaced-com/rules/sitesplaced-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sitesplaced-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sitesplaced-com/json-ld/sitesplaced-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sitesplaced-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sitesplaced-com/vocabulary/sitesplaced-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sitesplaced-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sitesplaced-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sitesplaced-com/asyncapi/sitesplaced-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sitesplaced-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sitesplaced-com/data-model/sitesplaced-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sitesplaced-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sitesplaced-com/security/sitesplaced-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sitesplaced-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sitesplaced-com/authentication/sitesplaced-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sitesplaced-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sitesplaced-com/errors/sitesplaced-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sitesplaced-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sitesplaced-com/conformance/sitesplaced-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sitesplaced-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sitesplaced-com/llms/sitesplaced-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sitesplaced-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/sitesplaced-com/well-known/sitesplaced-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sitesplaced-com-security.txt
- group: auth
  href: https://artifacts.apis.io/sitesplaced-com/well-known/sitesplaced-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sitesplaced-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/sitesplaced-com/well-known/sitesplaced-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sitesplaced-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sitesplaced-com/hosts/sitesplaced-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sitesplaced-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sitesplaced-com/vendors/sitesplaced-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sitesplaced-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sitesplaced.com/tos
- group: operate
  title: ''
  type: Support
  url: https://sitesplaced.com/help
- group: start
  title: ''
  type: SignUp
  url: https://sitesplaced.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sitesplaced.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sitesplaced.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://sitesplaced.com/press
- group: company
  title: ''
  type: Blog
  url: https://sitesplaced.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://sitesplaced.com/help/md/getting-started/what-is-sitesplaced
- group: docs
  title: ''
  type: APIReference
  url: https://sitesplaced.com/developers
- group: auth
  href: https://artifacts.apis.io/sitesplaced-com/security/sitesplaced-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sitesplaced-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sitesplaced-com/security/sitesplaced-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitesplaced-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sitesplaced.com/
created: '2026-11-25'
description: SitesPlaced provides a free online store platform for small businesses and sellers, enabling quick setup of ecommerce sites with built‑in checkout, payment integration, delivery options and WhatsApp ordering, all with 0% commission. The service supports iPhone and Android apps, offers customizable templates, and aims to empower entrepreneurs worldwide.
image: https://sitesplaced.com/og?title=Every%20small%20business%20deserves%20an%20online%20store&tag=SitesPlaced
json_schemas:
- name: CheckoutSessionRequest
  property_count: 2
  slug: sitesplaced-com-checkout-session-request
- name: ConnectExchangeResult
  property_count: 4
  slug: sitesplaced-com-connect-exchange-result
- name: ConnectionHeartbeat
  property_count: 6
  slug: sitesplaced-com-connection-heartbeat
- name: Me
  property_count: 4
  slug: sitesplaced-com-me
- name: OrderBatchResult
  property_count: 1
  slug: sitesplaced-com-order-batch-result
- name: OrderInput
  property_count: 17
  slug: sitesplaced-com-order-input
jsonld:
- class_count: 47
  name: Sitesplaced Com Context
  property_count: 107
  slug: sitesplaced-com-context
layout: provider
modified: '2026-11-25'
name: SitesPlaced
nav: Providers
network: true
overview: 'SitesPlaced publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Checkout API, Connection API, and 5 more. Tagged areas include E-Commerce, Website Builder, Free Platform, Small Business, and India.


  The SitesPlaced catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SitesPlaced''s developer surface includes authentication, support, signup flow, pricing, engineering blog, getting-started guide, API reference, and 24 more developer resources.'
plans:
- name: SitesPlaced Plans Pricing
  plan_count: 5
  slug: sitesplaced-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: SitesPlaced API Rules
  rule_count: 65
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 10
  slug: sitesplaced-com-rules
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 52.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.78
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.7
    developer_ergonomics: 39.0
    discoverability: 85.7
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: SitesPlaced Authentication
  slug: sitesplaced-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SitesPlaced Domain Security
  slug: sitesplaced-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SitesPlaced Vulnerability Disclosure
  slug: sitesplaced-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: sitesplaced-com-manage-connection
  slug: sitesplaced-com-manage-connection
  url: https://artifacts.apis.io/sitesplaced-com/skills/sitesplaced-com-manage-connection.md
- name: sitesplaced-com-manage-webhooks
  slug: sitesplaced-com-manage-webhooks
  url: https://artifacts.apis.io/sitesplaced-com/skills/sitesplaced-com-manage-webhooks.md
- name: sitesplaced-com-upsert-and-get-order
  slug: sitesplaced-com-upsert-and-get-order
  url: https://artifacts.apis.io/sitesplaced-com/skills/sitesplaced-com-upsert-and-get-order.md
slug: sitesplaced-com
tags:
- E-Commerce
- Website Builder
- Free Platform
- Small Business
- India
website: https://sitesplaced.com/
---
