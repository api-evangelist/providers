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
  url: https://github.com/omisego/omg-js/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/omisego/omg-js/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/omisego/omg-js/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/omg-network/security/omg-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omg-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omg.network/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/omgnetwork
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/omisego/omg-js
- group: build
  href: https://artifacts.apis.io/omg-network/packages/omg-network-packages.yml
  title: ''
  type: Packages
  url: packages/omg-network-packages.yml
- group: build
  href: https://artifacts.apis.io/omg-network/packages/omg-network-packages.yml
  title: ''
  type: SDKs
  url: packages/omg-network-packages.yml
- group: commercial
  href: https://artifacts.apis.io/omg-network/terms/omg-network-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/omg-network-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/omg-network/data-license/omg-network-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/omg-network-data-license.yml
created: '2026-07-17'
description: 'OMG Network (formerly OmiseGO) is a Layer-2 plasma scaling solution for Ethereum, providing faster, cheaper value transfer and settlement on top of the Ethereum root chain via a Watcher / child-chain architecture. Surfaced as a portfolio company of pantera-capital and added to the API Evangelist network. The project has largely wound down: the omg.network site currently resolves to a redirect loop and the first-party @omisego/omg-js SDK last published in 2022. Sector: crypto.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/omg-network.png
layout: provider
modified: '2026-07-20'
name: OMG Network
nav: Providers
network: true
overview: OMG Network is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Ethereum, and Layer 2.
random_paper: 26
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: base
      contribution: 1.5
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 9.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.54
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 9.5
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
security:
- kind: domain-security
  name: OMG Network Domain Security
  slug: omg-network-domain-security
  summary_line: TLSv1.3 · DMARC
slug: omg-network
tags:
- Company
- Cryptocurrency
- Blockchain
- Ethereum
- Layer 2
- Plasma
- Scaling
website: https://omg.network/
---
