---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://wealthville.net/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Scores API from WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) — 2 operation(s) for scores.
  name: WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) Scores API
  slug: wealthville-defi-liquidity-pool-scores-api-solana-evm-scores-api
- baseURL: https://wealthville.net/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Signals API from WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) — 2 operation(s) for signals.
  name: WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) Signals API
  slug: wealthville-defi-liquidity-pool-scores-api-solana-evm-signals-api
- baseURL: https://wealthville.net/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Track Record API from WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) — 1 operation(s) for track record.
  name: WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) Track Record API
  slug: wealthville-defi-liquidity-pool-scores-api-solana-evm-track-record-api
artifact_total: 16
collections:
- collection_type: open
  name: Wealthville Public Data Scores API
  slug: open-wealthville-defi-liquidity-pool-scores-api-solana-evm-scores-api
- collection_type: open
  name: Wealthville Public Data Signals API
  slug: open-wealthville-defi-liquidity-pool-scores-api-solana-evm-signals-api
- collection_type: open
  name: Wealthville Public Data Track Record API
  slug: open-wealthville-defi-liquidity-pool-scores-api-solana-evm-track-record-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.wealthville.net/
- group: other
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/overlays/wealthville-defi-liquidity-pool-scores-api-solana-evm-public-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wealthville-defi-liquidity-pool-scores-api-solana-evm-public-data-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/security/wealthville-defi-liquidity-pool-scores-api-solana-evm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wealthville-defi-liquidity-pool-scores-api-solana-evm-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://wealthville.net/security
- group: auth
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/security/wealthville-defi-liquidity-pool-scores-api-solana-evm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wealthville-defi-liquidity-pool-scores-api-solana-evm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/authentication/wealthville-defi-liquidity-pool-scores-api-solana-evm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wealthville-defi-liquidity-pool-scores-api-solana-evm-authentication.yml
- group: agent
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/mcp/wealthville-defi-liquidity-pool-scores-api-solana-evm-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wealthville-defi-liquidity-pool-scores-api-solana-evm-mcp.yml
- group: build
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/mcp/wealthville-defi-liquidity-pool-scores-api-solana-evm-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/wealthville-defi-liquidity-pool-scores-api-solana-evm-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/packages/wealthville-defi-liquidity-pool-scores-api-solana-evm-packages.yml
  title: ''
  type: Packages
  url: packages/wealthville-defi-liquidity-pool-scores-api-solana-evm-packages.yml
- group: build
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/packages/wealthville-defi-liquidity-pool-scores-api-solana-evm-packages.yml
  title: ''
  type: SDKs
  url: packages/wealthville-defi-liquidity-pool-scores-api-solana-evm-packages.yml
- group: agent
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/llms/wealthville-defi-liquidity-pool-scores-api-solana-evm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wealthville-defi-liquidity-pool-scores-api-solana-evm-llms.txt
- group: agent
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/well-known/wealthville-defi-liquidity-pool-scores-api-solana-evm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wealthville-defi-liquidity-pool-scores-api-solana-evm-well-known.yml
- group: design
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/conventions/wealthville-defi-liquidity-pool-scores-api-solana-evm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wealthville-defi-liquidity-pool-scores-api-solana-evm-conventions.yml
- group: design
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/conventions/wealthville-defi-liquidity-pool-scores-api-solana-evm-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wealthville-defi-liquidity-pool-scores-api-solana-evm-conventions.yml
- group: operate
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/rate-limits/wealthville-defi-liquidity-pool-scores-api-solana-evm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wealthville-defi-liquidity-pool-scores-api-solana-evm-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/errors/wealthville-defi-liquidity-pool-scores-api-solana-evm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wealthville-defi-liquidity-pool-scores-api-solana-evm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/lifecycle/wealthville-defi-liquidity-pool-scores-api-solana-evm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wealthville-defi-liquidity-pool-scores-api-solana-evm-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/conformance/wealthville-defi-liquidity-pool-scores-api-solana-evm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wealthville-defi-liquidity-pool-scores-api-solana-evm-conformance.yml
- group: design
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/data-model/wealthville-defi-liquidity-pool-scores-api-solana-evm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wealthville-defi-liquidity-pool-scores-api-solana-evm-data-model.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wealthville.net/developers
- group: docs
  title: ''
  type: APIReference
  url: https://wealthville.net/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amitesh-m/wealthville-integrations
- group: operate
  title: ''
  type: Support
  url: https://wealthville.net/contact
- group: company
  title: ''
  type: Blog
  url: https://blog.wealthville.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://wealthville.net/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wealthville.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wealthville.net/privacy
- group: commercial
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/terms/wealthville-defi-liquidity-pool-scores-api-solana-evm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wealthville-defi-liquidity-pool-scores-api-solana-evm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/privacy/wealthville-defi-liquidity-pool-scores-api-solana-evm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wealthville-defi-liquidity-pool-scores-api-solana-evm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/eligibility/wealthville-defi-liquidity-pool-scores-api-solana-evm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wealthville-defi-liquidity-pool-scores-api-solana-evm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/ai-preferences/wealthville-defi-liquidity-pool-scores-api-solana-evm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wealthville-defi-liquidity-pool-scores-api-solana-evm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/data-license/wealthville-defi-liquidity-pool-scores-api-solana-evm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wealthville-defi-liquidity-pool-scores-api-solana-evm-data-license.yml
created: '2026-07-27'
description: WealthVille provides a public, keyless REST API and agent-native surfaces for DeFi liquidity-pool scoring and signals across Solana and EVM chains. It exposes a composite Wealthville Score (0-100) with Enter/Hold/Exit verdicts, per-protocol confidence, Solana sub-scores (Risk, Scout, Farmer), an outcome-labeled track record, and a signals feed. Coverage includes Solana (Meteora, Orca, Raydium) and EVM chains (Ethereum, Arbitrum, Base, Optimism, Polygon, BNB Chain). The API is anonymous by default at 60 requests/min per IP, CORS-open, and read-only — every published operation is a GET. Alongside the REST contract WealthVille publishes an OpenAPI 3.0.3 document at the API host root, an llms.txt, a hosted Streamable-HTTP MCP server with four ungated tools, and a first-party MIT-licensed connector family (MCP server, ElizaOS plugin, Solana Agent Kit plugin, MCPB bundle, Gemini extension) plus its own Agent Skill.
examples:
- key_count: 3
  name: WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) Scores Top
  slug: wealthville-defi-liquidity-pool-scores-api-solana-evm-scores-top
- key_count: 4
  name: WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) Signals Feed
  slug: wealthville-defi-liquidity-pool-scores-api-solana-evm-signals-feed
- key_count: 7
  name: WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) Track Record
  slug: wealthville-defi-liquidity-pool-scores-api-solana-evm-track-record
image: https://raw.githubusercontent.com/amitesh-m/wealthville-integrations/main/assets/logo.png
layout: provider
mcp_servers:
- description: Solana + EVM liquidity-pool scores - Enter/Hold/Exit verdicts and a 0-100 Wealthville Score.
  name: WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) MCP Server
  slug: wealthville
modified: '2026-08-09'
name: WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM)
nav: Providers
network: true
overview: 'WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Scores API, Signals API, and Track Record API. Tagged areas include DeFi, Liquidity Pools, Blockchain Analytics, Solana, and EVM.


  The WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) catalog on APIs.io includes 1 Spectral governance ruleset.


  WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM)''s developer surface includes authentication, API reference, support, engineering blog, pricing, and 28 more developer resources.'
random_paper: 35
rate_limits:
- limit_count: 2
  name: WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) Rate Limits
  slug: wealthville-defi-liquidity-pool-scores-api-solana-evm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: wealthville-defi-liquidity-pool-scores-api-solana-evm-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 49.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.3
  coverage:
    artifact_dirs: 33
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 62.2
    developer_ergonomics: 58.1
    discoverability: 81.7
    operational_transparency: 33.3
  previous_composite: 52.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/wealthville-defi-liquidity-pool-scores-api-solana-evm/wealthville-defi-liquidity-pool-scores-api-solana-evm-2026-08-17T082848.png
security:
- kind: authentication
  name: WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) Authentication
  slug: wealthville-defi-liquidity-pool-scores-api-solana-evm-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) Domain Security
  slug: wealthville-defi-liquidity-pool-scores-api-solana-evm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WealthVille — DeFi Liquidity Pool Scores API (Solana & EVM) Vulnerability Disclosure
  slug: wealthville-defi-liquidity-pool-scores-api-solana-evm-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: wealthville
  slug: wealthville-defi-liquidity-pool-scores-api-solana-evm-pool-scoring
  url: https://artifacts.apis.io/wealthville-defi-liquidity-pool-scores-api-solana-evm/skills/wealthville-defi-liquidity-pool-scores-api-solana-evm-pool-scoring.md
slug: wealthville-defi-liquidity-pool-scores-api-solana-evm
tags:
- DeFi
- Liquidity Pools
- Blockchain Analytics
- Solana
- EVM
- Ethereum
- Yield Farming
- Risk Scoring
- MCP
- AI Agents
- Financial Data
website: https://www.wealthville.net/
---
