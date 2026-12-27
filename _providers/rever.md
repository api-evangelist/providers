---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: REVER Agentic Access
  operation_count: 41
  slug: rever-agentic-access
  summary_line: 41 operations · 16 acting
api_count: 4
apis:
- description: Remote Model Context Protocol server (beta, Streamable HTTP, OAuth 2.0 with REVER login) that lets AI assistants query REVER analytics, find and review returns, read settings and prepare changes for c
  name: REVER Clever MCP
  slug: rever-clever-mcp
- baseURL: https://api.byrever.com
  baseurl_source: declared
  description: Periodic catalog ingestion (products, menu).
  name: REVER Catalog API
  slug: rever-catalog-api
- baseURL: https://api.byrever.com
  baseurl_source: declared
  description: Optional. Endpoint for REVER to create an exchange order on the ecommerce platform. Implement only if the ecommerce wants to support exchanges through the REVER portal.
  name: REVER Exchanges API
  slug: rever-exchanges-api
- baseURL: https://api.byrever.com
  baseurl_source: declared
  description: Collection of methods that provide logistics services including CRUD operations for logistics orders, pickups, etc. Also handles logistics-related files like shipping labels.
  name: REVER Logistics API
  slug: rever-logistics-api
- baseURL: https://api.byrever.com
  baseurl_source: declared
  description: Read orders and their transactions.
  name: REVER Orders API
  slug: rever-orders-api
- baseURL: https://api.byrever.com
  baseurl_source: declared
  description: Collection of methods for managing return processes. It includes CRUD operations and status updates.
  name: REVER Processes API
  slug: rever-processes-api
- baseURL: https://api.byrever.com
  baseurl_source: declared
  description: Return reasons are the reasons why the user wants to return an item available for the ecommerce.
  name: REVER Return Reasons API
  slug: rever-return-reasons-api
- baseURL: https://api.byrever.com
  baseurl_source: declared
  description: Collection of methods for managing e-commerce configurations. It includes GET operations for e-commerce stores, warehouses, and other settings.
  name: REVER Settings API
  slug: rever-settings-api
- baseURL: https://analytics-mcp.itsrever.com/mcp
  baseurl_source: declared
  description: Stored-value payment instruments (CRUD).
  name: REVER Gift Cards API
  slug: rever-gift-cards-api
- baseURL: https://analytics-mcp.itsrever.com/mcp
  baseurl_source: declared
  description: Single-use discount codes (CRUD).
  name: REVER Promo Codes API
  slug: rever-promo-codes-api
artifact_total: 34
asyncapis:
- description: ''
  name: Rever Webhooks
  slug: rever-webhooks
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.itsrever.com/en/blog/pricing-trategies-ecommerce
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.byrever.com
- group: agent
  href: https://artifacts.apis.io/rever/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rever/asyncapi/rever-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rever-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/rever/mcp/rever-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rever-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rever/agentic-access/rever-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rever-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rever/rate-limits/rever-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rever-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rever/rules/rever-rules.yml
  title: ''
  type: Spectral
  url: rules/rever-rules.yml
- group: design
  href: https://artifacts.apis.io/rever/json-ld/rever-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rever-context.jsonld
- group: design
  href: https://artifacts.apis.io/rever/vocabulary/rever-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rever-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rever/data-model/rever-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rever-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rever/changelog/rever-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rever-changelog.yml
- group: design
  href: https://artifacts.apis.io/rever/conventions/rever-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rever-conventions.yml
- group: design
  href: https://artifacts.apis.io/rever/conventions/rever-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rever-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rever/scopes/rever-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rever-scopes.yml
- group: design
  href: https://artifacts.apis.io/rever/lifecycle/rever-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rever-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rever/errors/rever-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rever-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rever/conformance/rever-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rever-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rever/llms/rever-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rever-llms.txt
- group: agent
  href: https://artifacts.apis.io/rever/well-known/rever-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rever-well-known.yml
- group: other
  href: https://artifacts.apis.io/rever/hosts/rever-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rever-hosts.yml
- group: build
  href: https://artifacts.apis.io/rever/integrations/rever-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rever-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rever/vendors/rever-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rever-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rever/authentication/rever-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rever-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rever/security/rever-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rever-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://itsrever.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.itsrever.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.itsrever.com/apis/admin
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.itsrever.com/guides
- group: operate
  title: ''
  type: Support
  url: https://www.itsrever.com/en/support
- group: company
  title: ''
  type: Blog
  url: https://www.itsrever.com/en/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.itsrever.com/en/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/itsrever
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.itsrever.com/en/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.itsrever.com/en/privacy-policy
created: '2026-12-23'
description: REVER is a Y Combinator-backed returns and exchanges platform for e-commerce, used mainly by fashion brands, that turns returns into exchanges and store credit and automates return labels, tracking, warehouse inspection and refunds. Developers integrate through the REVER Admin API for managing return processes, logistics and settings, the Storefront API for building custom return portals, signed webhooks for return lifecycle events, a custom-platform integration contract that merchants implement, and the Clever MCP remote server for AI assistants.
image: https://cdn.prod.website-files.com/65f815c0d8922a9e40d7a3dc/6aedc262dee98018257117da_rever-try-now-og-en.jpg
json_schemas:
- name: CreateExchangeOrderRequest
  property_count: 5
  slug: rever-create-exchange-order-request
- name: CreateExchangeOrderResponse
  property_count: 5
  slug: rever-create-exchange-order-response
- name: CreateGiftCardRequest
  property_count: 6
  slug: rever-create-gift-card-request
- name: CreatePromocodeRequest
  property_count: 5
  slug: rever-create-promocode-request
- name: logistics.CreateLogisticOrderRequest
  property_count: 24
  slug: rever-logistics-create-logistic-order-request
- name: logistics.CreatePickupRequest
  property_count: 12
  slug: rever-logistics-create-pickup-request
- name: opspb.ReviewItemsGenericRequest
  property_count: 5
  slug: rever-opspb-review-items-generic-request
- name: Order
  property_count: 14
  slug: rever-order
- name: pb.Branding
  property_count: 24
  slug: rever-pb-branding
- name: pb.Ecommerce
  property_count: 18
  slug: rever-pb-ecommerce
- name: pb.ReturnProcessConditions
  property_count: 19
  slug: rever-pb-return-process-conditions
- name: Product
  property_count: 16
  slug: rever-product
jsonld:
- class_count: 120
  name: Rever Context
  property_count: 320
  slug: rever-context
layout: provider
mcp_servers:
- description: Remote MCP server at analytics-mcp.itsrever.com over streamable HTTP requiring OAuth.
  name: REVER Clever MCP
  slug: clever-mcp
modified: '2026-12-23'
name: REVER
nav: Providers
network: true
overview: 'REVER publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Catalog API, Exchanges API, Logistics API, and 7 more. Tagged areas include Company, Returns, Exchange, E-Commerce, and Reverse Logistics.


  The REVER catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  REVER''s developer surface includes pricing, changelog, authentication, documentation, API reference, getting-started guide, support, and 28 more developer resources.'
plans:
- name: REVER Plans Pricing
  plan_count: 0
  slug: rever-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: REVER Rate Limits
  slug: rever-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: REVER API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 6
  slug: rever-rules
scopes:
- name: REVER Scopes
  scope_count: 23
  slug: rever-scopes
  summary_line: 23 scopes
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 20.6
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.23
  coverage:
    artifact_dirs: 27
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 75.2
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: REVER Authentication
  slug: rever-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: REVER Domain Security
  slug: rever-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: rever-authorize-return
  slug: rever-authorize-return
  url: https://artifacts.apis.io/rever/skills/rever-authorize-return.md
- name: rever-warehouse-return-review
  slug: rever-warehouse-return-review
  url: https://artifacts.apis.io/rever/skills/rever-warehouse-return-review.md
slug: rever
tags:
- Company
- Returns
- Exchange
- E-Commerce
- Reverse Logistics
- Refunds
- Webhook
- MCP
website: https://itsrever.com/
---
