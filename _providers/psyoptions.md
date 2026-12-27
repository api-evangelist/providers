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
    cli: na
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/mithraiclabs/psyoptions/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/mithraiclabs/psyoptions/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/mithraiclabs/psyoptions/blob/master/SECURITY.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/mithraiclabs/psyoptions/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.psyoptions.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mithraiclabs
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/mithraiclabs/psyoptions
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/mithraiclabs/psyoptions
- group: build
  href: https://artifacts.apis.io/psyoptions/packages/psyoptions-packages.yml
  title: ''
  type: Packages
  url: packages/psyoptions-packages.yml
- group: build
  href: https://artifacts.apis.io/psyoptions/packages/psyoptions-packages.yml
  title: ''
  type: SDKs
  url: packages/psyoptions-packages.yml
- group: design
  href: https://artifacts.apis.io/psyoptions/lifecycle/psyoptions-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/psyoptions-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/psyoptions/security/psyoptions-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/psyoptions-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/psyoptions/security/psyoptions-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/psyoptions-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/psyoptions/terms/psyoptions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/psyoptions-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/psyoptions/data-license/psyoptions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/psyoptions-data-license.yml
created: '2026-07-17'
description: 'PsyOptions is a decentralized options protocol built on Solana by Mithraic Labs, providing on-chain American-style options contracts originally designed for use with the Serum/OpenBook DEX. Rather than a hosted REST API, it exposes its functionality through open-source on-chain Anchor/BPF programs and first-party TypeScript client libraries (the @mithraic-labs npm scope: psy-american, psyoptions, market-meta, psy-token-registry, psy-metrics) plus a Rust crate. The project has since been sunset: its documentation and marketing sites are shut down, though the GitHub repositories and published packages remain available for reference. It was surfaced as a portfolio company of Pantera Capital. Sector: crypto / DeFi.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/psyoptions.png
layout: provider
modified: '2026-07-20'
name: PsyOptions
nav: Providers
network: true
overview: 'PsyOptions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, Solana, and Options.


  PsyOptions'' developer surface includes documentation and 14 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  open_source:
    applies: true
    score: 0.0
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: vulnerability-disclosure
  name: PsyOptions Vulnerability Disclosure
  slug: psyoptions-vulnerability-disclosure
  summary_line: contact published
slug: psyoptions
tags:
- Company
- Cryptocurrency
- DeFi
- Solana
- Options
- Derivatives
- Blockchain
- Web3
- Defunct
website: https://www.psyoptions.io/
---
