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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ellipsislabs.xyz/blog
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Ellipsis-Labs/phoenix-v1/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Ellipsis-Labs/phoenix-v1/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Ellipsis-Labs/phoenix-v1/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.ellipsislabs.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://ellipsis-labs.gitbook.io/phoenix-dex/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/Ellipsis-Labs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ellipsis-Labs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Ellipsis-Labs/phoenix-v1
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ellipsis-labs/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ellipsis_labs
- group: build
  href: https://artifacts.apis.io/ellipsis-labs/packages/ellipsis-labs-packages.yml
  title: ''
  type: Packages
  url: packages/ellipsis-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/ellipsis-labs/packages/ellipsis-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/ellipsis-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/ellipsis-labs/cli/ellipsis-labs-cli.yml
  title: ''
  type: CLI
  url: cli/ellipsis-labs-cli.yml
- group: auth
  href: https://artifacts.apis.io/ellipsis-labs/security/ellipsis-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ellipsis-labs-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/Ellipsis-Labs/phoenix-v1/blob/master/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/ellipsis-labs/security/ellipsis-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ellipsis-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ellipsis-labs/llms/ellipsis-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ellipsis-labs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ellipsis-labs/data-license/ellipsis-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ellipsis-labs-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ellipsis-labs/vulcan-cli
created: '2026-07-17'
description: Ellipsis Labs builds decentralized finance applications and infrastructure on Solana. Its flagship product is Phoenix, a fully on-chain, atomically-settled limit order book exchange for spot assets, now expanded with Phoenix Perps for on-chain perpetual futures. The team also develops Atlas (a high-performance DeFi Layer 2), Gavel (token distribution and liquidity bootstrapping), and Plasma (a sandwich-resistant AMM reference implementation). Ellipsis exposes its protocol to developers through open-source SDKs (TypeScript, Rust, Python), command-line tools, and on-chain Solana programs rather than a hosted REST API. Backed by Electric Capital and Paradigm.
image: https://cdn.prod.website-files.com/6682724078514acfa240fba3/668273630d9613fbf3798b44_Webclip.svg
layout: provider
modified: '2026-10-06'
name: Ellipsis Labs
nav: Providers
network: true
overview: 'Ellipsis Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Solana, Blockchain, and Decentralized Exchange.


  Ellipsis Labs'' developer surface includes engineering blog, documentation, CLI, and 17 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.26
      facet: regulatory
      mean: 20.6
      score: 18.9
      weight: 0.15
    - against: base
      contribution: 4.26
      facet: open_source
      score: 60.0
      weight: 0.1
    base: 17.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 2.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 38.8
    discoverability: 55.4
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 60.0
  previous_composite: 21.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ellipsis-labs/ellipsis-labs-2026-07-25T213147.png
security:
- kind: domain-security
  name: Ellipsis Labs Domain Security
  slug: ellipsis-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ellipsis Labs Vulnerability Disclosure
  slug: ellipsis-labs-vulnerability-disclosure
  summary_line: contact published
slug: ellipsis-labs
tags:
- Company
- DeFi
- Solana
- Blockchain
- Decentralized Exchange
- Perpetuals
- Order Book
- Trading
- Web3
- SDK
website: https://www.ellipsislabs.xyz/
---
