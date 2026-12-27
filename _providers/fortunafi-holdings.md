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
- group: other
  href: https://artifacts.apis.io/fortunafi-holdings/hosts/fortunafi-holdings-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fortunafi-holdings-hosts.yml
- group: other
  href: https://artifacts.apis.io/fortunafi-holdings/vendors/fortunafi-holdings-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fortunafi-holdings-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fortunafi-holdings/security/fortunafi-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortunafi-holdings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fortunafi.com
created: '2026-12-01'
description: Fortunafi Holdings is a fintech company that brings real‑world assets onto blockchain platforms, enabling alternative lending and higher‑yield on‑chain growth for stablecoins and DeFi protocols. Established in 2020, the firm offers liquidity solutions for stablecoin issuers, protocol treasuries, and traditional financial entities, providing both private and public debt products with native minting and redemption across major blockchains. Their mission is to bridge traditional finance and decentralized finance, delivering all‑in‑one liquidity services and expanding stablecoin TVL through innovative on‑chain investment products.
image: https://cdn.prod.website-files.com/638ecd0dfd837966fd76e3b7/6392d866514f6b2430415646_fortunafi_logo_dark.svg
layout: provider
modified: '2026-12-01'
name: Fortunafi Holdings
nav: Providers
network: true
overview: Fortunafi Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Blockchain, DeFi, Stablecoins, and Liquidity.
random_paper: 35
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fortunafi-holdings/fortunafi-holdings-2026-12-08T210533.png
security:
- kind: domain-security
  name: Fortunafi Holdings Domain Security
  slug: fortunafi-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fortunafi-holdings
tags:
- Fintech
- Blockchain
- DeFi
- Stablecoins
- Liquidity
website: https://fortunafi.com
---
