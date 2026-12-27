---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Board''s storefront agent-commerce API, provided natively by Shopify via the Universal Commerce Protocol (UCP 2026-04-08). Exposes an MCP endpoint for AI agents to search the catalog, build carts, and '
  name: Board Agent Commerce (UCP)
  slug: board-agent-commerce-ucp
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://board.fun
- group: agent
  href: https://artifacts.apis.io/board/mcp/board-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/board-mcp.yml
- group: agent
  href: https://artifacts.apis.io/board/well-known/board-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/board-well-known.yml
- group: agent
  href: https://artifacts.apis.io/board/llms/board-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/board-llms.txt
- group: auth
  href: https://artifacts.apis.io/board/authentication/board-authentication.yml
  title: ''
  type: Authentication
  url: authentication/board-authentication.yml
- group: auth
  href: https://artifacts.apis.io/board/scopes/board-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/board-scopes.yml
- group: design
  href: https://artifacts.apis.io/board/conventions/board-conventions.yml
  title: ''
  type: Conventions
  url: conventions/board-conventions.yml
- group: design
  href: https://artifacts.apis.io/board/conformance/board-conformance.yml
  title: ''
  type: Conformance
  url: conformance/board-conformance.yml
- group: agent
  href: https://artifacts.apis.io/board/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/board/security/board-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/board-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://account.board.fun
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://board.fun/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://board.fun/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/board/terms/board-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/board-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/board/privacy/board-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/board-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/board/eligibility/board-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/board-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/board/ai-preferences/board-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/board-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/board/data-license/board-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/board-data-license.yml
created: '2026-07-17'
description: 'Board (board.fun) is a maker of turn-based strategy board games sold direct-to-consumer through a Shopify storefront - its debut title, Thrasos, is a game in which players compete as Greek gods for control of ancient Greece by blessing and cursing cities to build influence. Board was surfaced as a portfolio company of Union Square Ventures and added to the API Evangelist network. Although Board ships no bespoke developer API, its store exposes a full, live agent-commerce surface via Shopify''s Universal Commerce Protocol (UCP): a hosted MCP endpoint, OpenID Connect customer accounts, published /llms.txt and /agents.md agent instructions, and Shop Pay / card payment handlers - enabling AI shopping agents to discover, cart, and (with human approval) purchase products.'
image: https://board.fun/cdn/shop/files/flipbook_001.png
layout: provider
mcp_servers:
- description: Remote MCP server at board.fun; 5 tools listed.
  name: Board MCP Server
  slug: board-ucp-shopping
modified: '2026-07-18'
name: Board
nav: Providers
network: true
overview: 'Board is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Board Games, and Agentic Commerce.


  Board''s developer surface includes authentication and 17 more developer resources.'
random_paper: 0
scopes:
- name: Board Scopes
  scope_count: 4
  slug: board-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 21.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.19
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 24.2
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/board/board-2026-08-07T162656.png
security:
- kind: authentication
  name: Board Authentication
  slug: board-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Board Domain Security
  slug: board-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: board
tags:
- Company
- Commerce
- E-Commerce
- Board Games
- Agentic Commerce
- Universal Commerce Protocol
- Shopify
- MCP
website: https://board.fun
---
