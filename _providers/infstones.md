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
    agentic_access: false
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
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.infstones.com/bsc/mainnet
  baseurl_source: declared
  description: The Bnb Chain API from InfStones — 1 operation(s) for bnb chain.
  name: InfStones Bnb Chain API
  slug: infstones-bnb-chain-api
artifact_total: 7
collections:
- collection_type: open
  name: bnb-chain Bnb Chain API
  slug: open-infstones-bnb-chain-api
common:
- group: other
  href: https://artifacts.apis.io/infstones/overlays/infstones-bnb-chain-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infstones-bnb-chain-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://infstones.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.infstones.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infstones.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.infstones.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.infstones.com/reference/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://app.infstones.com
- group: operate
  title: ''
  type: Support
  url: https://infstones.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://infstones.com/blog/all
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infstones.com/terms/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infstones.com/terms/privacy-notice
- group: agent
  href: https://artifacts.apis.io/infstones/llms/infstones-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infstones-llms.txt
- group: auth
  href: https://artifacts.apis.io/infstones/authentication/infstones-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infstones-authentication.yml
- group: design
  href: https://artifacts.apis.io/infstones/conventions/infstones-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infstones-conventions.yml
- group: design
  href: https://artifacts.apis.io/infstones/errors/infstones-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infstones-problem-types.yml
- group: start
  href: https://artifacts.apis.io/infstones/sandbox/infstones-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/infstones-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/infstones/mcp/infstones-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/infstones-mcp.yml
- group: agent
  href: https://artifacts.apis.io/infstones/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/infstones/conformance/infstones-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infstones-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://infstones.com/security
- group: auth
  href: https://artifacts.apis.io/infstones/security/infstones-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/infstones-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://infstones.com/bug-bounty-program
- group: auth
  href: https://artifacts.apis.io/infstones/security/infstones-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infstones-domain-security.yml
- group: other
  href: https://artifacts.apis.io/infstones/compliance/infstones-compliance.yml
  title: ''
  type: Attestations
  url: compliance/infstones-compliance.yml
created: '2026-07-17'
description: InfStones is an enterprise-grade blockchain infrastructure platform providing node deployment and management, non-custodial staking, and reliable RPC/JSON-RPC API access across 50+ blockchains including Ethereum, BNB Chain, Cosmos, Solana, Cardano, Tezos, TRON, and ZetaChain. Developers connect to hosted full and archive nodes over standard EVM JSON-RPC, Tendermint, and Cosmos gRPC-REST endpoints authenticated by a per-project API key, deploy dedicated validator and staking nodes, and query on-chain data through a single unified developer console. The platform holds SOC 2 Type I and Type II attestation and serves major exchanges, protocols, and institutional clients globally. Backed by Qiming Venture Partners and SoftBank Vision Fund.
image: https://infstones.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: InfStones
nav: Providers
network: true
overview: 'InfStones publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Bnb Chain API. Tagged areas include Company, Blockchain, Node Infrastructure, Staking, and Web3.


  The InfStones catalog on APIs.io includes 1 Spectral governance ruleset.


  InfStones'' developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, authentication, and 17 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: InfStones API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: infstones-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.47
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 55.3
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 45.5
  provenance:
    conformance: first-party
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
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/infstones/infstones-2026-07-25T222427.png
security:
- kind: authentication
  name: InfStones Authentication
  slug: infstones-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: InfStones Domain Security
  slug: infstones-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: InfStones Vulnerability Disclosure
  slug: infstones-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 1
skills:
- name: Query an EVM chain via InfStones RPC
  slug: infstones-query-evm-chain
  url: https://artifacts.apis.io/infstones/skills/infstones-query-evm-chain.md
slug: infstones
tags:
- Company
- Blockchain
- Node Infrastructure
- Staking
- Web3
- JSON-RPC
- RPC
- Ethereum
- BNB Chain
- Cosmos
- Cryptocurrency
website: https://infstones.com
---
