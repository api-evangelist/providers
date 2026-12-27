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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Hyperbeat Agentic Access
  operation_count: 6
  slug: hyperbeat-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.p2p.org
  baseurl_source: declared
  description: The Hyperliquid API from Hyperbeat — 6 operation(s) for hyperliquid.
  name: Hyperbeat Hyperliquid API
  slug: hyperbeat-hyperliquid-api
artifact_total: 9
collections:
- collection_type: open
  name: Hyperbeat Staking Hyperliquid API
  slug: open-hyperbeat-hyperliquid-api
common:
- group: other
  href: https://artifacts.apis.io/hyperbeat/overlays/hyperbeat-staking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hyperbeat-staking-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hyperbeat.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hyperbeat.org
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hyperbeat.org/hyperbeat-staking/staking-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hyperbeat.org/hyperbeat-staking/staking-api/getting-started
- group: company
  title: ''
  type: Blog
  url: https://hyperbeat.org/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/0xhyperbeat
- group: start
  title: ''
  type: SignUp
  url: https://app.hyperbeat.org
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hyperbeat.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hyperbeat.org/privacy
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/hyperbeat
- group: auth
  href: https://artifacts.apis.io/hyperbeat/authentication/hyperbeat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hyperbeat-authentication.yml
- group: agent
  href: https://artifacts.apis.io/hyperbeat/mcp/hyperbeat-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hyperbeat-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hyperbeat/llms/hyperbeat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyperbeat-llms.txt
- group: agent
  href: https://artifacts.apis.io/hyperbeat/well-known/hyperbeat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hyperbeat-well-known.yml
- group: design
  href: https://artifacts.apis.io/hyperbeat/errors/hyperbeat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hyperbeat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hyperbeat/conventions/hyperbeat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hyperbeat-conventions.yml
- group: design
  href: https://artifacts.apis.io/hyperbeat/conformance/hyperbeat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyperbeat-conformance.yml
- group: design
  href: https://artifacts.apis.io/hyperbeat/lifecycle/hyperbeat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hyperbeat-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/hyperbeat/sandbox/hyperbeat-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hyperbeat-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hyperbeat/data-model/hyperbeat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hyperbeat-data-model.yml
- group: agent
  href: https://artifacts.apis.io/hyperbeat/agentic-access/hyperbeat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hyperbeat-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/hyperbeat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/hyperbeat/security/hyperbeat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperbeat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hyperbeat.org/
- group: commercial
  href: https://artifacts.apis.io/hyperbeat/terms/hyperbeat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hyperbeat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hyperbeat/privacy/hyperbeat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hyperbeat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hyperbeat/eligibility/hyperbeat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hyperbeat-eligibility.yml
created: '2026-07-17'
description: 'Hyperbeat is a "Liquid Banking" DeFi platform on Hyperliquid''s HyperEVM, backed by Electric Capital. It combines a self-custodial smart wallet with saving, spending, trading, and yield in one account: multi-chain deposits (BTC/ETH/SOL), up to 40x leveraged trading, up to ~8% APY on idle balances, a crypto-collateralized credit card, and Chat & Pay. Its product suite spans Hyperbeat Pay and the USD+ stablecoin, beHYPE liquid staking, Hyperbeat Earn vaults, delta-neutral tokens (dnHYPE/dnBTC/dnETH), Morphobeat money markets, MasterSwap DEX aggregation, and the Beatpot no-loss prize protocol. For developers and institutions it exposes a Staking API (powered by P2P.org) for programmatic HYPE staking, Builder Codes for beHYPE integration and revenue share, and a public Hyperliquid RPC node.'
image: https://docs.hyperbeat.org/~gitbook/image?url=https%3A%2F%2F3374536696-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Forganizations%252Fc5pQo8TWkfT3vxsBpjEs%252Fsites%252Fsite_8DCfQ%252Ficon%252F5NvaQNePJxJqfblCFSeI%252FMono-white.png%3Falt%3Dmedia%26token%3D8f675090-98b9-4515-bc9c-ac73d9ea4499&width=256&height=256&sign=717a6d7a&sv=2
layout: provider
modified: '2026-07-19'
name: Hyperbeat
nav: Providers
network: true
overview: 'Hyperbeat publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Hyperliquid API. Tagged areas include Company, DeFi, Staking, Liquid Staking, and Hyperliquid.


  The Hyperbeat catalog on APIs.io includes 1 Spectral governance ruleset.


  Hyperbeat''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, support, authentication, and 21 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Hyperbeat API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: hyperbeat-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.35
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 54.0
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hyperbeat/hyperbeat-2026-07-25T221845.png
security:
- kind: authentication
  name: Hyperbeat Authentication
  slug: hyperbeat-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hyperbeat Domain Security
  slug: hyperbeat-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Stake HYPE via Hyperbeat
  slug: hyperbeat-stake-hype
  url: https://artifacts.apis.io/hyperbeat/skills/hyperbeat-stake-hype.md
- name: Read Hyperbeat staking position
  slug: hyperbeat-staking-info
  url: https://artifacts.apis.io/hyperbeat/skills/hyperbeat-staking-info.md
- name: Unstake HYPE via Hyperbeat
  slug: hyperbeat-unstake-hype
  url: https://artifacts.apis.io/hyperbeat/skills/hyperbeat-unstake-hype.md
slug: hyperbeat
tags:
- Company
- DeFi
- Staking
- Liquid Staking
- Hyperliquid
- HyperEVM
- Blockchain
- Web3
- Cryptocurrency
- Yield
website: https://www.hyperbeat.org/
---
