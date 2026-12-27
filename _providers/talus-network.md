---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.talus.network/rss/
- group: company
  title: ''
  type: Website
  url: https://talus.network
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.talus.network
- group: docs
  title: ''
  type: Documentation
  url: https://docs.talus.network
- group: docs
  title: Nexus Core API docs (Move modules)
  type: APIReference
  url: https://docs.talus.network/developer-docs/index/nexus-core-api-docs.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.talus.network/getting-started/setup.md
- group: company
  title: ''
  type: Blog
  url: https://blog.talus.network
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Talus-Network
- group: build
  href: https://artifacts.apis.io/talus-network/packages/talus-network-packages.yml
  title: ''
  type: Packages
  url: packages/talus-network-packages.yml
- group: build
  href: https://artifacts.apis.io/talus-network/packages/talus-network-packages.yml
  title: Nexus SDK (Rust)
  type: SDKs
  url: packages/talus-network-packages.yml
- group: build
  href: https://artifacts.apis.io/talus-network/cli/talus-network-cli.yml
  title: Nexus CLI
  type: CLI
  url: cli/talus-network-cli.yml
- group: agent
  href: https://artifacts.apis.io/talus-network/llms/talus-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talus-network-llms.txt
- group: auth
  href: https://artifacts.apis.io/talus-network/security/talus-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talus-network-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/talus-network/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/talus-network/claude
created: '2026-07-17'
description: Talus Network is a decentralized Layer 1 platform for building and running autonomous, verifiable AI agents fully on-chain. Its core product, Nexus, is an agentic workflow engine that lets developers compose agents as directed acyclic graphs (DAGs) of reusable Tools — LLM calls, HTTP requests, storage, exchanges — executed and settled on-chain. Talus is built on Sui Move smart contracts with a Cosmos SDK / CometBFT Protochain node, and ships a developer surface as Rust crates (nexus-sdk, nexus-cli, nexus-toolkit), a Homebrew/AUR CLI, GitBook developer docs, and on-chain Move module API references. Backed by Polychain, Talus positions itself as infrastructure for the autonomous digital economy. There is no traditional REST / OpenAPI HTTP API; the platform is consumed through the SDK, CLI, and Move contracts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/talus-network.png
layout: provider
modified: '2026-10-06'
name: Talus Network
nav: Providers
network: true
overview: 'Talus Network is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Blockchain, AI Agents, Blockchain, and Web3.


  Talus Network''s developer surface includes documentation, API reference, getting-started guide, engineering blog, CLI, and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 18.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.1
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/talus-network/talus-network-2026-09-02T162507.png
security:
- kind: domain-security
  name: Talus Network Domain Security
  slug: talus-network-domain-security
  summary_line: TLSv1.3 · DMARC
slug: talus-network
tags:
- Company
- Ai Blockchain
- AI Agents
- Blockchain
- Web3
- Developer Tools
- SDK
- Rust
- Workflow Automation
- Sui Move
website: https://talus.network
---
