---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 2
  name: proxy.monster Agentic Access
  operation_count: 50
  slug: proxy-monster-agentic-access
  summary_line: 50 operations · 24 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server that lets AI assistants quote, order and manage proxies; its protected-resource document names dashboard.proxy.monster as the authorization server with scope mcp, and the provider do
  name: proxy.monster MCP Server
  slug: proxy-monster-mcp
- baseURL: https://dashboard.proxy.monster/api/v1
  baseurl_source: declared
  description: Your account, balance and balance movements.
  name: proxy.monster Account API
  slug: proxy-monster-account-api
- baseURL: https://dashboard.proxy.monster/api/v1
  baseurl_source: declared
  description: Products, live prices and server-side quotes.
  name: proxy.monster Catalog and prices API
  slug: proxy-monster-catalog-and-prices-api
- baseURL: https://dashboard.proxy.monster/api/v1
  baseurl_source: declared
  description: Invoices of your account.
  name: proxy.monster Invoices API
  slug: proxy-monster-invoices-api
- baseURL: https://dashboard.proxy.monster/api/v1
  baseurl_source: declared
  description: Orders are paid from your balance at once. Always send an Idempotency-Key.
  name: proxy.monster Orders API
  slug: proxy-monster-orders-api
- baseURL: https://dashboard.proxy.monster/api/v1
  baseurl_source: declared
  description: Sub-users, traffic allocation, bulk orders, reseller prices and exports. Needs the reseller scope.
  name: proxy.monster Reseller API
  slug: proxy-monster-reseller-api
- baseURL: https://dashboard.proxy.monster/api/v1
  baseurl_source: declared
  description: 'Your proxies: access details, proxy lists, usage, renewals, IP allow-lists and credentials.'
  name: proxy.monster Services API
  slug: proxy-monster-services-api
- baseURL: https://dashboard.proxy.monster/api/v1
  baseurl_source: declared
  description: Health check and this API description.
  name: proxy.monster System API
  slug: proxy-monster-system-api
- baseURL: https://dashboard.proxy.monster/api/v1
  baseurl_source: declared
  description: Traffic usage per service and per day.
  name: proxy.monster Usage API
  slug: proxy-monster-usage-api
- baseURL: https://dashboard.proxy.monster/api/v1
  baseurl_source: declared
  description: Endpoints we call when something happens on your account, signed with HMAC-SHA256.
  name: proxy.monster Webhooks API
  slug: proxy-monster-webhooks-api
artifact_total: 30
asyncapis:
- description: ''
  name: Proxy Monster Webhooks
  slug: proxy-monster-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/proxy-monster/agentic-access/proxy-monster-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/proxy-monster-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/proxy-monster/rate-limits/proxy-monster-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proxy-monster-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/proxy-monster/plans/proxy-monster-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proxy-monster-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/proxy-monster/rules/proxy-monster-rules.yml
  title: ''
  type: Spectral
  url: rules/proxy-monster-rules.yml
- group: design
  href: https://artifacts.apis.io/proxy-monster/json-ld/proxy-monster-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/proxy-monster-context.jsonld
- group: design
  href: https://artifacts.apis.io/proxy-monster/vocabulary/proxy-monster-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proxy-monster-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/proxy-monster/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/proxy-monster/asyncapi/proxy-monster-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/proxy-monster-webhooks.yml
- group: design
  href: https://artifacts.apis.io/proxy-monster/data-model/proxy-monster-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proxy-monster-data-model.yml
- group: operate
  href: https://artifacts.apis.io/proxy-monster/changelog/proxy-monster-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/proxy-monster-changelog.yml
- group: design
  href: https://artifacts.apis.io/proxy-monster/conventions/proxy-monster-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/proxy-monster-conventions.yml
- group: design
  href: https://artifacts.apis.io/proxy-monster/conventions/proxy-monster-conventions.yml
  title: ''
  type: Conventions
  url: conventions/proxy-monster-conventions.yml
- group: auth
  href: https://artifacts.apis.io/proxy-monster/authentication/proxy-monster-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proxy-monster-authentication.yml
- group: auth
  href: https://artifacts.apis.io/proxy-monster/scopes/proxy-monster-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/proxy-monster-scopes.yml
- group: design
  href: https://artifacts.apis.io/proxy-monster/lifecycle/proxy-monster-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/proxy-monster-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/proxy-monster/errors/proxy-monster-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/proxy-monster-problem-types.yml
- group: design
  href: https://artifacts.apis.io/proxy-monster/conformance/proxy-monster-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proxy-monster-conformance.yml
- group: other
  href: https://artifacts.apis.io/proxy-monster/overlays/proxy-monster-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/proxy-monster-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/proxy-monster/llms/proxy-monster-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proxy-monster-llms.txt
- group: build
  href: https://artifacts.apis.io/proxy-monster/mcp/proxy-monster-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/proxy-monster-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/proxy-monster/mcp/proxy-monster-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/proxy-monster-mcp.yml
- group: agent
  href: https://artifacts.apis.io/proxy-monster/well-known/proxy-monster-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proxy-monster-well-known.yml
- group: other
  href: https://artifacts.apis.io/proxy-monster/hosts/proxy-monster-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proxy-monster-hosts.yml
- group: build
  href: https://artifacts.apis.io/proxy-monster/integrations/proxy-monster-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/proxy-monster-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/proxy-monster/vendors/proxy-monster-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/proxy-monster-vendors.yml
- group: build
  href: https://artifacts.apis.io/proxy-monster/packages/proxy-monster-packages.yml
  title: ''
  type: SDKs
  url: packages/proxy-monster-packages.yml
- group: build
  href: https://artifacts.apis.io/proxy-monster/packages/proxy-monster-packages.yml
  title: ''
  type: Packages
  url: packages/proxy-monster-packages.yml
- group: auth
  href: https://artifacts.apis.io/proxy-monster/security/proxy-monster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxy-monster-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proxy.monster
- group: docs
  title: ''
  type: Documentation
  url: https://proxy.monster/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://dashboard.proxy.monster/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://dashboard.proxy.monster/docs/api/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://proxy.monster/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proxy.monster/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proxy.monster/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/proxy-monster
created: '2026-12-24'
description: proxy.monster is a proxy service published by Stellar Group SAS, a French simplified joint-stock company registered in Aix-en-Provence. It sells rotating residential, static residential (ISP), dedicated and rotating datacenter, and rotating IPv6 proxies over HTTP(S) and SOCKS5, plus residential VPS and RDP servers, with payment by crypto, card or SBP. The provider states that sign-up needs only an e-mail address (its own 'no KYC' claim). A REST API for the client area (orders, services, proxy lists, balance), described in OpenAPI, and a remote MCP server at mcp.proxy.monster let developers and AI assistants quote, order and manage proxies.
image: https://proxy.monster/og/home.jpg?v=8310b62fb5
json_schemas:
- name: Order
  property_count: 12
  slug: proxy-monster-order
- name: Product
  property_count: 13
  slug: proxy-monster-product
- name: Quote
  property_count: 18
  slug: proxy-monster-quote
- name: ServiceDetail
  property_count: 16
  slug: proxy-monster-service-detail
- name: Service
  property_count: 15
  slug: proxy-monster-service
- name: SubUserDetail
  property_count: 9
  slug: proxy-monster-sub-user-detail
jsonld:
- class_count: 55
  name: Proxy Monster Context
  property_count: 128
  slug: proxy-monster-context
layout: provider
mcp_servers:
- description: Remote MCP server (streamable HTTP) run by proxy.monster that exposes a proxy.monster account to MCP clients as twelve tools for balance, products, quotes, locations, services, usage, proxy lists, cod
  name: proxy.monster MCP server
  slug: proxy-monster-mcp-server
modified: '2026-12-24'
name: proxy.monster
nav: Providers
network: true
overview: 'proxy.monster publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Catalog and prices API, Invoices API, and 7 more. Tagged areas include Company, Proxies, Residential Proxies, Datacenter Proxies, and SOCKS5.


  The proxy.monster catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  proxy.monster''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, and 30 more developer resources.'
plans:
- name: proxy.monster Plans Pricing
  plan_count: 35
  slug: proxy-monster-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: proxy.monster Rate Limits
  slug: proxy-monster-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: proxy.monster API Rules
  rule_count: 68
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 8
  slug: proxy-monster-rules
scopes:
- name: proxy.monster Scopes
  scope_count: 4
  slug: proxy-monster-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 60.2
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
    base: 58.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.17
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 85.0
    developer_ergonomics: 48.3
    discoverability: 75.0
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
      marker_coverage: 100.0
      total: 9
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
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: proxy.monster Authentication
  slug: proxy-monster-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: proxy.monster Domain Security
  slug: proxy-monster-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: buy-proxies
  slug: proxy-monster-buy-proxies
  url: https://artifacts.apis.io/proxy-monster/skills/proxy-monster-buy-proxies.md
- name: manage-service
  slug: proxy-monster-manage-service
  url: https://artifacts.apis.io/proxy-monster/skills/proxy-monster-manage-service.md
- name: reseller
  slug: proxy-monster-reseller
  url: https://artifacts.apis.io/proxy-monster/skills/proxy-monster-reseller.md
- name: webhooks
  slug: proxy-monster-webhooks
  url: https://artifacts.apis.io/proxy-monster/skills/proxy-monster-webhooks.md
slug: proxy-monster
tags:
- Company
- Proxies
- Residential Proxies
- Datacenter Proxies
- SOCKS5
- Web Scraping
- MCP
website: https://proxy.monster
---
