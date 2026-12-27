---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: PedidosYa Agentic Access
  operation_count: 14
  slug: pedidos-ya-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- baseURL: https://pedidosya.partner.deliveryhero.io
  baseurl_source: declared
  description: Our platform uses OAuth 2.0 Client Credentials Flow for authentication. You can generate `access_token` by calling [Generate Access Token](#tag/Authentication/operation/generateAccessToken) endpoint u
  name: PedidosYa Authentication API
  slug: pedidos-ya-authentication-api
- baseURL: https://pedidosya.partner.deliveryhero.io
  baseurl_source: declared
  description: Manage and optimize your product catalog with precision and efficiency. This section provides a comprehensive set of endpoints to streamline your product management workflows. **Key Features:** * **Ef
  name: PedidosYa Catalog API
  slug: pedidos-ya-catalog-api
- baseURL: https://pedidosya.partner.deliveryhero.io
  baseurl_source: declared
  description: Organize your products effectively with a robust category structure. This section offers endpoint to retrieve the hierarchical relationships between your product categories, enabling efficient navigat
  name: PedidosYa Category API
  slug: pedidos-ya-category-api
- baseURL: https://pedidosya.partner.deliveryhero.io
  baseurl_source: declared
  description: Streamline your order processing and fulfillment workflows for a seamless customer experience. This section provides endpoints to access, manage, and update order information in real-time, ensuring ef
  name: PedidosYa Order API
  slug: pedidos-ya-order-api
- baseURL: https://pedidosya.partner.deliveryhero.io
  baseurl_source: declared
  description: '**Control your outlet''s operational status and schedule with ease, ensuring accurate availability information for customers.** This section offers endpoints to manage opening hours, closures, and chec'
  name: PedidosYa Outlet Management API
  slug: pedidos-ya-outlet-management-api
- baseURL: https://pedidosya.partner.deliveryhero.io
  baseurl_source: declared
  description: '**Drive sales and boost customer engagement with targeted promotions.** This section provides endpoints for creating and managing a variety of promotional campaigns to incentivize purchases and enhanc'
  name: PedidosYa Promotion API
  slug: pedidos-ya-promotion-api
artifact_total: 25
asyncapis:
- description: ''
  name: Pedidos Ya Webhooks
  slug: pedidos-ya-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/pedidos-ya/agentic-access/pedidos-ya-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pedidos-ya-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pedidos-ya/rate-limits/pedidos-ya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pedidos-ya-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pedidos-ya/rules/pedidos-ya-rules.yml
  title: ''
  type: Spectral
  url: rules/pedidos-ya-rules.yml
- group: design
  href: https://artifacts.apis.io/pedidos-ya/json-ld/pedidos-ya-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pedidos-ya-context.jsonld
- group: design
  href: https://artifacts.apis.io/pedidos-ya/vocabulary/pedidos-ya-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pedidos-ya-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pedidos-ya/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pedidos-ya/asyncapi/pedidos-ya-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pedidos-ya-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pedidos-ya/data-model/pedidos-ya-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pedidos-ya-data-model.yml
- group: design
  href: https://artifacts.apis.io/pedidos-ya/conventions/pedidos-ya-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pedidos-ya-conventions.yml
- group: start
  href: https://artifacts.apis.io/pedidos-ya/sandbox/pedidos-ya-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pedidos-ya-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/pedidos-ya/lifecycle/pedidos-ya-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pedidos-ya-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pedidos-ya/lifecycle/pedidos-ya-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pedidos-ya-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pedidos-ya/errors/pedidos-ya-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pedidos-ya-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pedidos-ya/conformance/pedidos-ya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pedidos-ya-conformance.yml
- group: other
  href: https://artifacts.apis.io/pedidos-ya/overlays/pedidos-ya-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pedidos-ya-partner-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pedidos-ya/hosts/pedidos-ya-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pedidos-ya-hosts.yml
- group: other
  href: https://artifacts.apis.io/pedidos-ya/vendors/pedidos-ya-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pedidos-ya-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pedidos-ya/authentication/pedidos-ya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pedidos-ya-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pedidos-ya/security/pedidos-ya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pedidos-ya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pedidosya.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.pedidosya.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.pedidosya.com/en/documentation/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.pedidosya.com/api-specifications
created: '2026-12-09'
description: PedidosYa is a Latin American online food and quick-commerce delivery platform, part of Delivery Hero, operating country sites across Argentina, Uruguay, Chile, Peru, Bolivia, Paraguay, Ecuador, Venezuela and Central America and the Caribbean. Its developer portal documents a Partner API and SFTP integrations for Local Shops (Delivery Hero's Quick Commerce business) to manage incoming orders and picking, product catalogs, promotions and outlets, with a sandbox for testing integrations. Backed by Atomico (harvest source vc-portfolio).
image: https://live.pystatic.com/webassets/pwa/icons/icon-384x384.png
json_schemas:
- name: authentication.OAuthTokenSuccessResponse
  property_count: 3
  slug: pedidos-ya-authentication-oauth-token-success-response
- name: order.Order
  property_count: 17
  slug: pedidos-ya-order-order
- name: order.OrderToUpdate
  property_count: 5
  slug: pedidos-ya-order-order-to-update
- name: promotion.UpdateRequest
  property_count: 8
  slug: pedidos-ya-promotion-update-request
- name: storeManagement.GetStatusResponse
  property_count: 5
  slug: pedidos-ya-store-management-get-status-response
- name: storeManagement.updateVendorStatusRequest
  property_count: 3
  slug: pedidos-ya-store-management-update-vendor-status-request
jsonld:
- class_count: 72
  name: Pedidos Ya Context
  property_count: 164
  slug: pedidos-ya-context
layout: provider
modified: '2026-12-09'
name: PedidosYa
nav: Providers
network: true
overview: 'PedidosYa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Catalog API, Category API, and 3 more. Tagged areas include Company, Food Delivery, Quick Commerce, Marketplace, and Order.


  The PedidosYa catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PedidosYa''s developer surface includes sandbox, authentication, documentation, API reference, and 19 more developer resources.'
plans:
- name: PedidosYa Plans Pricing
  plan_count: 0
  slug: pedidos-ya-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: PedidosYa Rate Limits
  slug: pedidos-ya-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: PedidosYa API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 8
  slug: pedidos-ya-rules
scopes:
- name: PedidosYa Scopes
  scope_count: 0
  slug: pedidos-ya-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 40.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.06
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: PedidosYa Authentication
  slug: pedidos-ya-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: PedidosYa Domain Security
  slug: pedidos-ya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: pedidos-ya-catalog-sync
  slug: pedidos-ya-catalog-sync
  url: https://artifacts.apis.io/pedidos-ya/skills/pedidos-ya-catalog-sync.md
- name: pedidos-ya-order-fulfillment
  slug: pedidos-ya-order-fulfillment
  url: https://artifacts.apis.io/pedidos-ya/skills/pedidos-ya-order-fulfillment.md
- name: pedidos-ya-outlet-status
  slug: pedidos-ya-outlet-status
  url: https://artifacts.apis.io/pedidos-ya/skills/pedidos-ya-outlet-status.md
- name: pedidos-ya-promotions
  slug: pedidos-ya-promotions
  url: https://artifacts.apis.io/pedidos-ya/skills/pedidos-ya-promotions.md
slug: pedidos-ya
tags:
- Company
- Food Delivery
- Quick Commerce
- Marketplace
- Order
- Catalog
- Promotions
- Latin America
website: https://www.pedidosya.com/
---
