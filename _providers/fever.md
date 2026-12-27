---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Fever Agentic Access
  operation_count: 13
  slug: fever-agentic-access
  summary_line: 13 operations · 2 acting
api_count: 2
apis:
- baseURL: https://data-reporting-api.prod.feverup.com/v1
  baseurl_source: declared
  description: This endpoint is used to authenticate a user. It requires a username and password to be passed in the request body. If the user is authenticated successfully, a token is returned in the response body.
  name: Fever Authentication API
  slug: fever-authentication-api
- baseURL: https://data-reporting-api.prod.feverup.com/v1
  baseurl_source: declared
  description: These endpoints provide an interface to extract the data available in FeverZone reports. The delay of the data is less than 15 minutes from reality. The route `/feverzone/sales-by-reseller` allows the
  name: Fever FeverZone API
  slug: fever-feverzone-api
- baseURL: https://data-reporting-api.prod.feverup.com/v1
  baseurl_source: declared
  description: 'These endpoints enable to access order-item data. ## Filtering Options The endpoint supports filtering by: | Parameter | Type | Description | |-----------|------|-------------| | `order_ids` | array[i'
  name: Fever Order Items API
  slug: fever-order-items-api
- baseURL: https://data-reporting-api.prod.feverup.com/v1
  baseurl_source: declared
  description: 'The goal of the Plan endpoint is to provide all information about the plans/events/experiences/listings organised by a partner. The delay of the data is less than 10 minutes from reality. ## Model doc'
  name: Fever Plans API
  slug: fever-plans-api
- baseURL: https://data-reporting-api.prod.feverup.com/v1
  baseurl_source: declared
  description: 'The goal of the Session Endpoint is to provide all information about the session (or ticket types) of a plan. The delay of the data is less than 10 minutes from reality. ## Request filters `POST /v1/s'
  name: Fever Sessions API
  slug: fever-sessions-api
artifact_total: 38
collections:
- collection_type: open
  name: Fever - Reporting Authentication API
  slug: open-fever-authentication-api
- collection_type: open
  name: Fever - Reporting Authentication FeverZone API
  slug: open-fever-feverzone-api
- collection_type: open
  name: Fever - Reporting Authentication Order Items API
  slug: open-fever-order-items-api
- collection_type: open
  name: Fever - Reporting Authentication Plans API
  slug: open-fever-plans-api
- collection_type: open
  name: Fever - Reporting Authentication Sessions API
  slug: open-fever-sessions-api
common:
- group: design
  href: https://artifacts.apis.io/fever/rules/fever-rules.yml
  title: ''
  type: Spectral
  url: rules/fever-rules.yml
- group: design
  href: https://artifacts.apis.io/fever/json-ld/fever-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fever-context.jsonld
- group: design
  href: https://artifacts.apis.io/fever/vocabulary/fever-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fever-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/fever/mcp/fever-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fever-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/fever/hosts/fever-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fever-hosts.yml
- group: other
  href: https://artifacts.apis.io/fever/vendors/fever-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fever-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Feverup
- group: other
  href: https://artifacts.apis.io/fever/capabilities/fever-capability-edges.yml
  title: Fever Business Capability Map
  type: CapabilityMap
  url: capabilities/fever-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/fever/overlays/fever-reporting-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fever-reporting-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.feverup.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.feverup.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://data-reporting-api.prod.feverup.com/v1/redoc
- group: agent
  href: https://artifacts.apis.io/fever/mcp/fever-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fever-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fever/well-known/fever-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fever-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fever/authentication/fever-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fever-authentication.yml
- group: agent
  href: https://artifacts.apis.io/fever/agentic-access/fever-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fever-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/fever/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fever/errors/fever-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fever-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fever/conventions/fever-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fever-conventions.yml
- group: operate
  href: https://artifacts.apis.io/fever/rate-limits/fever-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fever-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fever/lifecycle/fever-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fever-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.data-reporting-api.prod.feverup.com/
- group: design
  href: https://artifacts.apis.io/fever/conformance/fever-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fever-conformance.yml
- group: design
  href: https://artifacts.apis.io/fever/data-model/fever-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fever-data-model.yml
- group: auth
  href: https://artifacts.apis.io/fever/security/fever-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fever-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://fever.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feverup.com/legal/terms_en.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feverup.com/legal/privacy_en.html
- group: company
  title: ''
  type: Website
  url: https://www.feverup.com
- group: commercial
  href: https://artifacts.apis.io/fever/terms/fever-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fever-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fever/privacy/fever-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fever-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fever/eligibility/fever-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fever-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fever/data-license/fever-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fever-data-license.yml
created: '2026-07-17'
description: 'Fever is a global live-entertainment discovery and ticketing platform that helps millions of people find events, activities and experiences in their city, and gives venues and partners the tools to sell and analyze tickets. For developers Fever exposes two public surfaces: an official Model Context Protocol (MCP) server over its real-time global event catalog (tools search_cities and search_events, OAuth 2.0 with PKCE), and a partner-facing Reporting API delivering in-depth event sales data (orders, tickets, financials, plan and session details) for CRM, BI, data-warehouse and ERP integration. Fever is backed by Accel and General Catalyst.'
image: https://feverup.com/_astro/og-image-fever.PfP_3GVw.jpg
json_schemas:
- name: Body_create_token_auth_token_post
  property_count: 2
  slug: fever-body-create-token-auth-token-post
- name: OrderItemParams
  property_count: 5
  slug: fever-order-item-params
- name: PlansParams
  property_count: 1
  slug: fever-plans-params
- name: SalesByResellerParams
  property_count: 2
  slug: fever-sales-by-reseller-params
- name: SalesByTicketTypeParams
  property_count: 6
  slug: fever-sales-by-ticket-type-params
- name: SalesSummaryParams
  property_count: 6
  slug: fever-sales-summary-params
- name: Search[Order, OrderItemParams]
  property_count: 3
  slug: fever-search-order-order-item-params-input
- name: Search[Order, OrderItemParams]
  property_count: 3
  slug: fever-search-order-order-item-params-output
- name: Search[PlanDimension, PlansParams]
  property_count: 3
  slug: fever-search-plan-dimension-plans-params-input
- name: Search[PlanDimension, PlansParams]
  property_count: 3
  slug: fever-search-plan-dimension-plans-params-output
- name: Search[SalesByReseller, SalesByResellerParams]
  property_count: 3
  slug: fever-search-sales-by-reseller-sales-by-reseller-params-input
- name: Search[SalesByTicketType, SalesByTicketTypeParams]
  property_count: 3
  slug: fever-search-sales-by-ticket-type-sales-by-ticket-type-params-input
- name: Search[SalesByTicketType, SalesByTicketTypeParams]
  property_count: 3
  slug: fever-search-sales-by-ticket-type-sales-by-ticket-type-params-output
- name: Search[SessionDimension, SessionsParams]
  property_count: 3
  slug: fever-search-session-dimension-sessions-params-input
- name: Search[SessionDimension, SessionsParams]
  property_count: 3
  slug: fever-search-session-dimension-sessions-params-output
- name: SearchStatus
  property_count: 2
  slug: fever-search-status
- name: SessionsParams
  property_count: 4
  slug: fever-sessions-params
- name: Token
  property_count: 2
  slug: fever-token
jsonld:
- class_count: 98
  name: Fever Context
  property_count: 235
  slug: fever-context
layout: provider
mcp_servers:
- description: Official Fever MCP server exposing Fever's global live-entertainment event catalog to MCP-compatible clients (Claude Desktop, Cursor, Windsurf, Claude Code). Data is real-time, updated at the same rat
  name: Fever MCP Server
  slug: fever
modified: '2026-07-19'
name: Fever
nav: Providers
network: true
overview: 'Fever publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, FeverZone API, Order Items API, and 2 more. Tagged areas include Company, Consumer, Live Entertainment, Event, and Ticketing.


  The Fever catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fever''s developer surface includes documentation, API reference, authentication, support, and 29 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 2
  name: Fever Rate Limits
  slug: fever-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Fever API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 4
  slug: fever-rules
scopes:
- name: Fever Scopes
  scope_count: 0
  slug: fever-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.69
  coverage:
    artifact_dirs: 37
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 25.0
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fever/fever-2026-07-25T214354.png
security:
- kind: authentication
  name: Fever Authentication
  slug: fever-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Fever Domain Security
  slug: fever-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: extract-fever-order-item-sales-data
  slug: fever-extract-order-items
  url: https://artifacts.apis.io/fever/skills/fever-extract-order-items.md
- name: Search Fever events via MCP
  slug: fever-search-events-mcp
  url: https://artifacts.apis.io/fever/skills/fever-search-events-mcp.md
slug: fever
tags:
- Company
- Consumer
- Live Entertainment
- Event
- Ticketing
- Experience
- Reporting
- MCP
website: https://www.feverup.com
---
