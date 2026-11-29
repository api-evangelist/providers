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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Dework runs a public GraphQL API (Apollo Server) at api.dework.xyz/graphql that powers the Dework web app, plus a NestJS health endpoint at api.dework.xyz/health. The endpoint is live but undocumented
  name: Dework GraphQL API
  slug: dework-graphql-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://dework.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://dework.gitbook.io/product-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://dework.gitbook.io/product-docs/guides-for-orgs/getting-started-on-dework
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deworkxyz
- group: start
  title: ''
  type: SignUp
  url: https://app.dework.xyz/auth
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/rPEsPzShd7
- group: company
  title: ''
  type: Blog
  url: https://mirror.xyz/0x761996F7258A19B6aCcF6f22e9Ca8CdAA92D75A6
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/deworkxyz
- group: agent
  href: https://artifacts.apis.io/dework/llms/dework-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dework-llms.txt
- group: build
  href: https://artifacts.apis.io/dework/packages/dework-packages.yml
  title: ''
  type: Packages
  url: packages/dework-packages.yml
- group: auth
  href: https://artifacts.apis.io/dework/security/dework-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dework-domain-security.yml
created: '2026-07-17'
description: Dework is a Web3-native task-management and bounty platform for DAOs and decentralized teams. Organizations create bounties, projects, and task boards; contributors build an on-chain reputation profile, claim or apply to tasks, and get paid in the DAO's own token or stablecoins from supported wallets (Gnosis/Safe, MetaMask, Phantom, WalletConnect). Dework offers token- and Discord-role gating, two-way Discord and GitHub sync, Notion and Coordinape integrations, batch payments, reputation staking, roadmaps, and leaderboards. It aggregates bounties and grants from hundreds of DAOs. The app is backed by an Apollo GraphQL API at api.dework.xyz; product documentation lives on GitBook. Backed by Paradigm.
image: https://app.dework.xyz/logo.png
layout: provider
modified: '2026-07-18'
name: Dework
nav: Providers
network: true
overview: 'Dework is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crypto Tools, Web3, DAO, and Task Management.


  Dework''s developer surface includes documentation, getting-started guide, signup flow, support, engineering blog, and 6 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 15.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.04
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 26.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dework/dework-2026-07-25T211828.png
security:
- kind: domain-security
  name: Dework Domain Security
  slug: dework-domain-security
  summary_line: TLSv1.3
slug: dework
tags:
- Company
- Crypto Tools
- Web3
- DAO
- Task Management
- Bounties
- Project Management
- Decentralized Work
website: https://dework.xyz
---
