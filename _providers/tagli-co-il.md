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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: TAGLI Agentic Access
  operation_count: 20
  slug: tagli-co-il-agentic-access
  summary_line: 20 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://tagli.co.il
  baseurl_source: declared
  description: Machine-readable product catalog and single-product canonical contracts (BuyAction V2 / V3).
  name: TAGLI Semantic Commerce Catalog API
  slug: tagli-co-il-catalog-api
- baseURL: https://tagli.co.il
  baseurl_source: declared
  description: Corporate identity, capabilities, and machine discovery endpoints.
  name: TAGLI Semantic Commerce Discovery API
  slug: tagli-co-il-discovery-api
- baseURL: https://tagli.co.il
  baseurl_source: declared
  description: Fast machine search engine (v4.0) for resolving product IDs.
  name: TAGLI Semantic Commerce Search API
  slug: tagli-co-il-search-api
- description: 'The public WordPress REST API (wp-json) of the TAGLI Semantic Commerce website at tagli.co.il: the route index of the site''s content management system, catalogued as one site surface rather than as se'
  name: TAGLI Semantic Commerce Website (WordPress REST)
  slug: tagli-co-il-website-wordpress-rest
- baseURL: https://tagli.co.il/wp-json/tagli/v1/ucp
  baseurl_source: declared
  description: 'TAGLI-UCP adapter for the Universal Commerce Protocol (spec 2026-08-25): a discovery profile at /.well-known/ucp, read-only catalog search and product lookup, and checkout sessions that escalate to hu'
  name: TAGLI Universal Commerce Protocol (UCP) API
  slug: tagli-co-il-ucp-api
- baseURL: https://tagli.co.il
  baseurl_source: declared
  description: 'Remote Model Context Protocol server (Streamable HTTP) exposing product search, product contracts, business profile, manufacturing capabilities, estimates, official quotes and HOLD-gated order intent '
  name: TAGLI MCP Server API
  slug: tagli-co-il-mcp-api
- baseURL: https://tagli.co.il
  baseurl_source: declared
  description: 'Agentic Commerce REST track: agent handshake, server-validated price estimates, official multi-item B2B quotes and quote status.'
  name: TAGLI Agentic Commerce Quotes API
  slug: tagli-co-il-quotes-api
- baseURL: https://tagli.co.il
  baseurl_source: declared
  description: Knowledge Graph 6 export of TAGLI products, manufacturing capabilities and entity data.
  name: TAGLI Knowledge Graph API
  slug: tagli-co-il-kg-api
- baseURL: https://tagli.co.il
  baseurl_source: declared
  description: Retrieval of the verified PDF for an official public quote.
  name: TAGLI Quote PDF API
  slug: tagli-co-il-pdf-api
- baseURL: https://tagli.co.il
  baseurl_source: declared
  description: Order intent and human approval (OTP, approve, reject) routes that keep autonomous ordering and payment on HOLD until a human approves.
  name: TAGLI Restricted HOLD API
  slug: tagli-co-il-restricted-hold-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/tagli-co-il/capabilities/tagli-co-il-capability-edges.yml
  title: TAGLI Business Capability Map
  type: CapabilityMap
  url: capabilities/tagli-co-il-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/tagli-co-il/rate-limits/tagli-co-il-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tagli-co-il-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/tagli-co-il/integrations/tagli-co-il-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tagli-co-il-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/tagli-co-il/agentic-access/tagli-co-il-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tagli-co-il-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tagli-co-il/rules/tagli-co-il-rules.yml
  title: ''
  type: Spectral
  url: rules/tagli-co-il-rules.yml
- group: design
  href: https://artifacts.apis.io/tagli-co-il/json-ld/tagli-co-il-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tagli-co-il-context.jsonld
- group: design
  href: https://artifacts.apis.io/tagli-co-il/vocabulary/tagli-co-il-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tagli-co-il-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tagli-co-il/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tagli-co-il/data-model/tagli-co-il-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tagli-co-il-data-model.yml
- group: design
  href: https://artifacts.apis.io/tagli-co-il/conventions/tagli-co-il-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tagli-co-il-conventions.yml
- group: design
  href: https://artifacts.apis.io/tagli-co-il/conventions/tagli-co-il-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tagli-co-il-conventions.yml
- group: design
  href: https://artifacts.apis.io/tagli-co-il/errors/tagli-co-il-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tagli-co-il-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tagli-co-il/conformance/tagli-co-il-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tagli-co-il-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tagli-co-il/llms/tagli-co-il-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tagli-co-il-llms.txt
- group: build
  href: https://artifacts.apis.io/tagli-co-il/mcp/tagli-co-il-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tagli-co-il-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tagli-co-il/mcp/tagli-co-il-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tagli-co-il-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tagli-co-il/well-known/tagli-co-il-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tagli-co-il-well-known.yml
- group: other
  href: https://artifacts.apis.io/tagli-co-il/hosts/tagli-co-il-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tagli-co-il-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://tagli.co.il/blog/
- group: auth
  href: https://artifacts.apis.io/tagli-co-il/authentication/tagli-co-il-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tagli-co-il-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tagli-co-il/security/tagli-co-il-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tagli-co-il-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tagli.co.il
- group: docs
  title: ''
  type: Documentation
  url: https://tagli.co.il/ai-transparency/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tagli.co.il/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://tagli.co.il/customer-service/contact/
- group: docs
  title: ''
  type: APIReference
  url: https://tagli.co.il/openapi.json
created: '2026-11-21'
description: 'TAGLI (operated by Tzafon Mapping Systems Ltd., Rosh Pina, Israel) is a B2B physical manufacturer of branded promotional products and corporate gifts, doing in-house UV, DTF and pad printing and fiber/CO2 laser engraving rather than selling software. It publishes a machine-readable commerce infrastructure for AI agents: a provider-hosted OpenAPI 3.1 contract, a remote MCP server listed in the official MCP Registry as il.co.tagli/commerce, a Universal Commerce Protocol (UCP) discovery profile at /.well-known/ucp, a knowledge graph, and server-validated B2B estimates and official quotes, with autonomous ordering and payment on HOLD pending human approval.'
image: https://tagli.co.il/wp-content/uploads/2026/05/site-logo.png
json_schemas:
- name: AgentHandshake
  property_count: 9
  slug: tagli-co-il-agent-handshake
- name: AgentStatus
  property_count: 9
  slug: tagli-co-il-agent-status
- name: EstimateRequest
  property_count: 5
  slug: tagli-co-il-estimate-request
- name: EstimateResponse
  property_count: 16
  slug: tagli-co-il-estimate-response
- name: HumanActionResponse
  property_count: 2
  slug: tagli-co-il-human-action-response
- name: HumanApproveRequest
  property_count: 4
  slug: tagli-co-il-human-approve-request
- name: HumanRejectRequest
  property_count: 5
  slug: tagli-co-il-human-reject-request
- name: HumanRequestOtpRequest
  property_count: 3
  slug: tagli-co-il-human-request-otp-request
- name: MachineSearchResponse
  property_count: 6
  slug: tagli-co-il-machine-search-response
- name: McpJsonRpcRequest
  property_count: 4
  slug: tagli-co-il-mcp-json-rpc-request
- name: McpJsonRpcResponse
  property_count: 4
  slug: tagli-co-il-mcp-json-rpc-response
- name: McpManifest
  property_count: 14
  slug: tagli-co-il-mcp-manifest
- name: McpStatus
  property_count: 9
  slug: tagli-co-il-mcp-status
- name: OrderIntentRequest
  property_count: 2
  slug: tagli-co-il-order-intent-request
- name: ProductCatalogResponse
  property_count: 11
  slug: tagli-co-il-product-catalog-response
- name: QuoteRequest
  property_count: 6
  slug: tagli-co-il-quote-request
- name: QuoteResponse
  property_count: 21
  slug: tagli-co-il-quote-response
- name: UcpGenericJsonObject
  property_count: 0
  slug: tagli-co-il-ucp-generic-json-object
jsonld:
- class_count: 32
  name: Tagli Co Il Context
  property_count: 145
  slug: tagli-co-il-context
layout: provider
mcp_servers:
- description: Remote MCP server at tagli.co.il requiring an API key; 10 tools listed.
  name: TAGLI MCP Server
  slug: tagli-b2b-autonomous-commerce-mcp-server
modified: '2026-12-03'
name: TAGLI
nav: Providers
network: true
overview: 'TAGLI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Semantic Commerce Catalog API, Semantic Commerce Discovery API, Semantic Commerce Search API, and 7 more. Tagged areas include Company, E-Commerce, Promotional Products, Israel, and B2B.


  The TAGLI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TAGLI''s developer surface includes engineering blog, authentication, documentation, API reference, and 22 more developer resources.'
plans:
- name: TAGLI Plans Pricing
  plan_count: 0
  slug: tagli-co-il-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: TAGLI Rate Limits
  slug: tagli-co-il-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: TAGLI API Rules
  rule_count: 66
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 9
  slug: tagli-co-il-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.27
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 29.9
    developer_ergonomics: 32.0
    discoverability: 66.7
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: platform-generated
    skills: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TAGLI Authentication
  slug: tagli-co-il-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: TAGLI Domain Security
  slug: tagli-co-il-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: tagli-search-and-quote
  slug: tagli-co-il-search-and-quote
  url: https://artifacts.apis.io/tagli-co-il/skills/tagli-co-il-search-and-quote.md
- name: tagli-ucp-checkout
  slug: tagli-co-il-ucp-checkout
  url: https://artifacts.apis.io/tagli-co-il/skills/tagli-co-il-ucp-checkout.md
slug: tagli-co-il
tags:
- Company
- E-Commerce
- Promotional Products
- Israel
- B2B
- Manufacturing
- MCP
- Universal Commerce Protocol
- Agentic Commerce
website: https://tagli.co.il
---
