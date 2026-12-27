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
  - '{''url'': ''https://exponential.fi'', ''status'': 308, ''note'': ''declared website redirects to https://yo.xyz/risk — a different registrable domain (exponential.fi -> yo.xyz), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Exponential Agentic Access
  operation_count: 12
  slug: exponential-agentic-access
  summary_line: 12 operations
api_count: 2
apis:
- baseURL: https://risk.yo.xyz
  baseurl_source: contract
  description: The Agent API from Exponential — 4 operation(s) for agent.
  name: Exponential Agent API
  slug: exponential-agent-api
- baseURL: https://api.yo.xyz
  baseurl_source: declared
  description: The History API from Exponential — 1 operation(s) for history.
  name: Exponential History API
  slug: exponential-history-api
- baseURL: https://api.yo.xyz
  baseurl_source: declared
  description: The Performance API from Exponential — 1 operation(s) for performance.
  name: Exponential Performance API
  slug: exponential-performance-api
- baseURL: https://risk.yo.xyz
  baseurl_source: contract
  description: The Public API from Exponential — 1 operation(s) for public.
  name: Exponential Public API
  slug: exponential-public-api
- baseURL: https://api.yo.xyz
  baseurl_source: declared
  description: The Vault API from Exponential — 5 operation(s) for vault.
  name: Exponential Vault API
  slug: exponential-vault-api
arazzos:
- description: Learn the graph schema, find an entity, read its risk grade and rationale, then map its 1-hop dependencies. Every step settles an x402 micropayment.
  name: YO Risk Graph triage
  slug: exponential-risk-graph-triage
- description: Read a vault's current snapshot, yield and TVL history, and a user's pending redemptions.
  name: YO vault snapshot and user position
  slug: exponential-vault-snapshot
artifact_total: 23
collections:
- collection_type: open
  name: Yo Protocol Agent API
  slug: open-exponential-agent-api
- collection_type: open
  name: Yo Protocol Agent History API
  slug: open-exponential-history-api
- collection_type: open
  name: Yo Protocol Agent Performance API
  slug: open-exponential-performance-api
- collection_type: open
  name: Yo Protocol Agent Public API
  slug: open-exponential-public-api
- collection_type: open
  name: Yo Protocol Agent Vault API
  slug: open-exponential-vault-api
common:
- group: other
  href: https://artifacts.apis.io/exponential/overlays/exponential-protocol-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/exponential-protocol-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/exponential/security/exponential-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exponential-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/exponential/agentic-access/exponential-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exponential-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://exponential.fi
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.yo.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.yo.xyz
- group: docs
  title: ''
  type: APIReference
  url: https://docs.yo.xyz/integrations/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.yo.xyz/integrations/integration-guides/sdk/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://docs.yo.xyz/welcome-to-yo/what-is-yo
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yoprotocol
- group: auth
  title: ''
  type: Security
  url: https://docs.yo.xyz/protocol/security-framework
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.yo.xyz/yo-risk-graph/agent-api
- group: build
  href: https://artifacts.apis.io/exponential/packages/exponential-packages.yml
  title: ''
  type: Packages
  url: packages/exponential-packages.yml
- group: build
  href: https://artifacts.apis.io/exponential/packages/exponential-packages.yml
  title: ''
  type: SDKs
  url: packages/exponential-packages.yml
- group: build
  href: https://artifacts.apis.io/exponential/cli/exponential-cli.yml
  title: ''
  type: CLI
  url: cli/exponential-cli.yml
- group: design
  href: https://artifacts.apis.io/exponential/components/exponential-components.yml
  title: ''
  type: Components
  url: components/exponential-components.yml
- group: agent
  href: https://artifacts.apis.io/exponential/mcp/exponential-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/exponential-mcp.yml
- group: agent
  href: https://artifacts.apis.io/exponential/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/exponential/llms/exponential-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exponential-llms.txt
- group: agent
  href: https://artifacts.apis.io/exponential/well-known/exponential-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exponential-well-known.yml
- group: auth
  href: https://artifacts.apis.io/exponential/authentication/exponential-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exponential-authentication.yml
- group: design
  href: https://artifacts.apis.io/exponential/conventions/exponential-conventions.yml
  title: ''
  type: Conventions
  url: conventions/exponential-conventions.yml
- group: design
  href: https://artifacts.apis.io/exponential/errors/exponential-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exponential-problem-types.yml
- group: design
  href: https://artifacts.apis.io/exponential/lifecycle/exponential-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/exponential-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/exponential/conformance/exponential-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exponential-conformance.yml
- group: design
  href: https://artifacts.apis.io/exponential/data-model/exponential-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exponential-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/exponential/finops/exponential-finops.yml
  title: ''
  type: FinOps
  url: finops/exponential-finops.yml
- group: design
  href: https://artifacts.apis.io/exponential/arazzo/exponential-vault-snapshot.yml
  title: YO vault snapshot and user position
  type: Arazzo
  url: arazzo/exponential-vault-snapshot.yml
- group: design
  href: https://artifacts.apis.io/exponential/arazzo/exponential-risk-graph-triage.yml
  title: YO Risk Graph triage
  type: Arazzo
  url: arazzo/exponential-risk-graph-triage.yml
created: '2026-07-17'
description: Exponential.fi is a DeFi company (backed by Paradigm and Norwest Venture Partners) behind YO Protocol — a cross-chain "Yield Optimizer" that automatically allocates deposits across the best-performing liquidity pools on multiple blockchains to deliver the highest risk-adjusted yield, using Exponential.fi's own Risk Ratings to balance risk and reward. yoVaults are ERC-4626 tokenized vaults (yoUSD, yoETH, yoBTC, yoEUR, yoGOLD, yoSOL and more) with ERC-7540-style async redemption, all routed through the single yoGateway entry point. The developer surface spans a public read API (api.yo.xyz), a first-party TypeScript SDK/React kit/CLI (@yo-protocol/*), official agent skills and a Base MCP plugin, and the YO Risk Graph — a paid, agent-facing DeFi risk-intelligence API monetized per-call via the x402 USDC micropayment standard on Base.
finops:
- has_sources: true
  method: searched
  name: Exponential Finops
  primary_unit: ''
  service_category: ''
  slug: exponential-finops
  template: false
image: https://raw.githubusercontent.com/api-evangelist/exponential/refs/heads/main/apis.yml
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 6 tools listed.
  name: Exponential MCP Server
  slug: yo-base-mcp-plugin
modified: '2026-07-19'
name: Exponential
nav: Providers
network: true
overview: 'Exponential publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent API, History API, Performance API, and 2 more. Tagged areas include Company, DeFi, Decentralized Finance, Yield, and Yield Optimizer.


  The Exponential catalog on APIs.io includes 1 Spectral governance ruleset.


  Exponential''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, CLI, authentication, and 22 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Exponential API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: exponential-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 39.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.02
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 31.8
    contract_quality: 42.0
    developer_ergonomics: 74.4
    discoverability: 71.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/exponential/exponential-2026-07-25T213934.png
security:
- kind: authentication
  name: Exponential Authentication
  slug: exponential-authentication
  summary_line: none/payment-gated · 3 schemes
- kind: domain-security
  name: Exponential Domain Security
  slug: exponential-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: risk-graph
  slug: exponential-risk-graph
  url: https://artifacts.apis.io/exponential/skills/exponential-risk-graph.md
- name: yo-base-mcp-plugin
  slug: exponential-yo-base-mcp-plugin
  url: https://artifacts.apis.io/exponential/skills/exponential-yo-base-mcp-plugin.md
- name: yo-protocol-cli
  slug: exponential-yo-protocol-cli
  url: https://artifacts.apis.io/exponential/skills/exponential-yo-protocol-cli.md
- name: yo-protocol-react-sdk
  slug: exponential-yo-protocol-react
  url: https://artifacts.apis.io/exponential/skills/exponential-yo-protocol-react.md
- name: yo-protocol-sdk
  slug: exponential-yo-protocol-sdk
  url: https://artifacts.apis.io/exponential/skills/exponential-yo-protocol-sdk.md
slug: exponential
tags:
- Company
- DeFi
- Decentralized Finance
- Yield
- Yield Optimizer
- Vault
- ERC-4626
- Cross-Chain
- Blockchain
- Cryptocurrency
- Risk Management
- Risk Ratings
- Agents
- x402
- Web3
website: https://exponential.fi
---
