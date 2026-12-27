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
  href: https://artifacts.apis.io/parallax/security/parallax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parallax-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://www.withparallax.com
created: '2026-07-17'
description: Parallax is a stablecoin-powered cross-border and B2B payments platform founded by Mika Reyes (CEO) and Alex Kuang (CTO) to remove the friction, delays, and opaque fees from international money movement across the roughly $21 trillion cross-border payments market. Serving freelancers, remote workers, and businesses in 150+ countries, Parallax let recipients get paid near-instantly in USDC, hold balances in a self-custodied wallet, and withdraw to local currency, while its first B2B product streamlined web3 companies' payables and receivables from vendor onboarding and approvals through payout and accounting. The company raised a $4.5M seed round backed by General Catalyst, Dragonfly, Circle, and gumi Cryptos Capital. Parallax was acquired by crypto wallet company Phantom, and the standalone Parallax app wound down on September 18, 2025.
image: https://raw.githubusercontent.com/api-evangelist/parallax/refs/heads/main/apis.yml
layout: provider
modified: '2026-07-20'
name: Parallax
nav: Providers
network: true
overview: Parallax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Cross-Border Payments, Stablecoins, and Cryptocurrency.
random_paper: 13
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.9
  coverage:
    artifact_dirs: 3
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 1.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parallax/parallax-2026-10-11T191612.png
security:
- kind: domain-security
  name: Parallax Domain Security
  slug: parallax-domain-security
  summary_line: TLSv1.3
slug: parallax
tags:
- Company
- Payments
- Cross-Border Payments
- Stablecoins
- Cryptocurrency
- Fintech
- Remittances
- B2B Payments
website: https://www.withparallax.com
---
