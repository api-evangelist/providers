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
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: BuyWhere Agentic Access
  operation_count: 12
  slug: buywhere-agentic-access
  summary_line: 12 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.buywhere.ai/v1
  baseurl_source: declared
  description: Product taxonomy and category browsing.
  name: BuyWhere Categories API
  slug: buywhere-categories-api
- baseURL: https://api.buywhere.ai/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Product search, lookup, comparison, deals, and price history.
  name: BuyWhere Products API
  slug: buywhere-products-api
- baseURL: https://api.buywhere.ai/v1
  baseurl_source: declared
  description: The Auth API from BuyWhere — 1 operation(s) for auth.
  name: BuyWhere Auth API
  slug: buywhere-auth-api
- baseURL: https://api.buywhere.ai/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Featured API from BuyWhere — 1 operation(s) for featured.
  name: BuyWhere Featured API
  slug: buywhere-featured-api
- baseURL: https://api.buywhere.ai/v1
  baseurl_source: declared
  description: The Usage API from BuyWhere — 1 operation(s) for usage.
  name: BuyWhere Usage API
  slug: buywhere-usage-api
artifact_total: 34
collections:
- collection_type: open
  name: BuyWhere Product Catalog Authentication API
  slug: open-buywhere-authentication-api
- collection_type: open
  name: BuyWhere Product Catalog Authentication Categories API
  slug: open-buywhere-categories-api
- collection_type: open
  name: BuyWhere Product Catalog Authentication Products API
  slug: open-buywhere-products-api
- collection_type: open
  name: BuyWhere Product Catalog API
  slug: open-buywhere
common:
- group: other
  href: https://artifacts.apis.io/buywhere/capabilities/buywhere-capability-edges.yml
  title: BuyWhere Business Capability Map
  type: CapabilityMap
  url: capabilities/buywhere-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/buywhere/a2a/buywhere-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/buywhere-a2a.yml
- group: agent
  href: https://artifacts.apis.io/buywhere/agentic-access/buywhere-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/buywhere-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/buywhere/security/buywhere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buywhere-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/buywhere/authentication/buywhere-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buywhere-authentication.yml
- group: company
  title: Website
  type: Website
  url: https://api.buywhere.ai/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://api.buywhere.ai/
- group: docs
  title: MCP Integration Guide
  type: MCPDocumentation
  url: https://api.buywhere.ai/docs/guides/mcp
- group: agent
  title: MCP Endpoint
  type: MCPEndpoint
  url: https://api.buywhere.ai/mcp
- group: docs
  title: OpenAPI Specification (Upstream)
  type: OpenAPI
  url: https://api.buywhere.ai/openapi.json
- group: build
  title: AI Plugin Manifest
  type: PluginManifest
  url: https://api.buywhere.ai/.well-known/ai-plugin.json
- group: agent
  title: LLMs.txt
  type: LlmsText
  url: https://api.buywhere.ai/llms.txt
- group: company
  title: BuyWhere US Edition
  type: Website
  url: https://api.buywhere.ai/us/
- group: build
  title: GitHub Organization
  type: GitHub
  url: https://github.com/BuyWhere
- group: build
  title: Primary GitHub Repository
  type: GitHub
  url: https://github.com/BuyWhere/buywhere
- group: commercial
  href: https://artifacts.apis.io/buywhere/plans/buywhere-plans-pricing.yml
  title: Plans and Pricing
  type: Plans
  url: plans/buywhere-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/buywhere/rate-limits/buywhere-rate-limits.yml
  title: Rate Limits
  type: RateLimits
  url: rate-limits/buywhere-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/buywhere/finops/buywhere-finops.yml
  title: FinOps
  type: FinOps
  url: finops/buywhere-finops.yml
- group: design
  href: https://artifacts.apis.io/buywhere/vocabulary/buywhere-vocabulary.yml
  title: Vocabulary
  type: Vocabulary
  url: vocabulary/buywhere-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/buywhere/json-ld/buywhere-context.jsonld
  title: JSON-LD Context
  type: JSONLD
  url: json-ld/buywhere-context.jsonld
created: '2026-05-16'
description: Agent-native, MCP-native product catalog and price comparison API for Southeast Asia and US e-commerce. Search 1.5M+ products across Shopee, Lazada, Carousell, FairPrice, Best Denki, Amazon, Walmart, Best Buy, and 20+ retailers. AI agents and MCP clients discover and route purchases to local merchants through a hosted MCP HTTP endpoint at api.buywhere.ai/mcp or via the @buywhere/mcp-server STDIO package.
examples:
- key_count: 2
  name: BuyWhere Compareproducts Example
  slug: buywhere-compareProducts-example
- key_count: 2
  name: BuyWhere Getcategoryproducts Example
  slug: buywhere-getCategoryProducts-example
- key_count: 2
  name: BuyWhere Getdeals Example
  slug: buywhere-getDeals-example
- key_count: 2
  name: BuyWhere Getproduct Example
  slug: buywhere-getProduct-example
- key_count: 2
  name: BuyWhere Getproductprices Example
  slug: buywhere-getProductPrices-example
- key_count: 2
  name: BuyWhere Listcategories Example
  slug: buywhere-listCategories-example
- key_count: 3
  name: BuyWhere Mcp Tools Call Example
  slug: buywhere-mcp-tools-call-example
- key_count: 2
  name: BuyWhere Registeragent Example
  slug: buywhere-registerAgent-example
- key_count: 2
  name: BuyWhere Searchproducts Example
  slug: buywhere-searchProducts-example
finops:
- has_sources: true
  method: generated
  name: BuyWhere Finops
  primary_unit: ''
  service_category: Commerce / Product Catalog
  slug: buywhere-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: BuyWhere Category
  property_count: 4
  slug: buywhere-category
- name: BuyWhere Offer
  property_count: 14
  slug: buywhere-offer
- name: BuyWhere Price History
  property_count: 5
  slug: buywhere-price-history
- name: BuyWhere Product
  property_count: 20
  slug: buywhere-product
json_structures:
- name: BuyWhere Offer Structure
  property_count: 0
  slug: buywhere-offer-structure
- name: BuyWhere Product Structure
  property_count: 0
  slug: buywhere-product-structure
jsonld:
- class_count: 25
  name: Buywhere Context
  property_count: 4
  slug: buywhere-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.buywhere.ai over HTTP; 13 tools listed.
  name: BuyWhere MCP Server
  slug: buywhere
modified: '2026-05-19'
name: BuyWhere
nav: Providers
network: true
overview: 'BuyWhere publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Categories API, Products API, Auth API, and 2 more. Tagged areas include E-Commerce, Shopping, Price Comparison, SEA, and Southeast Asia.


  The BuyWhere catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  BuyWhere''s developer surface includes authentication, documentation, GitHub presence, and 17 more developer resources.'
plans:
- name: BuyWhere Plans Pricing
  plan_count: 3
  slug: buywhere-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: BuyWhere Rate Limits
  slug: buywhere-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BuyWhere — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: buywhere-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: BuyWhere API Rules
  rule_count: 14
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 9
  slug: buywhere-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.21
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 69.5
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/buywhere/buywhere-2026-06-20T173822.png
security:
- kind: authentication
  name: BuyWhere Authentication
  slug: buywhere-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BuyWhere Domain Security
  slug: buywhere-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: buywhere
tags:
- E-Commerce
- Shopping
- Price Comparison
- SEA
- Southeast Asia
- AI Agents
- Product Catalog
- A2A
website: https://api.buywhere.ai/
---
