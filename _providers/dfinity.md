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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    mcp_server: verified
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
  score: 30.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The public HTTP interface (agent/gateway API) for reading state from and submitting calls to Internet Computer canisters, consumed by the @dfinity agent libraries, the Rust ic-agent, and the icp/dfx C
  name: Internet Computer HTTP Interface
  slug: internet-computer-http-interface
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://dfinity.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://internetcomputer.org/build/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.internetcomputer.org/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.internetcomputer.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://internetcomputer.org/quick-start/
- group: operate
  title: ''
  type: Roadmap
  url: https://internetcomputer.org/roadmap/
- group: company
  title: ''
  type: Blog
  url: https://internetcomputer.org/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dfinity
- group: operate
  title: ''
  type: Support
  url: https://forum.dfinity.org
- group: agent
  href: https://artifacts.apis.io/dfinity/llms/dfinity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dfinity-llms.txt
- group: build
  href: https://artifacts.apis.io/dfinity/packages/dfinity-packages.yml
  title: ''
  type: Packages
  url: packages/dfinity-packages.yml
- group: build
  href: https://artifacts.apis.io/dfinity/packages/dfinity-packages.yml
  title: ''
  type: SDKs
  url: packages/dfinity-packages.yml
- group: build
  href: https://artifacts.apis.io/dfinity/cli/dfinity-cli.yml
  title: ''
  type: CLI
  url: cli/dfinity-cli.yml
- group: agent
  href: https://artifacts.apis.io/dfinity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/dfinity/security/dfinity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dfinity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dfinity/security/dfinity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dfinity-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://dfinity.org/security/responsible-disclosure
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dfinity/icskills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dfinity/imcp2
created: '2026-07-17'
description: The DFINITY Foundation is a Swiss-based not-for-profit research organization that created and stewards the Internet Computer Protocol (ICP), a public, decentralized "frontier cloud" that hosts software and data entirely inside a mathematical network protocol. Applications run as canisters (WebAssembly smart contracts with persistent state, native HTTP, and a reverse gas model paid in Cycles) that are tamperproof, unstoppable, and free from vendor lock-in. ICP uses Chain Key cryptography and Chain Fusion to transact natively on Bitcoin and Ethereum without bridges, and is governed on-network by the Network Nervous System (NNS). DFINITY publishes first-party developer tooling — JavaScript/TypeScript agent libraries under the @dfinity npm scope, Rust agent and Canister Developer Kit crates, the icp/dfx CLIs, and an AI agent skills library — plus a public HTTP interface for reading from and calling canisters.
image: https://github.com/dfinity.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.internetcomputer.org over HTTP.
  name: DFINITY MCP Server
  slug: dfinity
modified: '2026-07-18'
name: DFINITY
nav: Providers
network: true
overview: 'DFINITY is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Internet Computer, ICP, and Web3.


  DFINITY''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, CLI, and 13 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 22.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.11
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 22.1
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dfinity/dfinity-2026-07-25T211842.png
security:
- kind: domain-security
  name: DFINITY Domain Security
  slug: dfinity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DFINITY Vulnerability Disclosure
  slug: dfinity-vulnerability-disclosure
  summary_line: disclosure policy published
slug: dfinity
tags:
- Company
- Blockchain
- Internet Computer
- ICP
- Web3
- Canisters
- Smart Contracts
- Decentralized Cloud
- Cryptography
- Developer Tools
website: https://dfinity.org
---
