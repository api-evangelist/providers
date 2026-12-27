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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://ondemand-api-glovoapp.deliveryhero.io/
  baseurl_source: declared
  description: Once you followed above steps from [Getting started](#section/Getting-Started) and that you have your signed JWT token, you can request the access token.
  name: Delivery Hero Authentication API
  slug: delivery-hero-authentication-api
- baseURL: https://ondemand-api-glovoapp.deliveryhero.io/
  baseurl_source: declared
  description: '**▶️ READ THIS FIRST ◀️** * Those are NOT actual endpoints. They are callback from ODR to your endpoint * This is used to represent the payload ODR will sent * This is an optional feature and it requi'
  name: Delivery Hero Callback API
  slug: delivery-hero-callback-api
- baseURL: https://ondemand-api-glovoapp.deliveryhero.io/
  baseurl_source: declared
  description: The OrdersEstimation API from Delivery Hero — 2 operation(s) for ordersestimation.
  name: Delivery Hero OrdersEstimation API
  slug: delivery-hero-ordersestimation-api
- baseURL: https://ondemand-api-glovoapp.deliveryhero.io/
  baseurl_source: declared
  description: The following sections provide a complete summary of all available endpoints and features connected with the Orders API. Please review the documentation carefully. When selecting an endpoint, note the
  name: Delivery Hero OrdersManagement API
  slug: delivery-hero-ordersmanagement-api
- baseURL: https://ondemand-api-glovoapp.deliveryhero.io/
  baseurl_source: declared
  description: The Outlets API from Delivery Hero — 2 operation(s) for outlets.
  name: Delivery Hero Outlets API
  slug: delivery-hero-outlets-api
- baseURL: https://ondemand-api-glovoapp.deliveryhero.io/
  baseurl_source: declared
  description: The Proofs API from Delivery Hero — 3 operation(s) for proofs.
  name: Delivery Hero Proofs API
  slug: delivery-hero-proofs-api
- baseURL: https://ondemand-api-glovoapp.deliveryhero.io/
  baseurl_source: declared
  description: The RiderPosition API from Delivery Hero — 1 operation(s) for riderposition.
  name: Delivery Hero RiderPosition API
  slug: delivery-hero-riderposition-api
artifact_total: 21
asyncapis:
- description: ''
  name: Delivery Hero On Demand Rider Webhooks
  slug: delivery-hero-on-demand-rider-webhooks
collections:
- collection_type: open
  name: On Demand Rider Authentication API
  slug: open-delivery-hero-authentication-api
- collection_type: open
  name: On Demand Rider Authentication Callback API
  slug: open-delivery-hero-callback-api
- collection_type: open
  name: On Demand Rider Authentication OrdersEstimation API
  slug: open-delivery-hero-ordersestimation-api
- collection_type: open
  name: On Demand Rider Authentication OrdersManagement API
  slug: open-delivery-hero-ordersmanagement-api
- collection_type: open
  name: On Demand Rider Authentication Outlets API
  slug: open-delivery-hero-outlets-api
- collection_type: open
  name: On Demand Rider Authentication Proofs API
  slug: open-delivery-hero-proofs-api
- collection_type: open
  name: On Demand Rider Authentication RiderPosition API
  slug: open-delivery-hero-riderposition-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.deliveryhero.com/newsroom/feed/
- group: other
  href: https://artifacts.apis.io/delivery-hero/capabilities/delivery-hero-capability-edges.yml
  title: Delivery Hero Business Capability Map
  type: CapabilityMap
  url: capabilities/delivery-hero-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/delivery-hero/overlays/delivery-hero-on-demand-rider-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/delivery-hero-on-demand-rider-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://deliveryhero.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.deliveryhero.com/
- group: docs
  title: ''
  type: Documentation
  url: https://on-demand-rider-docs.deliveryhero.io/
- group: docs
  title: ''
  type: APIReference
  url: https://on-demand-rider-docs.deliveryhero.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://on-demand-rider-docs.deliveryhero.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deliveryhero
- group: company
  title: ''
  type: Blog
  url: https://www.deliveryhero.com/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://developers.deliveryhero.com/
- group: auth
  href: https://artifacts.apis.io/delivery-hero/authentication/delivery-hero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/delivery-hero-authentication.yml
- group: auth
  href: https://artifacts.apis.io/delivery-hero/scopes/delivery-hero-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/delivery-hero-scopes.yml
- group: design
  href: https://artifacts.apis.io/delivery-hero/conventions/delivery-hero-conventions.yml
  title: ''
  type: Conventions
  url: conventions/delivery-hero-conventions.yml
- group: design
  href: https://artifacts.apis.io/delivery-hero/errors/delivery-hero-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/delivery-hero-problem-types.yml
- group: design
  href: https://artifacts.apis.io/delivery-hero/lifecycle/delivery-hero-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/delivery-hero-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/delivery-hero/conformance/delivery-hero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/delivery-hero-conformance.yml
- group: design
  href: https://artifacts.apis.io/delivery-hero/data-model/delivery-hero-data-model.yml
  title: ''
  type: DataModel
  url: data-model/delivery-hero-data-model.yml
- group: start
  href: https://artifacts.apis.io/delivery-hero/sandbox/delivery-hero-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/delivery-hero-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/delivery-hero/mcp/delivery-hero-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/delivery-hero-mcp.yml
- group: design
  href: https://artifacts.apis.io/delivery-hero/asyncapi/delivery-hero-on-demand-rider-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/delivery-hero-on-demand-rider-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/delivery-hero/security/delivery-hero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delivery-hero-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/delivery-hero/llms/delivery-hero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/delivery-hero-llms.txt
- group: agent
  href: https://artifacts.apis.io/delivery-hero/skills/delivery-hero-create-and-track-order.md
  title: ''
  type: AgentSkill
  url: skills/delivery-hero-create-and-track-order.md
- group: agent
  href: https://artifacts.apis.io/delivery-hero/skills/delivery-hero-cancel-and-proof.md
  title: ''
  type: AgentSkill
  url: skills/delivery-hero-cancel-and-proof.md
created: '2026-07-17'
description: Delivery Hero SE is a Berlin-based multinational online food-delivery and quick-commerce company operating in 70+ markets through local brands including foodpanda, Talabat, Glovo, PedidosYa, Yemeksepeti, Hungerstation and Pandamart. Its public developer surface exposes logistics and partner-integration APIs. The flagship On Demand Rider (ODR) API lets merchants request on-demand courier delivery across brands such as Glovo and pandago — registering outlets, estimating delivery fees and times, creating and tracking orders, retrieving proof of pickup/delivery/return, and receiving order-status, courier-location and refund webhooks. Additional Q-Commerce and Restaurant (POS) integration APIs handle order transmission and grocery assortment/promotion sync for restaurant and quick-commerce partners.
image: images/delivery-hero-on-demand-rider-logo.svg
layout: provider
modified: '2026-10-06'
name: Delivery Hero
nav: Providers
network: true
overview: 'Delivery Hero publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authentication API, Callback API, OrdersEstimation API, and 4 more. Tagged areas include Company, Technology, Food Delivery, Logistics, and Quick Commerce.


  The Delivery Hero catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Delivery Hero''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 18 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Delivery Hero API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 6
  slug: delivery-hero-rules
scopes:
- name: Delivery Hero Scopes
  scope_count: 1
  slug: delivery-hero-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 33.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.58
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 59.7
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 38.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/delivery-hero/delivery-hero-2026-07-25T211652.png
security:
- kind: authentication
  name: Delivery Hero Authentication
  slug: delivery-hero-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Delivery Hero Domain Security
  slug: delivery-hero-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 2
skills:
- name: Cancel an order and retrieve delivery proofs
  slug: delivery-hero-cancel-and-proof
  url: https://artifacts.apis.io/delivery-hero/skills/delivery-hero-cancel-and-proof.md
- name: Create and track an On Demand Rider delivery
  slug: delivery-hero-create-and-track-order
  url: https://artifacts.apis.io/delivery-hero/skills/delivery-hero-create-and-track-order.md
slug: delivery-hero
tags:
- Company
- Technology
- Food Delivery
- Logistics
- Quick Commerce
- Last Mile Delivery
- On-Demand
- Order
- Restaurant
- Delivery
website: https://deliveryhero.com
---
