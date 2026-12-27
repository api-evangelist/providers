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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: signal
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
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://aztec.network
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aztec.network
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aztec.network
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aztec.network/developers/docs/aztec-js/typescript_api_reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aztec.network/developers/getting_started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AztecProtocol
- group: company
  title: ''
  type: Blog
  url: https://aztec.network/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aztec.network/privacy
- group: agent
  href: https://artifacts.apis.io/aztec/llms/aztec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aztec-llms.txt
- group: build
  href: https://artifacts.apis.io/aztec/packages/aztec-packages.yml
  title: ''
  type: Packages
  url: packages/aztec-packages.yml
- group: build
  href: https://artifacts.apis.io/aztec/packages/aztec-packages.yml
  title: ''
  type: SDKs
  url: packages/aztec-packages.yml
- group: build
  href: https://artifacts.apis.io/aztec/cli/aztec-cli.yml
  title: ''
  type: CLI
  url: cli/aztec-cli.yml
- group: agent
  href: https://artifacts.apis.io/aztec/mcp/aztec-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aztec-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aztec/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/aztec/changelog/aztec-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aztec-changelog.yml
- group: design
  href: https://artifacts.apis.io/aztec/lifecycle/aztec-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aztec-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/aztec/lifecycle/aztec-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/aztec-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/aztec/security/aztec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aztec-domain-security.yml
created: '2026-07-17'
description: Aztec is the leading privacy-first Layer 2 zkRollup on Ethereum, enabling developers to build private smart contracts with fully programmable end-to-end privacy. Developers write contracts in Noir using the Aztec.nr framework, interact with the network through the Aztec.js TypeScript SDK and the Private eXecution Environment (PXE), and use the first-party `aztec` CLI to compile, test, prove, and deploy. Aztec ships an official MCP server and recommended CLAUDE.md/AGENTS.md instructions for AI-assisted development. Backed by a16z, Paradigm, and SV Angel.
image: https://cdn.prod.website-files.com/6847005bc403085c1aa846e0/689cacb514469cdab7b6c2cf_Aztec-cover.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server.
  name: Aztec MCP Server
  slug: aztec
modified: '2026-07-18'
name: Aztec
nav: Providers
network: true
overview: 'Aztec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Privacy, Zero Knowledge, and Ethereum.


  Aztec''s developer surface includes documentation, API reference, getting-started guide, engineering blog, CLI, changelog, and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 21.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.86
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 62.8
    discoverability: 55.0
    operational_transparency: 26.2
  previous_composite: 19.9
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aztec/aztec-2026-07-25T202121.png
security:
- kind: domain-security
  name: Aztec Domain Security
  slug: aztec-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Aztec project instructions (CLAUDE.md / AGENTS.md)
  slug: aztec-project-instructions
  url: https://artifacts.apis.io/aztec/skills/aztec-project-instructions.md
slug: aztec
tags:
- Company
- Blockchain
- Privacy
- Zero Knowledge
- Ethereum
- Layer 2
- Smart Contracts
- Cryptography
- Developer Tools
- Web3
website: https://aztec.network
---
