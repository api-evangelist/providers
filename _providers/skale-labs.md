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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ethereum-compatible JSON-RPC 2.0 API served by SKALE Chains (per-chain RPC/WSS endpoints), plus SKALE Programmable Privacy methods (bite_getDecryptedTransactionData, bite_getCommitteesInfo).
  name: SKALE JSON-RPC API
  slug: skale-json-rpc-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/skale-labs/security/skale-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skale-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skale.space
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.skale.space
- group: docs
  title: ''
  type: Documentation
  url: https://docs.skale.space
- group: docs
  title: ''
  type: APIReference
  url: https://docs.skale.space/developers/resources/json-rpc-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.skale.space/developers/integrate-skale/connect-to-skale
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skalenetwork
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/skale
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.skale.space/developers/run-a-skale-chain/pricing-and-payments
- group: build
  title: ''
  type: SDKs
  url: https://raw.githubusercontent.com/api-evangelist/skale-labs/refs/heads/main/packages/skale-labs-packages.yml
- group: build
  title: ''
  type: Packages
  url: https://raw.githubusercontent.com/api-evangelist/skale-labs/refs/heads/main/packages/skale-labs-packages.yml
- group: build
  title: ''
  type: CLI
  url: https://raw.githubusercontent.com/api-evangelist/skale-labs/refs/heads/main/cli/skale-labs-cli.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://raw.githubusercontent.com/api-evangelist/skale-labs/refs/heads/main/mcp/skale-labs-mcp.yml
- group: agent
  title: ''
  type: AgentSkill
  url: https://raw.githubusercontent.com/api-evangelist/skale-labs/refs/heads/main/skills/_index.yml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://raw.githubusercontent.com/api-evangelist/skale-labs/refs/heads/main/llms/skale-labs-llms.txt
- group: start
  title: ''
  type: Sandbox
  url: https://raw.githubusercontent.com/api-evangelist/skale-labs/refs/heads/main/sandbox/skale-labs-sandbox.yml
- group: auth
  title: ''
  type: Authentication
  url: https://raw.githubusercontent.com/api-evangelist/skale-labs/refs/heads/main/authentication/skale-labs-authentication.yml
- group: design
  title: ''
  type: Conventions
  url: https://raw.githubusercontent.com/api-evangelist/skale-labs/refs/heads/main/conventions/skale-labs-conventions.yml
- group: design
  title: ''
  type: Conformance
  url: https://raw.githubusercontent.com/api-evangelist/skale-labs/refs/heads/main/conformance/skale-labs-conformance.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://raw.githubusercontent.com/api-evangelist/skale-labs/refs/heads/main/changelog/skale-labs-changelog.yml
- group: design
  title: ''
  type: Lifecycle
  url: https://raw.githubusercontent.com/api-evangelist/skale-labs/refs/heads/main/lifecycle/skale-labs-lifecycle.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/skalenetwork/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/skalenetwork/microsandbox-reef
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/skalenetwork/clawbits
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/skalenetwork/docs.skale.space
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/skalenetwork/agentpit-bench
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/skalenetwork/clawbits-openclaw-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/skalenetwork/pinata-skale-agent
created: '2026-07-17'
description: Skale Labs is the team behind SKALE, an Ethereum-compatible, zero-gas-fee blockchain network positioned as "the blockchain for a billion agents" with programmable privacy. SKALE runs application-specific L1 SKALE Chains on Base and Ethereum with instant finality and no user gas fees, and exposes an Ethereum JSON-RPC API plus first-party SDKs (BITE threshold-encryption, MPP machine payments), a SKALE CLI built for AI agents, a hosted documentation MCP server, and installable Agent Skills. It supports agentic commerce via the x402 payment protocol and ERC-8004 onchain identity, and native programmable privacy through threshold encryption (encrypted and conditional transactions, confidential tokens).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skale-labs.png
layout: provider
mcp_servers:
- description: ''
  name: Skale Labs MCP Server
  slug: skale-labs-mcp-yml
modified: '2026-07-21'
name: Skale Labs
nav: Providers
network: true
overview: 'Skale Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Web3, Smart Contracts, and Developer Tools.


  Skale Labs'' developer surface includes documentation, API reference, getting-started guide, support, pricing, CLI, sandbox, and 21 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    base: 19.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 18.6
  provenance:
    conformance: derived
    mcp: first-party
    skills: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skale-labs/skale-labs-2026-09-02T155705.png
security:
- kind: authentication
  name: Skale Labs Authentication
  slug: skale-labs-authentication
  summary_line: none/wallet-signature · 3 schemes
- kind: domain-security
  name: Skale Labs Domain Security
  slug: skale-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: skale-labs
tags:
- Company
- Blockchain
- Web3
- Smart Contracts
- Developer Tools
- JSON-RPC
- AI Agents
- Privacy
- Payments
- Cryptocurrency
website: https://skale.space
---
