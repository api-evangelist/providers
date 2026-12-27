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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: PokéWallet Agentic Access
  operation_count: 36
  slug: pokewallet-io-agentic-access
  summary_line: 36 operations · 3 acting
api_count: 2
apis:
- description: Hosted Model Context Protocol server (Streamable HTTP) exposing read-only tools for searching cards and reading TCGPlayer and CardMarket prices across the twelve supported games. It forwards the calle
  name: PokéWallet MCP Server
  slug: pokewallet-mcp-server
- baseURL: https://api.pokewallet.io
  baseurl_source: declared
  description: The games API from PokéWallet, for games.
  name: PokéWallet Games API
  slug: pokewallet-io-games-api
- baseURL: https://api.pokewallet.io
  baseurl_source: declared
  description: The meta API from PokéWallet, for meta.
  name: PokéWallet Meta API
  slug: pokewallet-io-meta-api
- baseURL: https://api.pokewallet.io
  baseurl_source: declared
  description: The onepiece API from PokéWallet, for onepiece.
  name: PokéWallet Onepiece API
  slug: pokewallet-io-onepiece-api
- baseURL: https://api.pokewallet.io
  baseurl_source: declared
  description: The pokemon API from PokéWallet, for pokemon.
  name: PokéWallet Pokemon API
  slug: pokewallet-io-pokemon-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/pokewallet-io/agentic-access/pokewallet-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pokewallet-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pokewallet-io/rate-limits/pokewallet-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pokewallet-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pokewallet-io/plans/pokewallet-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pokewallet-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pokewallet-io/rules/pokewallet-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pokewallet-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pokewallet-io/json-ld/pokewallet-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pokewallet-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pokewallet-io/vocabulary/pokewallet-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pokewallet-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pokewallet-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pokewallet-io/data-model/pokewallet-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pokewallet-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pokewallet-io/changelog/pokewallet-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pokewallet-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/pokewallet-io/conventions/pokewallet-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pokewallet-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/pokewallet-io/sandbox/pokewallet-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pokewallet-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/pokewallet-lab/pokewallet-sdk/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/pokewallet-io/security/pokewallet-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pokewallet-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/pokewallet-io/lifecycle/pokewallet-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pokewallet-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pokewallet-io/errors/pokewallet-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pokewallet-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pokewallet-io/conformance/pokewallet-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pokewallet-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pokewallet-io/llms/pokewallet-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pokewallet-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pokewallet-io/mcp/pokewallet-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pokewallet-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pokewallet-io/mcp/pokewallet-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pokewallet-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/pokewallet-io/hosts/pokewallet-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pokewallet-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pokewallet-io/vendors/pokewallet-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pokewallet-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pokewallet-io/packages/pokewallet-io-packages.yml
  title: ''
  type: Packages
  url: packages/pokewallet-io-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@pokewallet/sdk
- group: auth
  href: https://artifacts.apis.io/pokewallet-io/authentication/pokewallet-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pokewallet-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pokewallet-io/security/pokewallet-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pokewallet-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pokewallet.io/
- group: docs
  title: ''
  type: APIReference
  url: https://pokewallet.io/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://pokewallet.io/api-docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pokewallet.io/developers/sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://pokewallet.io/api-docs
- group: company
  title: ''
  type: Blog
  url: https://pokewallet.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pokewallet-lab
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/pokewallet-lab/pokewallet-sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://pokewallet.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pokewallet.io/auth/login?source=pokemon&signup=1
- group: start
  title: ''
  type: Login
  url: https://pokewallet.io/auth/login
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/znDxEjmDVP
- group: company
  title: ''
  type: About
  url: https://pokewallet.io/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pokewallet.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pokewallet.io/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/pokewallet-lab/pokewallet-sdk/releases
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pokewallet.io/privacy-policy
created: '2026-12-25'
description: 'PokéWallet is a trading card game price data service that offers a REST API for Pokémon TCG, One Piece Card Game and ten more card games (Magic: The Gathering, Yu-Gi-Oh!, Disney Lorcana, Flesh and Blood and others), returning card, set and search data with daily TCGPlayer (USD) and CardMarket (EUR) prices, price history, set statistics and top-card rankings. It publishes an OpenAPI description, official TypeScript and Python SDKs, and a hosted read-only MCP server that lets AI assistants query the same data with the caller''s own API key.'
image: https://pokewallet.io/og-image.png?v=2
json_schemas:
- name: BatchCardsResponse
  property_count: 7
  slug: pokewallet-io-batch-cards-response
- name: Card
  property_count: 5
  slug: pokewallet-io-card
- name: CompletionValueResponse
  property_count: 3
  slug: pokewallet-io-completion-value-response
- name: OpBatchCardsResponse
  property_count: 7
  slug: pokewallet-io-op-batch-cards-response
- name: StatisticsResponse
  property_count: 3
  slug: pokewallet-io-statistics-response
- name: TrendingResponse
  property_count: 2
  slug: pokewallet-io-trending-response
jsonld:
- class_count: 38
  name: Pokewallet Io Context
  property_count: 110
  slug: pokewallet-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pokewallet.io requiring an API key; 11 tools listed.
  name: PokéWallet MCP Server
  slug: pok-wallet-mcp-server
modified: '2026-12-25'
name: PokéWallet
nav: Providers
network: true
overview: 'PokéWallet publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Games API, Meta API, Onepiece API, and 2 more. Tagged areas include Company, Trading Cards, Pokemon, Pricing Data, and Collectibles.


  The PokéWallet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PokéWallet''s developer surface includes changelog, sandbox, authentication, API reference, documentation, getting-started guide, engineering blog, and 35 more developer resources.'
plans:
- name: PokéWallet Plans Pricing
  plan_count: 5
  slug: pokewallet-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 8
  name: PokéWallet Rate Limits
  slug: pokewallet-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: PokéWallet API Rules
  rule_count: 55
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 8
  slug: pokewallet-io-rules
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 20.6
      score: 38.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.3
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 68.7
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 38.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PokéWallet Authentication
  slug: pokewallet-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PokéWallet Domain Security
  slug: pokewallet-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PokéWallet Vulnerability Disclosure
  slug: pokewallet-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: batch-card-lookup
  slug: pokewallet-io-batch-card-lookup
  url: https://artifacts.apis.io/pokewallet-io/skills/pokewallet-io-batch-card-lookup.md
- name: look-up-card-price
  slug: pokewallet-io-look-up-card-price
  url: https://artifacts.apis.io/pokewallet-io/skills/pokewallet-io-look-up-card-price.md
- name: track-market-trends
  slug: pokewallet-io-track-market-trends
  url: https://artifacts.apis.io/pokewallet-io/skills/pokewallet-io-track-market-trends.md
- name: value-a-set
  slug: pokewallet-io-value-a-set
  url: https://artifacts.apis.io/pokewallet-io/skills/pokewallet-io-value-a-set.md
slug: pokewallet-io
tags:
- Company
- Trading Cards
- Pokemon
- Pricing Data
- Collectibles
- Games
- MCP
- Market Data
website: https://pokewallet.io/
---
