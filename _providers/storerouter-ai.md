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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: StoreRouter Agentic Access
  operation_count: 34
  slug: storerouter-ai-agentic-access
  summary_line: 34 operations · 7 acting
api_count: 1
apis:
- description: Remote Streamable HTTP Model Context Protocol server exposing product search, product lookup, taxonomy, brand, store, and BigQuery listing tools that mirror the Catalog API, authenticated with OAuth 2
  name: StoreRouter MCP Server
  slug: storerouter-mcp-server
- baseURL: https://api.storerouter.ai/v1
  baseurl_source: declared
  description: The brands API from StoreRouter, for brands.
  name: StoreRouter Brands API
  slug: storerouter-ai-brands-api
- baseURL: https://api.storerouter.ai/v1
  baseurl_source: declared
  description: The platform-catalog-api API from StoreRouter, for platform-catalog-api.
  name: StoreRouter Platform Catalog API
  slug: storerouter-ai-platform-catalog-api-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/storerouter-ai/agentic-access/storerouter-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/storerouter-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/storerouter-ai/rate-limits/storerouter-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/storerouter-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/storerouter-ai/plans/storerouter-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/storerouter-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/storerouter-ai/rules/storerouter-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/storerouter-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/storerouter-ai/json-ld/storerouter-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/storerouter-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/storerouter-ai/vocabulary/storerouter-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/storerouter-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/storerouter-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/storerouter-ai/data-model/storerouter-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/storerouter-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/storerouter-ai/cli/storerouter-ai-cli.yml
  title: ''
  type: CLI
  url: cli/storerouter-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/storerouter-ai/changelog/storerouter-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/storerouter-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/storerouter-ai/conventions/storerouter-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/storerouter-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/storerouter-ai/conventions/storerouter-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/storerouter-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/storerouter-ai/lifecycle/storerouter-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/storerouter-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/storerouter-ai/errors/storerouter-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/storerouter-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/storerouter-ai/conformance/storerouter-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/storerouter-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/storerouter-ai/llms/storerouter-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storerouter-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/storerouter-ai/mcp/storerouter-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/storerouter-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/storerouter-ai/mcp/storerouter-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/storerouter-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/storerouter-ai/well-known/storerouter-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/storerouter-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/storerouter-ai/hosts/storerouter-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/storerouter-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/storerouter-ai/integrations/storerouter-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/storerouter-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/storerouter-ai/vendors/storerouter-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/storerouter-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/storerouter-ai/packages/storerouter-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/storerouter-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/storerouter-ai/packages/storerouter-ai-packages.yml
  title: ''
  type: Packages
  url: packages/storerouter-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/storerouter-ai/authentication/storerouter-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/storerouter-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://storerouter.ai/
- group: auth
  href: https://artifacts.apis.io/storerouter-ai/security/storerouter-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storerouter-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://storerouter.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://storerouter.ai/docs/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://storerouter.ai/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.storerouter.ai
- group: company
  title: ''
  type: Blog
  url: https://storerouter.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://storerouter.ai/docs/changelog/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://storerouter.ai/docs/guides/pricing-and-billing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.storerouter.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://storerouter.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://storerouter.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/octogen-ai
- group: other
  title: ''
  type: Playground
  url: https://storerouter.ai/playground
created: '2026-12-24'
description: 'StoreRouter, operated by Octogen Systems, Inc. (formerly branded Octogen), provides ecommerce product data for AI agents: one API across many online stores to search products, look up and parse any product page into a single enriched product schema, find similar products and alternatives, discover brands and stores, and browse a shared product taxonomy. It ships a REST Catalog API, a remote MCP server with OAuth 2.1 sign-in, Python and TypeScript SDKs, and a CLI, billed per successful request from prepaid credit.'
image: https://storerouter.ai/opengraph-image
json_schemas:
- name: BrandCoverageResponse
  property_count: 16
  slug: storerouter-ai-brand-coverage-response
- name: MerchantProductUrlLookupResponse
  property_count: 14
  slug: storerouter-ai-merchant-product-url-lookup-response
- name: ProgrammaticFacetCountsRequest
  property_count: 17
  slug: storerouter-ai-programmatic-facet-counts-request
- name: ProgrammaticMoreLikeThisRequest
  property_count: 17
  slug: storerouter-ai-programmatic-more-like-this-request
- name: ProgrammaticProductLookupResponse
  property_count: 14
  slug: storerouter-ai-programmatic-product-lookup-response
- name: ProgrammaticProductSearchRequest
  property_count: 21
  slug: storerouter-ai-programmatic-product-search-request
jsonld:
- class_count: 120
  name: Storerouter Ai Context
  property_count: 332
  slug: storerouter-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dev.storerouter.ai over streamable HTTP requiring OAuth; 20 tools listed.
  name: StoreRouter MCP Server
  slug: storerouter-mcp-server
modified: '2026-12-24'
name: StoreRouter
nav: Providers
network: true
overview: 'StoreRouter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Brands API, Platform Catalog API, and 1 more. Tagged areas include Company, E-Commerce, Product Data, Product Search, and AI Agents.


  The StoreRouter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StoreRouter''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 32 more developer resources.'
plans:
- name: StoreRouter Plans Pricing
  plan_count: 2
  slug: storerouter-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 4
  name: StoreRouter Rate Limits
  slug: storerouter-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: StoreRouter API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 4
    warn: 4
  slug: storerouter-ai-rules
score:
  band: strong
  composite: 64.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.04
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 82.9
    developer_ergonomics: 81.4
    discoverability: 75.0
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StoreRouter Authentication
  slug: storerouter-ai-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: StoreRouter Domain Security
  slug: storerouter-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: octogen
  slug: storerouter-ai-agent-onboarding
  url: https://artifacts.apis.io/storerouter-ai/skills/storerouter-ai-agent-onboarding.md
- name: storerouter-lookup-product
  slug: storerouter-ai-lookup-product
  url: https://artifacts.apis.io/storerouter-ai/skills/storerouter-ai-lookup-product.md
- name: storerouter-merchant
  slug: storerouter-ai-merchant-onboarding
  url: https://artifacts.apis.io/storerouter-ai/skills/storerouter-ai-merchant-onboarding.md
- name: storerouter-search-products
  slug: storerouter-ai-search-products
  url: https://artifacts.apis.io/storerouter-ai/skills/storerouter-ai-search-products.md
slug: storerouter-ai
tags:
- Company
- E-Commerce
- Product Data
- Product Search
- AI Agents
- MCP
- Catalog
- Retail
website: https://storerouter.ai/
---
