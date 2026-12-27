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
  - '{''url'': ''https://www.morphl2.io/'', ''status'': 301, ''note'': ''declared website redirects to https://morph.network/ — a different registrable domain (morphl2.io -> morph.network), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: quarter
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
  score: 5.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Ethereum-compatible JSON-RPC 2.0 API (eth_*, net_*, web3_*) plus Morph-specific methods such as morph_getBlockByNumber that return additional L2 fields. No API key required; chain id 2818.
  name: Morph JSON-RPC API
  slug: morph-json-rpc-api
- description: Blockscout-based block explorer API for Morph — REST v2 and GraphQL over blocks, transactions, addresses, tokens, and verified contracts. No API key required.
  name: Morph Explorer API
  slug: morph-explorer-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.morphl2.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.morph.network/docs/build-on-morph/developer-navigation-page/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.morph.network/docs/build-on-morph/intro/
- group: docs
  title: ''
  type: APIReference
  url: https://explorer.morph.network/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.morph.network/docs/build-on-morph/build-on-morph/development-setup/
- group: company
  title: ''
  type: Blog
  url: https://morph.network/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/morph-l2
- group: auth
  href: https://artifacts.apis.io/morph/authentication/morph-authentication.yml
  title: ''
  type: Authentication
  url: authentication/morph-authentication.yml
- group: design
  href: https://artifacts.apis.io/morph/conventions/morph-conventions.yml
  title: ''
  type: Conventions
  url: conventions/morph-conventions.yml
- group: design
  href: https://artifacts.apis.io/morph/conformance/morph-conformance.yml
  title: ''
  type: Conformance
  url: conformance/morph-conformance.yml
- group: design
  href: https://artifacts.apis.io/morph/lifecycle/morph-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/morph-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/morph/changelog/morph-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/morph-changelog.yml
- group: build
  href: https://artifacts.apis.io/morph/packages/morph-packages.yml
  title: ''
  type: Packages
  url: packages/morph-packages.yml
- group: build
  href: https://artifacts.apis.io/morph/packages/morph-packages.yml
  title: ''
  type: SDKs
  url: packages/morph-packages.yml
- group: build
  href: https://artifacts.apis.io/morph/cli/morph-cli.yml
  title: ''
  type: CLI
  url: cli/morph-cli.yml
- group: agent
  href: https://artifacts.apis.io/morph/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/morph/llms/morph-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/morph-llms.txt
- group: auth
  href: https://artifacts.apis.io/morph/security/morph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morph-domain-security.yml
- group: start
  href: https://artifacts.apis.io/morph/sandbox/morph-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/morph-sandbox.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/morph-l2/morph-skill
created: '2026-07-17'
description: Morph is an Optimistic zkEVM Ethereum Layer-2 blockchain (chain id 2818) focused on consumer-facing applications, backed by Pantera Capital. Its modular design combines a decentralized sequencer network with a Responsive Validity Proof system. Developers integrate with Morph through an Ethereum-compatible JSON-RPC API (rpc.morph.network) that adds Morph-specific methods, a Blockscout block explorer REST/GraphQL API (explorer-api.morph.network), the official @morph-l2/sdk JavaScript library, and an official AI Agent Skill and CLI (morph-l2/morph-skill) covering wallet operations, DEX swaps, cross-chain bridging, EIP-8004 agent identity and reputation, alternative-token gas payment, EIP-7702 delegation, and the x402 HTTP payment protocol.
image: https://morph.network/share/share-morph.jpeg
layout: provider
modified: '2026-07-20'
name: Morph
nav: Providers
network: true
overview: 'Morph is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Layer 2, and Ethereum.


  Morph''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, changelog, CLI, and 13 more developer resources.'
random_paper: 30
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 28.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.85
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 81.4
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 27.8
  provenance:
    conformance: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/morph/morph-2026-08-07T184307.png
security:
- kind: authentication
  name: Morph Authentication
  slug: morph-authentication
  summary_line: none/jwt/wallet-signature · 4 schemes
- kind: domain-security
  name: Morph Domain Security
  slug: morph-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: morph-skill
  slug: morph-skill
  url: https://artifacts.apis.io/morph/skills/morph-skill.md
slug: morph
tags:
- Company
- Cryptocurrency
- Blockchain
- Layer 2
- Ethereum
- zkEVM
- Web3
- Developer Tools
website: https://www.morphl2.io/
---
