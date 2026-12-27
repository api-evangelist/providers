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
- group: company
  title: ''
  type: Website
  url: https://neuroware.io
- group: company
  title: ''
  type: Blog
  url: https://neuroware.io/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Neuroware-IO
- group: build
  href: https://artifacts.apis.io/neurowareio/packages/neurowareio-packages.yml
  title: ''
  type: Packages
  url: packages/neurowareio-packages.yml
- group: build
  href: https://artifacts.apis.io/neurowareio/packages/neurowareio-packages.yml
  title: ''
  type: SDKs
  url: packages/neurowareio-packages.yml
- group: auth
  href: https://artifacts.apis.io/neurowareio/security/neurowareio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neurowareio-domain-security.yml
created: '2026-07-17'
description: Neuroware is a Malaysia-based blockchain infrastructure provider that has been building distributed-ledger applications since 2010, working with government agencies and regulated fintech operators. Its flagship Cortex platform offers a unified interface for managing multiple blockchains and protocols, powered by private, use-case-customized APIs delivering identity, authentication and role management, distributed data and document storage, custom token generation and analytics, and cryptographic keyless e-wallets. Related products include COKEEPS (regulated digital-asset custody), OVIATO (PassKey-native self-custody wallet infrastructure), and R1 (training and consultancy). Neuroware also created the earlier Blockstrap blockchain application stack and API. No current public, documented API or OpenAPI surface is published; APIs are delivered privately per engagement.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neurowareio.png
layout: provider
modified: '2026-07-20'
name: Neuroware.io
nav: Providers
network: true
overview: 'Neuroware.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Distributed Ledger, Cryptocurrency, and Digital Asset Custody.


  Neuroware.io''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 7.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.53
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neurowareio/neurowareio-2026-08-07T185042.png
security:
- kind: domain-security
  name: Neuroware.io Domain Security
  slug: neurowareio-domain-security
  summary_line: TLSv1.3
slug: neurowareio
tags:
- Company
- Blockchain
- Distributed Ledger
- Cryptocurrency
- Digital Asset Custody
- Wallet Infrastructure
- Fintech
- Web3
website: https://neuroware.io
---
