---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: BuyWhere Agentic Access
  operation_count: 12
  slug: buywhere-ai-agentic-access
  summary_line: 12 operations · 1 acting
api_count: 1
apis:
- description: Hosted Model Context Protocol server (JSON-RPC 2.0 over HTTP POST) exposing BuyWhere catalog tools for search, product lookup, comparison, deals, best price, similar products and merchant product inge
  name: BuyWhere MCP Server
  slug: buywhere-mcp-server
- baseURL: https://api.buywhere.ai/v1
  baseurl_source: declared
  description: The Auth API from BuyWhere, for auth.
  name: BuyWhere Auth API
  slug: buywhere-ai-auth-api
- baseURL: https://api.buywhere.ai/v1
  baseurl_source: declared
  description: The Categories API from BuyWhere, for categories.
  name: BuyWhere Categories API
  slug: buywhere-ai-categories-api
- baseURL: https://api.buywhere.ai/v1
  baseurl_source: declared
  description: The Featured API from BuyWhere, for featured.
  name: BuyWhere Featured API
  slug: buywhere-ai-featured-api
- baseURL: https://api.buywhere.ai/v1
  baseurl_source: declared
  description: The Products API from BuyWhere, for products.
  name: BuyWhere Products API
  slug: buywhere-ai-products-api
- baseURL: https://api.buywhere.ai/v1
  baseurl_source: declared
  description: The Usage API from BuyWhere, for usage.
  name: BuyWhere Usage API
  slug: buywhere-ai-usage-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/buywhere-ai/agentic-access/buywhere-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/buywhere-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/buywhere-ai/rate-limits/buywhere-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/buywhere-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/buywhere-ai/plans/buywhere-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buywhere-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/buywhere-ai/rules/buywhere-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/buywhere-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/buywhere-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/buywhere-ai/conventions/buywhere-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/buywhere-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/buywhere-ai/scopes/buywhere-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/buywhere-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://buywhere.ai/agent-dx
- group: operate
  title: ''
  type: StatusPage
  url: https://buywhere.ai/status
- group: design
  href: https://artifacts.apis.io/buywhere-ai/lifecycle/buywhere-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/buywhere-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/buywhere-ai/errors/buywhere-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/buywhere-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/buywhere-ai/errors/buywhere-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/buywhere-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/buywhere-ai/conformance/buywhere-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buywhere-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/buywhere-ai/llms/buywhere-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buywhere-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/buywhere-ai/a2a/buywhere-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/buywhere-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/buywhere-ai/mcp/buywhere-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/buywhere-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/buywhere-ai/mcp/buywhere-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/buywhere-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/buywhere-ai/well-known/buywhere-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buywhere-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/buywhere-ai/hosts/buywhere-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/buywhere-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/buywhere-ai/integrations/buywhere-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/buywhere-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/buywhere-ai/packages/buywhere-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/buywhere-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/buywhere-ai/packages/buywhere-ai-packages.yml
  title: ''
  type: Packages
  url: packages/buywhere-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/buywhere-ai/authentication/buywhere-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buywhere-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://buywhere.ai/
- group: auth
  href: https://artifacts.apis.io/buywhere-ai/security/buywhere-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buywhere-ai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://buywhere.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://buywhere.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://buywhere.ai/docs/api-reference/bulk
- group: start
  title: ''
  type: GettingStarted
  url: https://buywhere.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://buywhere.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://buywhere.ai/register
- group: start
  title: ''
  type: Login
  url: https://buywhere.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buywhere.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buywhere.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://buywhere.ai/contact
- group: other
  title: ''
  type: APICatalog
  url: https://buywhere.ai/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://buywhere.ai/privacy
created: '2026-12-23'
description: BuyWhere (BuyWhere Pte. Ltd., Singapore) runs an agent-native product catalog API and hosted MCP server for AI shopping agents. It normalizes products and offers from e-commerce platforms such as Shopee, Lazada, Amazon, Walmart, FairPrice and Carousell into one schema, with keyword, semantic and hybrid search, price comparison, deals, price history, similar-product lookup and location-aware deliver_to ranking so agents only recommend products their user can receive. Deepest coverage is Singapore (live) and the United States (preview).
image: https://buywhere.ai/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.buywhere.ai requiring an API key; 13 tools listed.
  name: BuyWhere MCP Server
  slug: buywhere-mcp-server
modified: '2026-12-23'
name: BuyWhere
nav: Providers
network: true
overview: 'BuyWhere publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Categories API, Featured API, and 3 more. Tagged areas include Company, Product Catalog, E-Commerce, Price Comparison, and Shopping Agents.


  The BuyWhere catalog on APIs.io includes 1 Spectral governance ruleset.


  BuyWhere''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, support, and 30 more developer resources.'
plans:
- name: BuyWhere Plans Pricing
  plan_count: 4
  slug: buywhere-ai-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 6
  name: BuyWhere Rate Limits
  slug: buywhere-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: BuyWhere API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 2
  slug: buywhere-ai-rules
scopes:
- name: BuyWhere Scopes
  scope_count: 2
  slug: buywhere-ai-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.84
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 48.3
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BuyWhere Authentication
  slug: buywhere-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BuyWhere Domain Security
  slug: buywhere-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: find-deals
  slug: buywhere-ai-find-deals
  url: https://artifacts.apis.io/buywhere-ai/skills/buywhere-ai-find-deals.md
- name: search-and-compare-products
  slug: buywhere-ai-search-and-compare-products
  url: https://artifacts.apis.io/buywhere-ai/skills/buywhere-ai-search-and-compare-products.md
- name: track-product-prices
  slug: buywhere-ai-track-product-prices
  url: https://artifacts.apis.io/buywhere-ai/skills/buywhere-ai-track-product-prices.md
slug: buywhere-ai
tags:
- Company
- Product Catalog
- E-Commerce
- Price Comparison
- Shopping Agents
- MCP
- Singapore
- Retail
website: https://buywhere.ai/
---
