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
    agent_skills: false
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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://infinit.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.infinit.tech
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infinit.tech
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/infinit-xyz/infinit-cli#getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infinit-xyz
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.infinit.tech/roadmap/overview
- group: company
  title: ''
  type: Blog
  url: https://infinit.tech/medium
- group: operate
  title: ''
  type: Support
  url: https://infinit.tech/discord
- group: start
  title: ''
  type: SignUp
  url: https://app.infinit.tech/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.infinit.tech/others/terms-of-use
- group: agent
  href: https://artifacts.apis.io/infinit/llms/infinit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinit-llms.txt
- group: build
  href: https://artifacts.apis.io/infinit/packages/infinit-packages.yml
  title: ''
  type: Packages
  url: packages/infinit-packages.yml
- group: build
  href: https://artifacts.apis.io/infinit/packages/infinit-packages.yml
  title: ''
  type: SDKs
  url: packages/infinit-packages.yml
- group: build
  href: https://artifacts.apis.io/infinit/cli/infinit-cli.yml
  title: ''
  type: CLI
  url: cli/infinit-cli.yml
- group: design
  href: https://artifacts.apis.io/infinit/lifecycle/infinit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infinit-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/infinit/security/infinit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinit-domain-security.yml
created: '2026-07-17'
description: INFINIT is an AI application for Web3 financial execution that lets anyone research, create, and execute DeFi and trading strategies through AI agents. Its Prompt-to-DeFi experience turns natural-language intents into agent-powered, one-workflow on-chain strategies, and its AI-managed trading vault marketplace lets independent strategy managers deploy non-custodial vaults that depositors access through a single workflow. For developers, INFINIT publishes the open-source INFINIT Library and INFINIT CLI — a TypeScript action framework and command-line tool for programmatically deploying and interacting with DeFi protocols including Aave v3, Uniswap v3, Pendle, and INIT Capital, distributed as npm packages under the @infinit-xyz scope. Backed by Electric Capital and EQT Ventures.
image: https://raw.githubusercontent.com/infinit-xyz/infinit-cli/refs/heads/main/.github/infinit.png
layout: provider
modified: '2026-07-19'
name: INFINIT
nav: Providers
network: true
overview: 'INFINIT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, AI Agents, Web3, and Blockchain.


  INFINIT''s developer surface includes documentation, getting-started guide, engineering blog, support, signup flow, CLI, and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.94
      facet: regulatory
      mean: 20.6
      score: 7.7
      weight: 0.15
    base: 20.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 18.7
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infinit/infinit-2026-07-25T222403.png
security:
- kind: domain-security
  name: INFINIT Domain Security
  slug: infinit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: infinit
tags:
- Company
- DeFi
- AI Agents
- Web3
- Blockchain
- Trading
- Automation
- SDK
- CLI
- TypeScript
website: https://infinit.tech/
---
