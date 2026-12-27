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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.re.xyz
  baseurl_source: declared
  conformant_ops: 2
  description: Health, APY, NAV, and price series
  name: Re General API
  slug: re-general-api
- baseURL: https://api.re.xyz
  baseurl_source: declared
  conformant_ops: 0
  description: Re Points leaderboard and opportunities
  name: Re Points API
  slug: re-points-api
- baseURL: https://api.re.xyz
  baseurl_source: declared
  conformant_ops: 1
  description: Token supply metrics
  name: Re Supply API
  slug: re-supply-api
- baseURL: https://api.re.xyz
  baseurl_source: declared
  conformant_ops: 1
  description: Total value locked and capital metrics
  name: Re TVL API
  slug: re-tvl-api
- baseURL: https://api.re.xyz
  baseurl_source: declared
  description: Per-wallet balances and points
  name: Re Wallet API
  slug: re-wallet-api
artifact_total: 16
collections:
- collection_type: open
  name: Re Protocol General API
  slug: open-re-general-api
- collection_type: open
  name: Re Protocol General Points API
  slug: open-re-points-api
- collection_type: open
  name: Re Protocol General Supply API
  slug: open-re-supply-api
- collection_type: open
  name: Re Protocol General TVL API
  slug: open-re-tvl-api
- collection_type: open
  name: Re Protocol General Wallet API
  slug: open-re-wallet-api
common:
- group: company
  title: ''
  type: Blog
  url: https://re.xyz/insights
- group: company
  title: ''
  type: BlogRSS
  url: https://re.xyz/insights/rss.xml
- group: company
  title: ''
  type: Website
  url: https://re.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.re.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.re.xyz
- group: docs
  title: ''
  type: APIReference
  url: https://docs.re.xyz/products/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.re.xyz/getting-started-with-re/readme.md
- group: auth
  href: https://artifacts.apis.io/re/authentication/re-authentication.yml
  title: ''
  type: Authentication
  url: authentication/re-authentication.yml
- group: agent
  href: https://artifacts.apis.io/re/mcp/re-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/re-mcp.yml
- group: agent
  href: https://artifacts.apis.io/re/llms/re-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/re-llms.txt
- group: agent
  href: https://artifacts.apis.io/re/well-known/re-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/re-well-known.yml
- group: auth
  href: https://artifacts.apis.io/re/security/re-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/re-domain-security.yml
- group: design
  href: https://artifacts.apis.io/re/conventions/re-conventions.yml
  title: ''
  type: Conventions
  url: conventions/re-conventions.yml
- group: design
  href: https://artifacts.apis.io/re/errors/re-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/re-problem-types.yml
- group: design
  href: https://artifacts.apis.io/re/data-model/re-data-model.yml
  title: ''
  type: DataModel
  url: data-model/re-data-model.yml
- group: design
  href: https://artifacts.apis.io/re/conformance/re-conformance.yml
  title: ''
  type: Conformance
  url: conformance/re-conformance.yml
- group: design
  href: https://artifacts.apis.io/re/lifecycle/re-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/re-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/re/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/reprotocol
- group: commercial
  title: ''
  type: TermsOfService
  url: https://re.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://re.xyz/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.re.xyz
- group: company
  title: ''
  type: Twitter
  url: https://x.com/re
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/reprotocol
- group: other
  title: ''
  type: Telegram
  url: https://t.me/re_protocol
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/re-protocol
- group: commercial
  href: https://artifacts.apis.io/re/terms/re-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/re-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/re/privacy/re-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/re-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/re/eligibility/re-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/re-eligibility.yml
created: '2026-07-17'
description: Re (Re Protocol) is an onchain reinsurance platform that channels stablecoin capital into fully collateralized, regulated reinsurance contracts. It issues two yield-bearing tokens — reUSD, the senior tranche, and reUSDe, the mezzanine tranche — backed by real reinsurance premiums from a diversified book (homeowners, commercial and personal auto, small business, and workers compensation). Re describes itself as "the internet capital market for insurance risk," giving onchain participants access to the ~$800B global reinsurance market with onchain attestations, audits, and a transparent loss waterfall. Re operates a public, read-only HTTP API (https://api.re.xyz) serving APY/NAV, price history, token supply, protocol TVL, the Re Points leaderboard, and per-wallet data, plus a hosted MCP server that exposes the same data to AI agents. Backed by Electric Capital.
image: https://re.xyz/favicon.ico
layout: provider
mcp_servers:
- description: Official hosted Re Protocol MCP server. Exposes all data served by the public Re Protocol API (https://api.re.xyz) as MCP tools. Installable in Claude Code, Gemini CLI, Codex CLI, Cursor, VS Code, and
  name: Re MCP Server
  slug: re-protocol
modified: '2026-10-06'
name: Re
nav: Providers
network: true
overview: 'Re publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including General API, Points API, Supply API, and 2 more. Tagged areas include Company, Fintech, Reinsurance, Insurance, and DeFi.


  The Re catalog on APIs.io includes 1 Spectral governance ruleset.


  Re''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, support, signup flow, and 22 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Re API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: re-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 16.6
      score: 18.8
      weight: 0.15
    base: 41.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.94
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 51.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 41.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/re/re-2026-09-02T152938.png
security:
- kind: authentication
  name: Re Authentication
  slug: re-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Re Domain Security
  slug: re-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Check Re Protocol yields and TVL
  slug: re-check-yields-and-tvl
  url: https://artifacts.apis.io/re/skills/re-check-yields-and-tvl.md
- name: Look up a wallet's Re holdings and points
  slug: re-wallet-holdings-and-points
  url: https://artifacts.apis.io/re/skills/re-wallet-holdings-and-points.md
slug: re
tags:
- Company
- Fintech
- Reinsurance
- Insurance
- DeFi
- Blockchain
- Real World Assets
- Stablecoins
- Yield
- Onchain
website: https://re.xyz/
---
