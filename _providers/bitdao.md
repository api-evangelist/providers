---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.bitdao.io/'', ''status'': 301, ''note'': ''declared website redirects to https://www.mantle.xyz/ — a different registrable domain (bitdao.io -> mantle.xyz), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://www.bitdao.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bitdao.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitdao-io
- group: agent
  href: https://artifacts.apis.io/bitdao/llms/bitdao-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitdao-llms.txt
- group: auth
  href: https://artifacts.apis.io/bitdao/security/bitdao-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitdao-domain-security.yml
created: '2026-07-17'
description: 'BitDAO is a decentralized autonomous organization (DAO) launched in 2021 to fund and govern the growth of decentralized finance and the broader on-chain economy, with decisions made by holders of the BIT governance token. BitDAO incubated Mantle Network, an Ethereum Layer 2 scaling solution, and in 2023 the BIT token merged into MNT as the project rebranded to Mantle; bitdao.io now redirects to mantle.xyz. BitDAO publishes governance, tokenomics, and litepaper documentation rather than a developer REST API. Sector: crypto.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitdao.png
layout: provider
modified: '2026-07-18'
name: BitDAO
nav: Providers
network: true
overview: 'BitDAO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DAO, Governance, and DeFi.


  BitDAO''s developer surface includes documentation and 4 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 8.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitdao/bitdao-2026-07-25T203141.png
security:
- kind: domain-security
  name: BitDAO Domain Security
  slug: bitdao-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bitdao
tags:
- Company
- Cryptocurrency
- DAO
- Governance
- DeFi
- Blockchain
- Layer 2
- Ethereum
website: https://www.bitdao.io/
---
