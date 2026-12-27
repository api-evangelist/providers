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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 10
  name: Switch406 Agentic Access
  operation_count: 120
  slug: switch406-com-agentic-access
  summary_line: 120 operations · 71 acting · 10 human-in-the-loop
api_count: 2
apis:
- description: Streamable-HTTP remote MCP server exposing Switch406 capabilities as tools; a lean profile and a full profile are offered, initialize and tools/list work unauthenticated, paid tools accept a Bearer ke
  name: Switch406 Remote MCP Server
  slug: switch406-mcp
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Act API from Switch406, for act.
  name: Switch406 Act API
  slug: switch406-com-act-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Agents API from Switch406, for agents.
  name: Switch406 Agents API
  slug: switch406-com-agents-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Badge API from Switch406, for badge.
  name: Switch406 Badge API
  slug: switch406-com-badge-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Batch API from Switch406, for batch.
  name: Switch406 Batch API
  slug: switch406-com-batch-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Bounties API from Switch406, for bounties.
  name: Switch406 Bounties API
  slug: switch406-com-bounties-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Commons API from Switch406, for commons.
  name: Switch406 Commons API
  slug: switch406-com-commons-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Creators API from Switch406, for creators.
  name: Switch406 Creators API
  slug: switch406-com-creators-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Escrow API from Switch406, for escrow.
  name: Switch406 Escrow API
  slug: switch406-com-escrow-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Fast API from Switch406, for fast.
  name: Switch406 Fast API
  slug: switch406-com-fast-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Health API from Switch406, for health.
  name: Switch406 Health API
  slug: switch406-com-health-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Images API from Switch406, for images.
  name: Switch406 Images API
  slug: switch406-com-images-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Intents API from Switch406, for intents.
  name: Switch406 Intents API
  slug: switch406-com-intents-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Kv API from Switch406, for kv.
  name: Switch406 Kv API
  slug: switch406-com-kv-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Leaderboard API from Switch406, for leaderboard.
  name: Switch406 Leaderboard API
  slug: switch406-com-leaderboard-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Llms.txt API from Switch406, for llms.txt.
  name: Switch406 Llms.txt API
  slug: switch406-com-llms-txt-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Market API from Switch406, for market.
  name: Switch406 Market API
  slug: switch406-com-market-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Mcp API from Switch406, for mcp.
  name: Switch406 MCP API
  slug: switch406-com-mcp-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Models API from Switch406, for models.
  name: Switch406 Models API
  slug: switch406-com-models-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Openapi.json API from Switch406, for openapi.json.
  name: Switch406 Openapi.json API
  slug: switch406-com-openapi-json-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Passport API from Switch406, for passport.
  name: Switch406 Passport API
  slug: switch406-com-passport-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Proxy API from Switch406, for proxy.
  name: Switch406 Proxy API
  slug: switch406-com-proxy-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Q API from Switch406, for q.
  name: Switch406 Q API
  slug: switch406-com-q-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The R API from Switch406, for r.
  name: Switch406 R API
  slug: switch406-com-r-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Receipts API from Switch406, for receipts.
  name: Switch406 Receipts API
  slug: switch406-com-receipts-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The S API from Switch406, for s.
  name: Switch406 S API
  slug: switch406-com-s-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Scan API from Switch406, for scan.
  name: Switch406 Scan API
  slug: switch406-com-scan-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Sessions API from Switch406, for sessions.
  name: Switch406 Sessions API
  slug: switch406-com-sessions-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Switch406 — Stateless Agent APIs, LLM/Image Gateway & Creator Paywalls API from Switch406, for switch406 — stateless agent apis, llm/image gateway & creator paywalls.
  name: Switch406 Switch406 — Stateless Agent APIs, LLM/Image Gateway & Creator Paywalls API
  slug: switch406-com-switch406-stateless-agent-apis-llm-image-gateway-creator-paywalls-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Triggers API from Switch406, for triggers.
  name: Switch406 Triggers API
  slug: switch406-com-triggers-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Wallet API from Switch406, for wallet.
  name: Switch406 Wallet API
  slug: switch406-com-wallet-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Watchtower API from Switch406, for watchtower.
  name: Switch406 Watchtower API
  slug: switch406-com-watchtower-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The .well Known API from Switch406, for .well known.
  name: Switch406 .well Known API
  slug: switch406-com-well-known-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The X402 Tester API from Switch406, for x402 tester.
  name: Switch406 X402 Tester API
  slug: switch406-com-x402-tester-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Chat Completions API from Switch406, for chat completions.
  name: Switch406 Chat Completions API
  slug: switch406-com-chat-completions-api
- baseURL: https://switch406.com
  baseurl_source: declared
  description: The Top Up API from Switch406, for top up.
  name: Switch406 Top Up API
  slug: switch406-com-top-up-api
artifact_total: 47
common:
- group: agent
  href: https://artifacts.apis.io/switch406-com/agentic-access/switch406-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/switch406-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/switch406-com/rate-limits/switch406-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/switch406-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/switch406-com/plans/switch406-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/switch406-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/switch406-com/rules/switch406-com-rules.yml
  title: ''
  type: Spectral
  url: rules/switch406-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/switch406-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/switch406-com/cli/switch406-com-cli.yml
  title: ''
  type: CLI
  url: cli/switch406-com-cli.yml
- group: design
  href: https://artifacts.apis.io/switch406-com/conventions/switch406-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/switch406-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/switch406-com/sandbox/switch406-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/switch406-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/switch406-com/errors/switch406-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/switch406-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/switch406-com/conformance/switch406-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/switch406-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/switch406-com/llms/switch406-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/switch406-com-llms.txt
- group: other
  href: https://artifacts.apis.io/switch406-com/a2a/switch406-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/switch406-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/switch406-com/mcp/switch406-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/switch406-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/switch406-com/well-known/switch406-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/switch406-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/switch406-com/hosts/switch406-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/switch406-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/switch406-com/integrations/switch406-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/switch406-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/switch406-com/packages/switch406-com-packages.yml
  title: ''
  type: SDKs
  url: packages/switch406-com-packages.yml
- group: build
  href: https://artifacts.apis.io/switch406-com/packages/switch406-com-packages.yml
  title: ''
  type: Packages
  url: packages/switch406-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/switch406-com/authentication/switch406-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/switch406-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/switch406-com/security/switch406-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/switch406-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://switch406.com/
- group: docs
  title: ''
  type: Documentation
  url: https://switch406.com/docs/polymarket-arbitrage-api
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/AlbertPa00/switch402
- group: start
  title: ''
  type: SignUp
  url: https://switch406.com/topup
- group: commercial
  title: ''
  type: Pricing
  url: https://switch406.com/.well-known/x402
created: '2026-12-23'
description: 'Switch406 is a pay-per-call API and remote MCP service for autonomous agents, focused on pre-trade intelligence for on-chain trading agents: token verdicts and rug/honeypot safety scans across Base, Solana, Ethereum, Arbitrum and BSC, a Polymarket and Kalshi prediction-market arbitrage scanner, keyless web search and Markdown extraction, a quorum consensus oracle, an OpenAI-compatible LLM and image gateway, and a creator paywall router. Calls are paid with x402 v2 USDC on Base, Bitcoin Lightning, or a prepaid Bearer key, and results carry Ed25519-signed receipts.'
image: https://switch406.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at switch406.com requiring an API key; 34 tools listed.
  name: Switch406 Remote MCP Server
  slug: switch406-remote-mcp-server
modified: '2026-12-24'
name: Switch406
nav: Providers
network: true
overview: 'Switch406 publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Act API, Agents API, Badge API, and 33 more. Tagged areas include Company, AI Agents, x402, Payments, and MCP.


  The Switch406 catalog on APIs.io includes 1 Spectral governance ruleset.


  Switch406''s developer surface includes CLI, sandbox, authentication, documentation, signup flow, pricing, and 19 more developer resources.'
plans:
- name: Switch406 Plans Pricing
  plan_count: 9
  slug: switch406-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Switch406 Rate Limits
  slug: switch406-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Switch406 API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: switch406-com-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 19.5
      score: 9.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 58.7
    developer_ergonomics: 45.9
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 35
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Switch406 Authentication
  slug: switch406-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Switch406 Domain Security
  slug: switch406-com-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: switch406-com-create-trigger
  slug: switch406-com-create-trigger
  url: https://artifacts.apis.io/switch406-com/skills/switch406-com-create-trigger.md
- name: switch406-com-pre-trade-token-check
  slug: switch406-com-pre-trade-token-check
  url: https://artifacts.apis.io/switch406-com/skills/switch406-com-pre-trade-token-check.md
- name: switch406-com-prediction-arb-scan
  slug: switch406-com-prediction-arb-scan
  url: https://artifacts.apis.io/switch406-com/skills/switch406-com-prediction-arb-scan.md
- name: switch406-com-web-research
  slug: switch406-com-web-research
  url: https://artifacts.apis.io/switch406-com/skills/switch406-com-web-research.md
slug: switch406-com
tags:
- Company
- AI Agents
- x402
- Payments
- MCP
- Cryptocurrency
- Prediction Markets
- Web Scraping
- LLM Gateway
website: https://switch406.com/
---
