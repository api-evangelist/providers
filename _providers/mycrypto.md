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
  url: https://github.com/MyCryptoHQ/MyCrypto/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/MyCryptoHQ/MyCrypto/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/MyCryptoHQ/MyCrypto/blob/master/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/MyCryptoHQ/MyCrypto/blob/master/.github/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/MyCryptoHQ/MyCrypto/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/mycrypto/security/mycrypto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mycrypto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mycrypto.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MyCryptoHQ
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/MyCryptoHQ/MyCrypto
- group: docs
  title: ''
  type: Documentation
  url: https://support.mycrypto.com/developers
- group: operate
  title: ''
  type: Support
  url: https://support.mycrypto.com
created: '2026-07-17'
description: MyCrypto is a free, open-source, client-side interface for managing Ethereum accounts and interacting with the Ethereum blockchain. Founded in 2015, it is a non-custodial wallet — private keys never leave the user's device — supporting hardware wallets, Web3 and browser wallets, and offline transaction signing. In February 2022 MyCrypto was acquired by ConsenSys to consolidate with MetaMask and unify the Web3 wallet experience. MyCrypto ships no public REST API; its developer surface is the open-source application codebase and the JavaScript/TypeScript libraries (eth-scan, ethereum-blockies-base64, asset mappings) published under the MyCryptoHQ GitHub organization.
image: https://raw.githubusercontent.com/MyCryptoHQ/MyCrypto/master/src/assets/images/logo-mycrypto.png
layout: provider
modified: '2026-07-20'
name: MyCrypto
nav: Providers
network: true
overview: 'MyCrypto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wallets, Ethereum, Blockchain, and Cryptocurrency.


  MyCrypto''s developer surface includes documentation, support, and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 19.5
      score: 9.2
      weight: 0.15
    - against: base
      contribution: 7.37
      facet: open_source
      score: 85.0
      weight: 0.1
    base: 11.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.16
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 85.0
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mycrypto/mycrypto-2026-08-07T184516.png
security:
- kind: domain-security
  name: MyCrypto Domain Security
  slug: mycrypto-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: mycrypto
tags:
- Company
- Wallets
- Ethereum
- Blockchain
- Cryptocurrency
- Web3
- Open Source
- Non-custodial
website: https://mycrypto.com
---
