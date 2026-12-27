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
  band: agent-native
  dimensions:
    agent_card: conformant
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ShopGEO Agentic Access
  operation_count: 4
  slug: shopgeo-dev-agentic-access
  summary_line: 4 operations · 4 acting
api_count: 1
apis:
- description: 'Remote Streamable HTTP Model Context Protocol server exposing the same ShopGEO audit tools to AI agents such as Claude Code, Cursor and Codex, authenticated with the same bearer workspace key or x402 '
  name: ShopGEO MCP Server
  slug: shopgeo-mcp-server
- baseURL: https://shopgeo.dev
  baseurl_source: declared
  description: The Tools API from ShopGEO, for tools.
  name: ShopGEO Tools API
  slug: shopgeo-dev-tools-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/shopgeo-dev/agentic-access/shopgeo-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shopgeo-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shopgeo-dev/plans/shopgeo-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shopgeo-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shopgeo-dev/rules/shopgeo-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/shopgeo-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/shopgeo-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shopgeo-dev/conventions/shopgeo-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shopgeo-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/shopgeo-dev/conventions/shopgeo-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shopgeo-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/shopgeo-dev/errors/shopgeo-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/shopgeo-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/shopgeo-dev/errors/shopgeo-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shopgeo-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shopgeo-dev/conformance/shopgeo-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shopgeo-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shopgeo-dev/llms/shopgeo-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shopgeo-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/shopgeo-dev/a2a/shopgeo-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/shopgeo-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/shopgeo-dev/mcp/shopgeo-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/shopgeo-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/shopgeo-dev/mcp/shopgeo-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shopgeo-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shopgeo-dev/well-known/shopgeo-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shopgeo-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/shopgeo-dev/hosts/shopgeo-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shopgeo-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/shopgeo-dev/vendors/shopgeo-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shopgeo-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/shopgeo-dev/packages/shopgeo-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/shopgeo-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/shopgeo-dev/packages/shopgeo-dev-packages.yml
  title: ''
  type: Packages
  url: packages/shopgeo-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/shopgeo-dev/authentication/shopgeo-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shopgeo-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shopgeo-dev/security/shopgeo-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopgeo-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shopgeo.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shopgeo.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://shopgeo.dev/developers
- group: docs
  title: ''
  type: APIReference
  url: https://shopgeo.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://shopgeo.dev/guides/chatgpt-shopping-audit-by-us-state
- group: commercial
  title: ''
  type: Pricing
  url: https://shopgeo.dev/ai-info
- group: start
  title: ''
  type: SignUp
  url: https://shopgeo.dev/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shopgeo.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shopgeo.dev/privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/anthonymorey/shopgeo-mcp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://shopgeo.dev/privacy
created: '2026-12-23'
description: ShopGEO (shopgeo.dev), operated by Aussie-AI Ltd (England & Wales), is a generative engine optimization (GEO) service that checks whether ChatGPT Shopping, Perplexity, Google Gemini and Google AI Overviews recommend a brand or store, capturing product cards, merchant prices, sponsored AI slots and cited source URLs by country or US state. It is available as a web app, a REST API described by a published OpenAPI 3.1 document, and a remote Streamable HTTP MCP server, all billed from a prepaid credit wallet or accountless x402 USDC payments.
image: https://shopgeo.dev/static/media/shopgeo-hero-poster.jpg?v=25
layout: provider
mcp_servers:
- description: ShopGEO runs a remote Streamable HTTP MCP server at https://shopgeo.dev/mcp. An anonymous initialize (HTTP 200, protocolVersion 2025-06-18, serverInfo shopgeo-mcp 1.0.0) and tools/list (HTTP 200) were
  name: ShopGEO MCP Server
  slug: shopgeo-mcp
modified: '2026-12-23'
name: ShopGEO
nav: Providers
network: true
overview: 'ShopGEO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Tools API, and 1 more. Tagged areas include Company, Generative Engine Optimization, AI Search Visibility, E-Commerce, and MCP.


  The ShopGEO catalog on APIs.io includes 1 Spectral governance ruleset.


  ShopGEO''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 25 more developer resources.'
plans:
- name: ShopGEO Plans Pricing
  plan_count: 4
  slug: shopgeo-dev-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: ShopGEO Rate Limits
  slug: shopgeo-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: ShopGEO API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: shopgeo-dev-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.97
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 61.5
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ShopGEO Authentication
  slug: shopgeo-dev-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: ShopGEO Domain Security
  slug: shopgeo-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: shopgeo
  slug: shopgeo-dev-shopgeo
  url: https://artifacts.apis.io/shopgeo-dev/skills/shopgeo-dev-shopgeo.md
slug: shopgeo-dev
tags:
- Company
- Generative Engine Optimization
- AI Search Visibility
- E-Commerce
- MCP
- Marketing
- SEO
- x402
website: https://shopgeo.dev/
---
