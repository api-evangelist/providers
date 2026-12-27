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
  url: https://agoric.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.agoric.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agoric.com
- group: docs
  title: ''
  type: APIReference
  url: https://agoric-sdk.pages.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agoric.com/guides/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://agoric.com/discord
- group: company
  title: ''
  type: Blog
  url: https://agoric.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Agoric
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agoric.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.agoric.com
- group: build
  href: https://artifacts.apis.io/agoric/packages/agoric-packages.yml
  title: ''
  type: Packages
  url: packages/agoric-packages.yml
- group: build
  href: https://artifacts.apis.io/agoric/packages/agoric-packages.yml
  title: ''
  type: SDKs
  url: packages/agoric-packages.yml
- group: build
  href: https://artifacts.apis.io/agoric/cli/agoric-cli.yml
  title: ''
  type: CLI
  url: cli/agoric-cli.yml
- group: operate
  href: https://artifacts.apis.io/agoric/changelog/agoric-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agoric-changelog.yml
- group: design
  href: https://artifacts.apis.io/agoric/lifecycle/agoric-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agoric-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/agoric/security/agoric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agoric-domain-security.yml
- group: other
  href: https://artifacts.apis.io/agoric/privacy/agoric-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agoric-privacy-policy.yml
created: '2026-07-17'
description: Agoric is a Cosmos-based Layer 1 blockchain that lets developers build secure cross-chain smart contracts in Hardened JavaScript (SES). Its Orchestration API abstracts multiple chains so a single long-lived contract can manage assets, accounts, and services across the multi-chain universe. The platform is built around Zoe (a smart-contract framework that enforces offer safety), ERTP (the Electronic Rights Transfer Protocol for issuing and transferring digital assets), and SwingSet (its deterministic async VM). Developers ship dapps with the `agoric` CLI and `agd` Cosmos daemon, query chain state through vstorage, and integrate with the network over Cosmos RPC and IBC. The developer surface is delivered as first-party `@agoric/*` npm packages rather than a REST API. Originally surfaced as a Polychain portfolio company, this profile has been enriched from Agoric's public developer platform.
image: https://agoric.com/opengraph-image.png
layout: provider
modified: '2026-07-17'
name: Agoric
nav: Providers
network: true
overview: 'Agoric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Contracts, Blockchain, JavaScript, and Cosmos.


  Agoric''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, CLI, changelog, and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 21.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.27
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 48.2
    operational_transparency: 26.2
  previous_composite: 20.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agoric/agoric-2026-07-25T195316.png
security:
- kind: domain-security
  name: Agoric Domain Security
  slug: agoric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agoric
tags:
- Company
- Smart Contracts
- Blockchain
- JavaScript
- Cosmos
- Orchestration
- Web3
- Cross-Chain
website: https://agoric.com
---
