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
  - authentication
  - scopes
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 1
  name: Sirdab Agentic Access
  operation_count: 119
  slug: sirdab-agentic-access
  summary_line: 119 operations · 59 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that lets an AI assistant read and manage a Sirdab merchant account - orders, outbounds, SKUs, inventory, inbounds, warehouses, customers, suppli
  name: Sirdab MCP Server
  slug: sirdab-mcp
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Activities
  name: Sirdab Activities API
  slug: sirdab-activities-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Auto-assignment rules engine (admin)
  name: Sirdab Assignment Rules API
  slug: sirdab-assignment-rules-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Authentication and sign-up
  name: Sirdab Auth API
  slug: sirdab-auth-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: OAuth 2.0 authentication endpoints
  name: Sirdab Authentication API
  slug: sirdab-authentication-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: The automations API from Sirdab, for automations.
  name: Sirdab Automations API
  slug: sirdab-automations-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: The changes API from Sirdab, for changes.
  name: Sirdab Changes API
  slug: sirdab-changes-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: List cities and quote cities
  name: Sirdab Cities API
  slug: sirdab-cities-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: List countries
  name: Sirdab Countries API
  slug: sirdab-countries-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Deals
  name: Sirdab Deals API
  slug: sirdab-deals-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Create and manage customer addresses
  name: Sirdab Fulfillment - Customer Addresses API
  slug: sirdab-fulfillment-customer-addresses-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Create and manage customers
  name: Sirdab Fulfillment - Customers API
  slug: sirdab-fulfillment-customers-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Create and manage fulfillment order SKUs
  name: Sirdab Fulfillment - Order SKUs API
  slug: sirdab-fulfillment-order-skus-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Create and manage fulfillment orders
  name: Sirdab Fulfillment - Orders API
  slug: sirdab-fulfillment-orders-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Create and manage returns
  name: Sirdab Fulfillment - Returns API
  slug: sirdab-fulfillment-returns-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Health operations
  name: Sirdab Health API
  slug: sirdab-health-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: The import API from Sirdab, for import.
  name: Sirdab Import API
  slug: sirdab-import-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Manage SKUs within an inbound order
  name: Sirdab Inbound SKUs API
  slug: sirdab-inbound-skus-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Create and manage inbound orders (manifests)
  name: Sirdab Inbounds API
  slug: sirdab-inbounds-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Self-serve analytics dashboards and widget queries
  name: Sirdab Insights API
  slug: sirdab-insights-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Custom inventory attributes (up to three per organization) that classify stock, such as project or salesperson
  name: Sirdab Inventory Attributes API
  slug: sirdab-inventory-attributes-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Label registry and managed lost reasons
  name: Sirdab Labels API
  slug: sirdab-labels-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: List licence types used to filter warehouses
  name: Sirdab Licenses API
  slug: sirdab-licenses-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: The National Address API from Sirdab, for national address.
  name: Sirdab National Address API
  slug: sirdab-national-address-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Notes
  name: Sirdab Notes API
  slug: sirdab-notes-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: The notifications API from Sirdab, for notifications.
  name: Sirdab Notifications API
  slug: sirdab-notifications-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: The onboarding API from Sirdab, for onboarding.
  name: Sirdab Onboarding API
  slug: sirdab-onboarding-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Organizations
  name: Sirdab Organizations API
  slug: sirdab-organizations-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Create and manage outbound orders
  name: Sirdab Outbounds API
  slug: sirdab-outbounds-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: People (contacts)
  name: Sirdab Persons API
  slug: sirdab-persons-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Pipelines and board
  name: Sirdab Pipelines API
  slug: sirdab-pipelines-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Warehousing pricing and quote lifecycle
  name: Sirdab Quotes API
  slug: sirdab-quotes-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Global search
  name: Sirdab Search API
  slug: sirdab-search-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Create and manage SKU groups for permission management
  name: Sirdab SKU Groups API
  slug: sirdab-sku-groups-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Create and manage SKUs (Stock Keeping Units)
  name: Sirdab SKUs API
  slug: sirdab-skus-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Pipeline stages
  name: Sirdab Stages API
  slug: sirdab-stages-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: The teams API from Sirdab, for teams.
  name: Sirdab Teams API
  slug: sirdab-teams-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Your rate card price for each truck on a route, and the carriers you can pick where your card does not cover it
  name: Sirdab Transportation Prices API
  slug: sirdab-transportation-prices-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Your transport rate card, a draft awaiting your approval, what changed, and asking Sirdab for a card
  name: Sirdab Transportation Rate Cards API
  slug: sirdab-transportation-rate-cards-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Choose a truck, and a carrier where your rate card does not cover it, when you place the transport of an order
  name: Sirdab Transportation Requests API
  slug: sirdab-transportation-requests-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Per-user default/working-state preferences
  name: Sirdab User Preferences API
  slug: sirdab-user-preferences-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Users (admin)
  name: Sirdab Users API
  slug: sirdab-users-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Saved deal views
  name: Sirdab Views API
  slug: sirdab-views-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Warehouse-scoped lookups (e.g. pickup time slots)
  name: Sirdab Warehouses API
  slug: sirdab-warehouses-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: Register your own addresses, choose the order status updates to receive, and follow each delivery
  name: Sirdab Webhooks API
  slug: sirdab-webhooks-api
- baseURL: https://api.sirdab.app
  baseurl_source: declared
  description: The current tenant workspace
  name: Sirdab Workspace API
  slug: sirdab-workspace-api
artifact_total: 71
asyncapis:
- description: ''
  name: Sirdab Webhooks
  slug: sirdab-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/sirdab/well-known/sirdab-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sirdab-help-security.txt
- group: agent
  href: https://artifacts.apis.io/sirdab/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sirdab/asyncapi/sirdab-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sirdab-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sirdab/agentic-access/sirdab-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sirdab-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sirdab/rules/sirdab-rules.yml
  title: ''
  type: Spectral
  url: rules/sirdab-rules.yml
- group: design
  href: https://artifacts.apis.io/sirdab/json-ld/sirdab-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sirdab-context.jsonld
- group: design
  href: https://artifacts.apis.io/sirdab/vocabulary/sirdab-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sirdab-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sirdab/data-model/sirdab-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sirdab-data-model.yml
- group: design
  href: https://artifacts.apis.io/sirdab/conventions/sirdab-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sirdab-conventions.yml
- group: start
  href: https://artifacts.apis.io/sirdab/sandbox/sirdab-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sirdab-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sirdab/lifecycle/sirdab-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sirdab-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sirdab/errors/sirdab-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sirdab-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sirdab/conformance/sirdab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sirdab-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sirdab/llms/sirdab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sirdab-llms.txt
- group: build
  href: https://artifacts.apis.io/sirdab/mcp/sirdab-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sirdab-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sirdab/mcp/sirdab-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sirdab-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sirdab/well-known/sirdab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sirdab-well-known.yml
- group: other
  href: https://artifacts.apis.io/sirdab/hosts/sirdab-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sirdab-hosts.yml
- group: build
  href: https://artifacts.apis.io/sirdab/integrations/sirdab-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sirdab-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sirdab/vendors/sirdab-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sirdab-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sirdab.co/en/articles/17706710-how-to-finish-the-onboarding-wizard
- group: auth
  href: https://artifacts.apis.io/sirdab/scopes/sirdab-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sirdab-scopes.yml
- group: auth
  href: https://artifacts.apis.io/sirdab/authentication/sirdab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sirdab-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sirdab/security/sirdab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sirdab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sirdab.co/en
- group: docs
  title: ''
  type: Documentation
  url: https://bump.sh/sirdab/doc/sirdab-api/
- group: docs
  title: ''
  type: APIReference
  url: https://bump.sh/sirdab/doc/sirdab-api/
- group: operate
  title: ''
  type: Support
  url: https://help.sirdab.co/en/
- group: company
  title: ''
  type: Blog
  url: https://sirdab.co/blog/en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sirdab.co/en/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sirdab.co/en/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://sirdab.app/sign-up
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sirdab
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sirdab.co/en/privacy-policy
created: '2026-12-23'
description: Sirdab is a Saudi Arabian logistics platform (Y Combinator-backed) offering warehousing, trucking and e-commerce fulfillment on one platform, with a merchant portal, WMS and OMS software. Its public REST API (OAuth 2.0) lets a merchant's own ERP or store create fulfillment orders, manage SKUs, inbounds and outbounds, read stock, request transportation and warehousing quotes, and subscribe to signed webhooks; a remote MCP server exposes the same account to AI assistants.
image: https://sirdab.co/og.png
json_schemas:
- name: Activity
  property_count: 24
  slug: sirdab-activity
- name: Deal
  property_count: 43
  slug: sirdab-deal
- name: FulfillmentOrderCreateRequest
  property_count: 1
  slug: sirdab-fulfillment-order-create-request
- name: FulfillmentOrderSuccessResponse
  property_count: 1
  slug: sirdab-fulfillment-order-success-response
- name: InboundCreateRequest
  property_count: 1
  slug: sirdab-inbound-create-request
- name: InsightsQueryResult
  property_count: 5
  slug: sirdab-insights-query-result
- name: Note
  property_count: 16
  slug: sirdab-note
- name: OutboundCreateRequest
  property_count: 1
  slug: sirdab-outbound-create-request
- name: OutboundUpdateRequest
  property_count: 1
  slug: sirdab-outbound-update-request
- name: QuotePricingRequest
  property_count: 1
  slug: sirdab-quote-pricing-request
- name: UserPreferencesPatch
  property_count: 10
  slug: sirdab-user-preferences-patch
- name: UserPreferences
  property_count: 11
  slug: sirdab-user-preferences
jsonld:
- class_count: 120
  name: Sirdab Context
  property_count: 293
  slug: sirdab-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sirdab.app requiring OAuth; 69 tools listed.
  name: Sirdab MCP Server
  slug: sirdab-mcp-server
modified: '2026-12-23'
name: Sirdab
nav: Providers
network: true
overview: 'Sirdab publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 46 APIs, including Activities API, Assignment Rules API, Auth API, and 43 more. Tagged areas include Company, Logistics, Warehousing, Fulfillment, and E-Commerce.


  The Sirdab catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sirdab''s developer surface includes sandbox, getting-started guide, authentication, documentation, API reference, support, engineering blog, and 27 more developer resources.'
plans:
- name: Sirdab Plans Pricing
  plan_count: 0
  slug: sirdab-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Sirdab Rate Limits
  slug: sirdab-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Sirdab API Rules
  rule_count: 62
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 10
  slug: sirdab-rules
scopes:
- name: Sirdab Scopes
  scope_count: 2
  slug: sirdab-scopes
  summary_line: 2 scopes · password
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.83
      facet: regulatory
      mean: 15.1
      score: 40.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.16
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 21.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 48.9
      derived: 0
      marker_coverage: 0.0
      total: 45
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Sirdab Authentication
  slug: sirdab-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sirdab Domain Security
  slug: sirdab-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: sirdab-create-fulfillment-order
  slug: sirdab-create-fulfillment-order
  url: https://artifacts.apis.io/sirdab/skills/sirdab-create-fulfillment-order.md
- name: sirdab-receive-webhooks
  slug: sirdab-receive-webhooks
  url: https://artifacts.apis.io/sirdab/skills/sirdab-receive-webhooks.md
- name: sirdab-send-stock-to-warehouse
  slug: sirdab-send-stock-to-warehouse
  url: https://artifacts.apis.io/sirdab/skills/sirdab-send-stock-to-warehouse.md
slug: sirdab
tags:
- Company
- Logistics
- Warehousing
- Fulfillment
- E-Commerce
- Transportation
- Inventory
- Saudi Arabia
- MCP
- Webhook
website: https://sirdab.co/en
---
