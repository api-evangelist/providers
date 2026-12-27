---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ecominsights Agentic Access
  operation_count: 11
  slug: ecominsights-io-agentic-access
  summary_line: 11 operations
api_count: 2
apis:
- description: Remote (streamable HTTP) MCP server exposing read-only tools for Amazon product, brand, seller, keyword and category data to AI assistants. claude.ai, ChatGPT and Claude Code connect with OAuth sign-i
  name: Ecominsights MCP Server
  slug: ecominsights-mcp-server
- baseURL: https://api.ecominsights.io/functions/v1/api/v1
  baseurl_source: declared
  description: The Brands API from Ecominsights, for brands.
  name: Ecominsights Brands API
  slug: ecominsights-io-brands-api
- baseURL: https://api.ecominsights.io/functions/v1/api/v1
  baseurl_source: declared
  description: The Categories API from Ecominsights, for categories.
  name: Ecominsights Categories API
  slug: ecominsights-io-categories-api
- baseURL: https://api.ecominsights.io/functions/v1/api/v1
  baseurl_source: declared
  description: The Keywords API from Ecominsights, for keywords.
  name: Ecominsights Keywords API
  slug: ecominsights-io-keywords-api
- baseURL: https://api.ecominsights.io/functions/v1/api/v1
  baseurl_source: declared
  description: The Me API from Ecominsights, for me.
  name: Ecominsights Me API
  slug: ecominsights-io-me-api
- baseURL: https://api.ecominsights.io/functions/v1/api/v1
  baseurl_source: declared
  description: The Products API from Ecominsights, for products.
  name: Ecominsights Products API
  slug: ecominsights-io-products-api
- baseURL: https://api.ecominsights.io/functions/v1/api/v1
  baseurl_source: declared
  description: The Sellers API from Ecominsights, for sellers.
  name: Ecominsights Sellers API
  slug: ecominsights-io-sellers-api
- baseURL: https://api.ecominsights.io/functions/v1/api/v1
  baseurl_source: declared
  description: The Usage API from Ecominsights, for usage.
  name: Ecominsights Usage API
  slug: ecominsights-io-usage-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/ecominsights-io/agentic-access/ecominsights-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ecominsights-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ecominsights-io/rate-limits/ecominsights-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ecominsights-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ecominsights-io/plans/ecominsights-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ecominsights-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ecominsights-io/rules/ecominsights-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ecominsights-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ecominsights-io/json-ld/ecominsights-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ecominsights-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ecominsights-io/vocabulary/ecominsights-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ecominsights-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ecominsights-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ecominsights-io/data-model/ecominsights-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ecominsights-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/ecominsights-io/conventions/ecominsights-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ecominsights-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ecominsights-io/scopes/ecominsights-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ecominsights-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/ecominsights-io/lifecycle/ecominsights-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ecominsights-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ecominsights-io/errors/ecominsights-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ecominsights-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ecominsights-io/conformance/ecominsights-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ecominsights-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/ecominsights-io/overlays/ecominsights-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ecominsights-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ecominsights-io/llms/ecominsights-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecominsights-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ecominsights-io/mcp/ecominsights-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ecominsights-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ecominsights-io/mcp/ecominsights-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ecominsights-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/ecominsights-io/hosts/ecominsights-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ecominsights-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ecominsights-io/integrations/ecominsights-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ecominsights-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ecominsights-io/vendors/ecominsights-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ecominsights-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ecominsights-io/authentication/ecominsights-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ecominsights-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ecominsights-io/security/ecominsights-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecominsights-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ecominsights.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ecominsights.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://app.ecominsights.io/developers/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.ecominsights.io/developers/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://help.ecominsights.io/c/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.ecominsights.io/
- group: company
  title: ''
  type: Blog
  url: https://ecominsights.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://ecominsights.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.ecominsights.io/auth
- group: start
  title: ''
  type: Login
  url: https://app.ecominsights.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.ecominsights.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.ecominsights.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ecominsights.io/privacy-policy/
created: '2026-12-24'
description: Ecominsights is an Amazon market intelligence platform that estimates monthly sales, revenue and prices for Amazon.com products, brands and sellers, plus keyword search volume, for private-label sellers, agencies, brands, investors and strategy teams. It exposes this data through a read-only REST API (API-key authenticated, cursor-paginated JSON with monthly history) and a remote MCP server that lets AI assistants such as Claude, ChatGPT and Cursor query the same data with OAuth sign-in or an API key.
image: https://raw.githubusercontent.com/nnhh-arch/ecominsights-mcp-server/main/logo-400.png
json_schemas:
- name: Envelope
  property_count: 2
  slug: ecominsights-io-envelope
jsonld:
- class_count: 3
  name: Ecominsights Io Context
  property_count: 22
  slug: ecominsights-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.ecominsights.io over streamable HTTP requiring OAuth; 9 tools listed.
  name: Ecominsights MCP Server
  slug: ecominsights-mcp-server
modified: '2026-12-24'
name: Ecominsights
nav: Providers
network: true
overview: 'Ecominsights publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Brands API, Categories API, Keywords API, and 5 more. Tagged areas include Company, Amazon, E-Commerce, Market Intelligence, and Analytics.


  The Ecominsights catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ecominsights'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Ecominsights Plans Pricing
  plan_count: 4
  slug: ecominsights-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 9
  name: Ecominsights Rate Limits
  slug: ecominsights-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Ecominsights API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: ecominsights-io-rules
scopes:
- name: Ecominsights Scopes
  scope_count: 1
  slug: ecominsights-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 53.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.21
  coverage:
    artifact_dirs: 27
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.9
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Ecominsights Authentication
  slug: ecominsights-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Ecominsights Domain Security
  slug: ecominsights-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: ecominsights-io-competitor-analysis
  slug: ecominsights-io-competitor-analysis
  url: https://artifacts.apis.io/ecominsights-io/skills/ecominsights-io-competitor-analysis.md
- name: ecominsights-io-market-sizing
  slug: ecominsights-io-market-sizing
  url: https://artifacts.apis.io/ecominsights-io/skills/ecominsights-io-market-sizing.md
- name: ecominsights-io-product-research
  slug: ecominsights-io-product-research
  url: https://artifacts.apis.io/ecominsights-io/skills/ecominsights-io-product-research.md
slug: ecominsights-io
tags:
- Company
- Amazon
- E-Commerce
- Market Intelligence
- Analytics
- Keyword Research
- MCP
- Sellers
website: https://ecominsights.io/
---
