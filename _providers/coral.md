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
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/coral-xyz/anchor/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/coral-xyz/anchor/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/otter-sec/anchor/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/otter-sec/anchor/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/otter-sec/anchor/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/coral-xyz/anchor/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.anchor-lang.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.anchor-lang.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.anchor-lang.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rs/anchor-lang
- group: start
  title: ''
  type: GettingStarted
  url: https://www.anchor-lang.com/docs/installation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coral-xyz
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/coral-xyz/anchor
- group: build
  href: https://artifacts.apis.io/coral/packages/coral-packages.yml
  title: ''
  type: Packages
  url: packages/coral-packages.yml
- group: build
  href: https://artifacts.apis.io/coral/packages/coral-packages.yml
  title: ''
  type: SDKs
  url: packages/coral-packages.yml
- group: build
  href: https://artifacts.apis.io/coral/cli/coral-cli.yml
  title: ''
  type: CLI
  url: cli/coral-cli.yml
- group: operate
  href: https://artifacts.apis.io/coral/changelog/coral-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coral-changelog.yml
- group: auth
  href: https://artifacts.apis.io/coral/security/coral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coral-domain-security.yml
created: '2026-07-17'
description: Coral is the Solana developer platform company (originally Coral / coral-xyz) behind Anchor, the most widely used framework for writing Solana Sealevel smart-contract programs. Anchor provides a Rust eDSL, an IDL/codegen toolchain, TypeScript and Rust clients, the anchor CLI (via the Anchor Version Manager, avm), and testing tooling that abstract away Solana program boilerplate. Coral also built Backpack, an application-first crypto wallet for executable NFTs (xNFTs). The company raised a $20M strategic round led by FTX Ventures and Jump Crypto with participation from Multicoin Capital. This is a developer-framework / smart-contract-tooling provider rather than a REST/HTTP API provider, so REST-oriented artifacts (OpenAPI, OAuth scopes, webhooks) are not applicable; its developer surface is packages, a CLI, and framework documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coral.png
layout: provider
modified: '2026-07-18'
name: Coral
nav: Providers
network: true
overview: 'Coral is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Solana, Smart Contracts, and Developer Framework.


  Coral''s developer surface includes documentation, API reference, getting-started guide, CLI, changelog, and 13 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: base
      contribution: 8.08
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 19.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.05
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 53.5
    discoverability: 48.2
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 100.0
  previous_composite: 26.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coral/coral-2026-07-25T210413.png
security:
- kind: domain-security
  name: Coral Domain Security
  slug: coral-domain-security
  summary_line: TLSv1.3 · HSTS
slug: coral
tags:
- Company
- Web3
- Solana
- Smart Contracts
- Developer Framework
- Blockchain
- Rust
- CLI
website: https://www.anchor-lang.com
---
