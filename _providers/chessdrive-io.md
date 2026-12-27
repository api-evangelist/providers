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
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ChessDrive Agentic Access
  operation_count: 8
  slug: chessdrive-io-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- description: The hosted ChessDrive Connector, a Streamable HTTP MCP server exposing the ChessDrive tools (generate, search, engine, get_game, show_board, list_models, usage, balance, study_key) to Claude, ChatGPT,
  name: ChessDrive MCP Connector
  slug: chessdrive-mcp-connector
- baseURL: https://api.chessdrive.io
  baseurl_source: declared
  description: The Balance API from ChessDrive, for balance.
  name: ChessDrive Balance API
  slug: chessdrive-io-balance-api
- baseURL: https://api.chessdrive.io
  baseurl_source: declared
  description: The Embed API from ChessDrive, for embed.
  name: ChessDrive Embed API
  slug: chessdrive-io-embed-api
- baseURL: https://api.chessdrive.io
  baseurl_source: declared
  description: The Engine API from ChessDrive, for engine.
  name: ChessDrive Engine API
  slug: chessdrive-io-engine-api
- baseURL: https://api.chessdrive.io
  baseurl_source: declared
  description: The Generate API from ChessDrive, for generate.
  name: ChessDrive Generate API
  slug: chessdrive-io-generate-api
- baseURL: https://api.chessdrive.io
  baseurl_source: declared
  description: The Models API from ChessDrive, for models.
  name: ChessDrive Models API
  slug: chessdrive-io-models-api
- baseURL: https://api.chessdrive.io
  baseurl_source: declared
  description: The Search API from ChessDrive, for search.
  name: ChessDrive Search API
  slug: chessdrive-io-search-api
- baseURL: https://api.chessdrive.io
  baseurl_source: declared
  description: The Study keys API from ChessDrive, for study keys.
  name: ChessDrive Study keys API
  slug: chessdrive-io-study-keys-api
- baseURL: https://api.chessdrive.io
  baseurl_source: declared
  description: The Usage API from ChessDrive, for usage.
  name: ChessDrive Usage API
  slug: chessdrive-io-usage-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/chessdrive-io/agentic-access/chessdrive-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chessdrive-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chessdrive-io/rate-limits/chessdrive-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chessdrive-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chessdrive-io/plans/chessdrive-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chessdrive-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chessdrive-io/rules/chessdrive-io-rules.yml
  title: ''
  type: Spectral
  url: rules/chessdrive-io-rules.yml
- group: design
  href: https://artifacts.apis.io/chessdrive-io/json-ld/chessdrive-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chessdrive-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/chessdrive-io/vocabulary/chessdrive-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chessdrive-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chessdrive-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chessdrive-io/data-model/chessdrive-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chessdrive-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/chessdrive-io/cli/chessdrive-io-cli.yml
  title: ''
  type: CLI
  url: cli/chessdrive-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/chessdrive-io/changelog/chessdrive-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chessdrive-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/chessdrive-io/conventions/chessdrive-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chessdrive-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/chessdrive-io/sandbox/chessdrive-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chessdrive-io-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://chessdrive.io/legal/deprecations
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/6V2I9VSTsH
- group: design
  href: https://artifacts.apis.io/chessdrive-io/lifecycle/chessdrive-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chessdrive-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chessdrive-io/errors/chessdrive-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chessdrive-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chessdrive-io/conformance/chessdrive-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chessdrive-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/chessdrive-io/overlays/chessdrive-io-docs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chessdrive-io-docs-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chessdrive-io/llms/chessdrive-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chessdrive-io-llms.txt
- group: build
  href: https://artifacts.apis.io/chessdrive-io/mcp/chessdrive-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/chessdrive-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chessdrive-io/mcp/chessdrive-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chessdrive-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/chessdrive-io/well-known/chessdrive-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chessdrive-io-security.txt
- group: agent
  href: https://artifacts.apis.io/chessdrive-io/well-known/chessdrive-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chessdrive-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chessdrive-io/hosts/chessdrive-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chessdrive-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/chessdrive-io/integrations/chessdrive-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/chessdrive-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/chessdrive-io/packages/chessdrive-io-packages.yml
  title: ''
  type: SDKs
  url: packages/chessdrive-io-packages.yml
- group: build
  href: https://artifacts.apis.io/chessdrive-io/packages/chessdrive-io-packages.yml
  title: ''
  type: Packages
  url: packages/chessdrive-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://chessdrive.io/security
- group: auth
  href: https://artifacts.apis.io/chessdrive-io/authentication/chessdrive-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chessdrive-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chessdrive-io/security/chessdrive-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chessdrive-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chessdrive-io/security/chessdrive-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chessdrive-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chessdrive.io/
- group: docs
  title: ''
  type: Documentation
  url: https://chessdrive.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://chessdrive.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://chessdrive.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://chessdrive.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://chessdrive.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/edgecaseai
- group: start
  title: ''
  type: Login
  url: https://chessdrive.io/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://chessdrive.io/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://chessdrive.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chessdrive.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chessdrive.io/terms
- group: operate
  title: ''
  type: Support
  url: https://chessdrive.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chessdrive.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://chessdrive.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://chessdrive.io/privacy
- group: operate
  title: ''
  type: SupportLifetime
  url: https://chessdrive.io/legal/deprecations
created: '2026-12-24'
description: 'ChessDrive, from Edgecase Labs LLC, is chess AI for Claude and ChatGPT: it gives an AI assistant a chess engine and two chess models of its own, Knight and Queen, to review games, explain positions and prep for opponents. For developers the same chess comes as four APIs - Generate (prose answers about a position with legal, checked moves), Embed (positions and chess text in one vector space), Search (moves, players and filtered positions from a large game corpus) and Engine (Stockfish analysis) - plus a CLI, a local stdio MCP server and a hosted MCP Connector at https://api.chessdrive.io/mcp.'
image: https://chessdrive.io/icon.png
json_schemas:
- name: BalanceResponse
  property_count: 8
  slug: chessdrive-io-balance-response
- name: EmbedRequest
  property_count: 5
  slug: chessdrive-io-embed-request
- name: EmbedResponse
  property_count: 6
  slug: chessdrive-io-embed-response
- name: EngineRequest
  property_count: 9
  slug: chessdrive-io-engine-request
- name: SearchGamesResponse
  property_count: 8
  slug: chessdrive-io-search-games-response
- name: SearchRequest
  property_count: 10
  slug: chessdrive-io-search-request
jsonld:
- class_count: 60
  name: Chessdrive Io Context
  property_count: 135
  slug: chessdrive-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.chessdrive.io requiring OAuth; 10 tools listed.
  name: ChessDrive MCP
  slug: chessdrive-mcp
modified: '2026-12-24'
name: ChessDrive
nav: Providers
network: true
overview: 'ChessDrive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Balance API, Embed API, Engine API, and 6 more. Tagged areas include Company, Chess, Artificial Intelligence, LLM, and Embeddings.


  The ChessDrive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ChessDrive''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 41 more developer resources.'
plans:
- name: ChessDrive Plans Pricing
  plan_count: 4
  slug: chessdrive-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 25
  name: ChessDrive Rate Limits
  slug: chessdrive-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: ChessDrive API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 5
    warn: 2
  slug: chessdrive-io-rules
score:
  band: exemplar
  composite: 74.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.27
      facet: regulatory
      mean: 15.1
      score: 43.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.39
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 80.6
    developer_ergonomics: 76.7
    discoverability: 85.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ChessDrive Authentication
  slug: chessdrive-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ChessDrive Domain Security
  slug: chessdrive-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ChessDrive Vulnerability Disclosure
  slug: chessdrive-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: chessdrive-io-analyze-position
  slug: chessdrive-io-analyze-position
  url: https://artifacts.apis.io/chessdrive-io/skills/chessdrive-io-analyze-position.md
- name: chessdrive-io-check-usage-and-balance
  slug: chessdrive-io-check-usage-and-balance
  url: https://artifacts.apis.io/chessdrive-io/skills/chessdrive-io-check-usage-and-balance.md
- name: chessdrive-io-create-study-key
  slug: chessdrive-io-create-study-key
  url: https://artifacts.apis.io/chessdrive-io/skills/chessdrive-io-create-study-key.md
- name: chessdrive-io-embed-positions
  slug: chessdrive-io-embed-positions
  url: https://artifacts.apis.io/chessdrive-io/skills/chessdrive-io-embed-positions.md
- name: chessdrive-io-review-a-game
  slug: chessdrive-io-review-a-game
  url: https://artifacts.apis.io/chessdrive-io/skills/chessdrive-io-review-a-game.md
- name: chessdrive-io-search-games
  slug: chessdrive-io-search-games
  url: https://artifacts.apis.io/chessdrive-io/skills/chessdrive-io-search-games.md
slug: chessdrive-io
tags:
- Company
- Chess
- Artificial Intelligence
- LLM
- Embeddings
- Game Analysis
- MCP
- Developer Tools
website: https://chessdrive.io/
---
