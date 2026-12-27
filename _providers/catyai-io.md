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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.catyai.io
  baseurl_source: declared
  description: 'The CatyAI REST API at api.catyai.io, as documented on docs.catyai.io: public commerce and catalog endpoints (product search over the CatyAI Shop affiliate catalog by query, GTIN, SKU, price, category'
  name: CatyAI API
  slug: catyai-io-api
- description: Public remote Model Context Protocol server (streamable HTTP) exposing the caty_affiliate_catalog tool for searching products, prices, availability and merchant purchase links across Romanian online s
  name: CatyAI MCP Server
  slug: catyai-mcp-server
- description: A2A v1.0 JSON-RPC agent for read-only product search, exact GTIN or SKU lookup and merchant directory listing across Romanian online stores, with prices in RON and purchase links to each merchant, des
  name: CatyAI Commercial Agent (A2A)
  slug: catyai-commercial-agent
artifact_total: 22
asyncapis:
- description: ''
  name: Catyai Io Webhooks
  slug: catyai-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/catyai-io/rate-limits/catyai-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/catyai-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/catyai-io/plans/catyai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/catyai-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/catyai-io/rules/catyai-io-rules.yml
  title: ''
  type: Spectral
  url: rules/catyai-io-rules.yml
- group: design
  href: https://artifacts.apis.io/catyai-io/json-ld/catyai-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/catyai-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/catyai-io/vocabulary/catyai-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/catyai-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/catyai-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/catyai-io/asyncapi/catyai-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/catyai-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/catyai-io/data-model/catyai-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/catyai-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/catyai-io/conventions/catyai-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/catyai-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/catyai-io/authentication/catyai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/catyai-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/catyai-io/errors/catyai-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/catyai-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/catyai-io/conformance/catyai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/catyai-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/catyai-io/llms/catyai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/catyai-io-llms.txt
- group: other
  href: https://artifacts.apis.io/catyai-io/a2a/catyai-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/catyai-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/catyai-io/mcp/catyai-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/catyai-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/catyai-io/mcp/catyai-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/catyai-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/catyai-io/well-known/catyai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/catyai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/catyai-io/hosts/catyai-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/catyai-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/catyai-io/integrations/catyai-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/catyai-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/catyai-io/vendors/catyai-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/catyai-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://catyai.io/trust-center/
- group: auth
  href: https://artifacts.apis.io/catyai-io/security/catyai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catyai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://catyai.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.catyai.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.catyai.io/api/overview.html
- group: docs
  title: API Reference (preview)
  type: APIReference
  url: https://catyai.io/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.catyai.io/guide/getting-started.html
- group: company
  title: ''
  type: Blog
  url: https://catyai.io/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://catyai.io/press/
- group: commercial
  title: ''
  type: Pricing
  url: https://catyai.io/en/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.catyai.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://catyai.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://catyai.io/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/payai-x
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@CatyAI-c5n
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://catyai.io/gdpr/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://catyai.io/gdpr/
created: '2026-12-23'
description: CatyAI is a managed commercial intelligence service for online stores, operated by PAYAI-X S.R.L. (Bucharest, Romania). It audits and corrects product catalogs, distributes them to Google Shopping (as a CSS partner), marketplaces such as eMAG and Trendyol, and AI assistants, and reports which products, campaigns and channels generate profit. It also runs CatyAI Shop, a Romanian multi-merchant price-comparison marketplace exposed to agents through a public product lookup API, a public MCP server and an A2A agent card, alongside a chat widget API, an admin API and webhooks for its conversational assistant.
image: https://catyai.io/catyai-og-20261209-v2.png
json_schemas:
- name: GetApiAdminConversationsIdResponse
  property_count: 10
  slug: catyai-io-get-api-admin-conversations-id-response
- name: GetApiWidgetsWidgetidGeoStatsResponse
  property_count: 4
  slug: catyai-io-get-api-widgets-widgetid-geo-stats-response
- name: GetApiWidgetsWidgetidOrdersOrderidResponse
  property_count: 8
  slug: catyai-io-get-api-widgets-widgetid-orders-orderid-response
- name: PostApiWebhooksOrdersWidgetidRequest
  property_count: 8
  slug: catyai-io-post-api-webhooks-orders-widgetid-request
- name: PostApiWhatsappSendRequest
  property_count: 3
  slug: catyai-io-post-api-whatsapp-send-request
- name: PostApiWidgetLeadRequest
  property_count: 6
  slug: catyai-io-post-api-widget-lead-request
jsonld:
- class_count: 45
  name: Catyai Io Context
  property_count: 78
  slug: catyai-io-context
layout: provider
mcp_servers:
- description: Public remote MCP server (streamable HTTP) for CatyAI Shop, exposing one public tool, caty_affiliate_catalog, for searching products, prices, availability and merchant purchase links across Romanian o
  name: CatyAI MCP Server
  slug: catyai-mcp-server
- description: ''
  name: CatyAI MCP Server
  slug: mcp
modified: '2026-12-23'
name: CatyAI
nav: Providers
network: true
overview: 'CatyAI is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Product Catalog, Product Search, and Price Comparison.


  The CatyAI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CatyAI''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, YouTube channel, and 30 more developer resources.'
plans:
- name: CatyAI Plans Pricing
  plan_count: 5
  slug: catyai-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 8
  name: CatyAI Rate Limits
  slug: catyai-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: CatyAI API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 4
  slug: catyai-io-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 15.1
      score: 30.7
      weight: 0.15
    base: 48.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.96
  coverage:
    artifact_dirs: 24
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 43.6
    discoverability: 81.7
    operational_transparency: 35.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CatyAI Authentication
  slug: catyai-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CatyAI Domain Security
  slug: catyai-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: catyai-io-chat-widget-session
  slug: catyai-io-chat-widget-session
  url: https://artifacts.apis.io/catyai-io/skills/catyai-io-chat-widget-session.md
- name: catyai-io-create-widget
  slug: catyai-io-create-widget
  url: https://artifacts.apis.io/catyai-io/skills/catyai-io-create-widget.md
- name: catyai-io-manage-leads
  slug: catyai-io-manage-leads
  url: https://artifacts.apis.io/catyai-io/skills/catyai-io-manage-leads.md
- name: catyai-io-search-romanian-products
  slug: catyai-io-search-romanian-products
  url: https://artifacts.apis.io/catyai-io/skills/catyai-io-search-romanian-products.md
slug: catyai-io
tags:
- Company
- E-Commerce
- Product Catalog
- Product Search
- Price Comparison
- Google Shopping
- AI Agents
- MCP
- A2A
- Romania
website: https://catyai.io/
---
