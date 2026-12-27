---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 0
  name: Trackstar Agentic Access
  operation_count: 140
  slug: trackstar-agentic-access
  summary_line: 140 operations · 70 acting
api_count: 2
apis:
- baseURL: https://production.trackstarhq.com
  baseurl_source: declared
  description: The Auth API from Trackstar, for auth.
  name: Trackstar Auth API
  slug: trackstar-auth-api
- baseURL: https://production.trackstarhq.com
  baseurl_source: declared
  description: The carrier API from Trackstar, for carrier.
  name: Trackstar Carrier API
  slug: trackstar-carrier-api
- baseURL: https://production.trackstarhq.com
  baseurl_source: declared
  description: The cart API from Trackstar, for cart.
  name: Trackstar Cart API
  slug: trackstar-cart-api
- baseURL: https://production.trackstarhq.com
  baseurl_source: declared
  description: The erp API from Trackstar, for erp.
  name: Trackstar ERP API
  slug: trackstar-erp-api
- baseURL: https://production.trackstarhq.com
  baseurl_source: declared
  description: The Events API from Trackstar, for events.
  name: Trackstar Events API
  slug: trackstar-events-api
- baseURL: https://production.trackstarhq.com
  baseurl_source: declared
  description: The freight API from Trackstar, for freight.
  name: Trackstar Freight API
  slug: trackstar-freight-api
- baseURL: https://production.trackstarhq.com
  baseurl_source: declared
  description: The Integration Requests API from Trackstar, for integration requests.
  name: Trackstar Integration Requests API
  slug: trackstar-integration-requests-api
- baseURL: https://production.trackstarhq.com
  baseurl_source: declared
  description: The Integrations API from Trackstar, for integrations.
  name: Trackstar Integrations API
  slug: trackstar-integrations-api
- baseURL: https://production.trackstarhq.com
  baseurl_source: declared
  description: The Sandbox API from Trackstar, for sandbox.
  name: Trackstar Sandbox API
  slug: trackstar-sandbox-api
- baseURL: https://production.trackstarhq.com
  baseurl_source: declared
  description: The Schedules API from Trackstar, for schedules.
  name: Trackstar Schedules API
  slug: trackstar-schedules-api
- baseURL: https://production.trackstarhq.com
  baseurl_source: declared
  description: The Webhooks API from Trackstar, for webhooks.
  name: Trackstar Webhooks API
  slug: trackstar-webhooks-api
- baseURL: https://production.trackstarhq.com
  baseurl_source: declared
  description: The Wms API from Trackstar, for wms.
  name: Trackstar Wms API
  slug: trackstar-wms-api
artifact_total: 31
asyncapis:
- description: ''
  name: Trackstar Webhooks
  slug: trackstar-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/trackstar/agentic-access/trackstar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trackstar-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/trackstar/rate-limits/trackstar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trackstar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trackstar/plans/trackstar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trackstar-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trackstar/rules/trackstar-rules.yml
  title: ''
  type: Spectral
  url: rules/trackstar-rules.yml
- group: design
  href: https://artifacts.apis.io/trackstar/json-ld/trackstar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trackstar-context.jsonld
- group: design
  href: https://artifacts.apis.io/trackstar/vocabulary/trackstar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trackstar-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trackstar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trackstar/asyncapi/trackstar-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trackstar-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trackstar/data-model/trackstar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trackstar-data-model.yml
- group: design
  href: https://artifacts.apis.io/trackstar/components/trackstar-components.yml
  title: ''
  type: Components
  url: components/trackstar-components.yml
- group: design
  href: https://artifacts.apis.io/trackstar/conventions/trackstar-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trackstar-conventions.yml
- group: design
  href: https://artifacts.apis.io/trackstar/conventions/trackstar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trackstar-conventions.yml
- group: start
  href: https://artifacts.apis.io/trackstar/sandbox/trackstar-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trackstar-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/trackstar/authentication/trackstar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trackstar-authentication.yml
- group: design
  href: https://artifacts.apis.io/trackstar/lifecycle/trackstar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trackstar-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trackstar/errors/trackstar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trackstar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trackstar/conformance/trackstar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trackstar-conformance.yml
- group: other
  href: https://artifacts.apis.io/trackstar/overlays/trackstar-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trackstar-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/trackstar/llms/trackstar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trackstar-llms.txt
- group: other
  href: https://artifacts.apis.io/trackstar/a2a/trackstar-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trackstar-a2a.yml
- group: build
  href: https://artifacts.apis.io/trackstar/mcp/trackstar-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/trackstar-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trackstar/mcp/trackstar-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trackstar-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trackstar/well-known/trackstar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trackstar-well-known.yml
- group: other
  href: https://artifacts.apis.io/trackstar/hosts/trackstar-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trackstar-hosts.yml
- group: build
  href: https://artifacts.apis.io/trackstar/integrations/trackstar-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trackstar-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trackstar/vendors/trackstar-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trackstar-vendors.yml
- group: build
  href: https://artifacts.apis.io/trackstar/packages/trackstar-packages.yml
  title: ''
  type: SDKs
  url: packages/trackstar-packages.yml
- group: build
  href: https://artifacts.apis.io/trackstar/packages/trackstar-packages.yml
  title: ''
  type: Packages
  url: packages/trackstar-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.trackstarhq.com/
- group: auth
  href: https://artifacts.apis.io/trackstar/security/trackstar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trackstar-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trackstarhq.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trackstarhq.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://trackstarhq.com/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://trackstarhq.com/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.trackstarhq.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trackstarhq.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trackstarhq
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.trackstarhq.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trackstarhq.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trackstarhq.com/privacy-policy
- group: other
  title: ''
  type: CaseStudies
  url: https://trackstarhq.com/case-studies
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/trackstarhq
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/trackstarhq
created: '2026-12-24'
description: 'Trackstar (trackstarhq.com, Y Combinator-backed) provides a unified REST API for supply chain connectivity: one integration that connects software platforms to warehouse management systems (WMS), e-commerce carts and shipping carriers. Developers embed Trackstar Link to let their customers connect a system, then read synced inventory, orders, products, inbound shipments and other logistics data through a normalized model, with writes forwarded to the connected system. Requests authenticate with an x-trackstar-api-key header plus a per-connection access token against https://production.trackstarhq.com.'
image: https://trackstarhq.com/icon.png
json_schemas:
- name: CreatewmsInboundShipmentInputSchema
  property_count: 0
  slug: trackstar-createwms-inbound-shipment-input-schema
- name: CreatewmsOrderInputSchema
  property_count: 0
  slug: trackstar-createwms-order-input-schema
- name: CreatewmsProductInputSchema
  property_count: 0
  slug: trackstar-createwms-product-input-schema
- name: CreatewmsReturnInputSchema
  property_count: 0
  slug: trackstar-createwms-return-input-schema
- name: UpdatewmsInboundShipmentInputSchema
  property_count: 0
  slug: trackstar-updatewms-inbound-shipment-input-schema
- name: UpdatewmsOrderInputSchema
  property_count: 0
  slug: trackstar-updatewms-order-input-schema
jsonld:
- class_count: 120
  name: Trackstar Context
  property_count: 229
  slug: trackstar-context
layout: provider
mcp_servers:
- description: Trackstar's official hosted MCP server, documented on its "Build with AI Agents" page as the "Docs MCP server ... Live search over these docs from inside your agent". It is a DOCUMENTATION server (sea
  name: Trackstar Docs MCP Server
  slug: trackstar-docs-mcp-server
modified: '2026-12-24'
name: Trackstar
nav: Providers
network: true
overview: 'Trackstar publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Auth API, Carrier API, Cart API, and 9 more. Tagged areas include Company, Supply Chain, Logistics, Warehouse Management, and E-Commerce.


  The Trackstar catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Trackstar''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 37 more developer resources.'
plans:
- name: Trackstar Plans Pricing
  plan_count: 1
  slug: trackstar-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Trackstar Rate Limits
  slug: trackstar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Trackstar API Rules
  rule_count: 51
  severity_counts:
    error: 33
    hint: 0
    info: 5
    warn: 13
  slug: trackstar-rules
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.43
  coverage:
    artifact_dirs: 31
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 74.3
    developer_ergonomics: 60.5
    discoverability: 85.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Trackstar Authentication
  slug: trackstar-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Trackstar Domain Security
  slug: trackstar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: trackstar-basics
  slug: trackstar-basics
  url: https://artifacts.apis.io/trackstar/skills/trackstar-basics.md
- name: trackstar-connect
  slug: trackstar-connect
  url: https://artifacts.apis.io/trackstar/skills/trackstar-connect.md
- name: trackstar-sync
  slug: trackstar-sync
  url: https://artifacts.apis.io/trackstar/skills/trackstar-sync.md
- name: trackstar-write
  slug: trackstar-write
  url: https://artifacts.apis.io/trackstar/skills/trackstar-write.md
slug: trackstar
tags:
- Company
- Supply Chain
- Logistics
- Warehouse Management
- E-Commerce
- Shipping
- Unified API
- Integration
website: https://www.trackstarhq.com/
---
