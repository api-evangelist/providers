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
- group: auth
  href: https://artifacts.apis.io/aid-tech/security/aid-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aid-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aid.technology/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aidtechnology
- group: company
  title: ''
  type: Blog
  url: https://medium.com/aid-tech
- group: operate
  title: ''
  type: Support
  url: mailto:info@aid.technology
created: '2026-07-17'
description: AID:Tech is a Dublin-based payments and digital-identity infrastructure company that bridges Web2 and Web3, delivering self-sovereign decentralized identity (DID), KYC/AML verification, digital wallets with virtual cards, and secure payouts for benefits distribution, disaster relief, and financial inclusion. Its products include Kare (benefits and disaster-relief distribution) and Klimify, and its engineering is rooted in blockchain and distributed-ledger technology (Hyperledger Fabric, Openchain, and the bryk/algo DID methods). AID:Tech does not publish a first-party public developer API, OpenAPI specification, or developer portal; its public technical surface is its GitHub organization (DID-method reference implementations, a Circle API SDK, and Kubernetes/Hyperledger tooling) and its Medium engineering blog.
image: https://cdn.prod.website-files.com/63ce95462eb32a416a4535c4/648c57b645c6e8a0ce8d63ed_logo_aidtech.svg
layout: provider
modified: '2026-07-17'
name: AID:Tech
nav: Providers
network: true
overview: 'AID:Tech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Identity, Self-Sovereign Identity, Blockchain, and Payments.


  AID:Tech''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.22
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aid-tech/aid-tech-2026-07-25T195344.png
security:
- kind: domain-security
  name: AID:Tech Domain Security
  slug: aid-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aid-tech
tags:
- Company
- Digital Identity
- Self-Sovereign Identity
- Blockchain
- Payments
- Financial Inclusion
- KYC
website: https://aid.technology/
---
