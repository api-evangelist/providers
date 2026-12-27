---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://third-party.lootrush.com
  baseurl_source: declared
  description: The Connect API from Loot Rush Games — 1 operation(s) for connect.
  name: Loot Rush Games Connect API
  slug: loot-rush-games-connect-api
- baseURL: https://third-party.lootrush.com
  baseurl_source: declared
  description: The History API from Loot Rush Games — 1 operation(s) for history.
  name: Loot Rush Games History API
  slug: loot-rush-games-history-api
- baseURL: https://third-party.lootrush.com
  baseurl_source: declared
  description: The MCP API from Loot Rush Games — 1 operation(s) for mcp.
  name: Loot Rush Games MCP API
  slug: loot-rush-games-mcp-api
- baseURL: https://third-party.lootrush.com
  baseurl_source: declared
  description: The Withdrawals API from Loot Rush Games — 2 operation(s) for withdrawals.
  name: Loot Rush Games Withdrawals API
  slug: loot-rush-games-withdrawals-api
artifact_total: 15
collections:
- collection_type: open
  name: LootRush Partner Connect API
  slug: open-loot-rush-games-connect-api
- collection_type: open
  name: LootRush Partner Connect History API
  slug: open-loot-rush-games-history-api
- collection_type: open
  name: LootRush Partner Connect MCP API
  slug: open-loot-rush-games-mcp-api
- collection_type: open
  name: LootRush Partner Connect Withdrawals API
  slug: open-loot-rush-games-withdrawals-api
common:
- group: other
  href: https://artifacts.apis.io/loot-rush-games/overlays/loot-rush-games-partner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/loot-rush-games-partner-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lootrush.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lootrush.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lootrush.com/api-reference/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lootrush.com/
- group: agent
  href: https://artifacts.apis.io/loot-rush-games/llms/loot-rush-games-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loot-rush-games-llms.txt
- group: agent
  href: https://artifacts.apis.io/loot-rush-games/mcp/loot-rush-games-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/loot-rush-games-mcp.yml
- group: auth
  href: https://artifacts.apis.io/loot-rush-games/authentication/loot-rush-games-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loot-rush-games-authentication.yml
- group: design
  href: https://artifacts.apis.io/loot-rush-games/errors/loot-rush-games-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loot-rush-games-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loot-rush-games/conventions/loot-rush-games-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loot-rush-games-conventions.yml
- group: design
  href: https://artifacts.apis.io/loot-rush-games/conformance/loot-rush-games-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loot-rush-games-conformance.yml
- group: design
  href: https://artifacts.apis.io/loot-rush-games/lifecycle/loot-rush-games-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/loot-rush-games-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lootrush.com/
- group: design
  href: https://artifacts.apis.io/loot-rush-games/data-model/loot-rush-games-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loot-rush-games-data-model.yml
- group: agent
  href: https://artifacts.apis.io/loot-rush-games/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/loot-rush-games/security/loot-rush-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loot-rush-games-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: mailto:support@lootrush.com
- group: company
  title: ''
  type: Website
  url: https://www.lootrush.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smelthq
created: '2026-07-17'
description: LootRush (Loot Rush Games) is a San Francisco company, backed by a16z, Paradigm and Y Combinator, that operates a crypto-native "global operating account" — wallets, cards, cryptocurrency withdrawals and transaction history for gamers and marketplaces. It began as a Steam-like platform for blockchain games with NFT rentals and has grown into a consumer crypto account and card product. For developers, LootRush publishes a Partner API (OpenAPI 3.1) exposing Withdraw, History and Connect (OAuth-style, consent-based user data) APIs, plus an official hosted, read-only Model Context Protocol (MCP) server that gives AI assistants scoped access to a user's own balances, cards, card transactions and account history.
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lootrush.com over HTTP; 5 tools listed.
  name: Loot Rush Games MCP Server
  slug: lootrush
modified: '2026-07-20'
name: Loot Rush Games
nav: Providers
network: true
overview: 'Loot Rush Games publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Connect API, History API, MCP API, and 1 more. Tagged areas include Company, Cryptocurrency, Blockchain, Gaming, and Fintech.


  The Loot Rush Games catalog on APIs.io includes 1 Spectral governance ruleset.


  Loot Rush Games'' developer surface includes documentation, API reference, getting-started guide, authentication, support, and 14 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Loot Rush Games API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: loot-rush-games-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.35
  coverage:
    artifact_dirs: 19
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 55.2
    discoverability: 71.7
    operational_transparency: 11.9
  previous_composite: 34.3
  provenance:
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
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/loot-rush-games/loot-rush-games-2026-07-25T225531.png
security:
- kind: authentication
  name: Loot Rush Games Authentication
  slug: loot-rush-games-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Loot Rush Games Domain Security
  slug: loot-rush-games-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Create and track a LootRush crypto withdrawal
  slug: loot-rush-games-create-and-track-withdrawal
  url: https://artifacts.apis.io/loot-rush-games/skills/loot-rush-games-create-and-track-withdrawal.md
- name: Query LootRush user transaction history
  slug: loot-rush-games-query-user-history
  url: https://artifacts.apis.io/loot-rush-games/skills/loot-rush-games-query-user-history.md
- name: Read a LootRush account read-only via MCP
  slug: loot-rush-games-read-account-via-mcp
  url: https://artifacts.apis.io/loot-rush-games/skills/loot-rush-games-read-account-via-mcp.md
slug: loot-rush-games
tags:
- Company
- Cryptocurrency
- Blockchain
- Gaming
- Fintech
- Wallets
- Cards
- Payments
- Withdrawals
- MCP
website: https://www.lootrush.com/
---
