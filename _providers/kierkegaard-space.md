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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/kierkegaard-space/hosts/kierkegaard-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kierkegaard-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/kierkegaard-space/vendors/kierkegaard-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kierkegaard-space-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/David-glitc
- group: company
  title: ''
  type: Blog
  url: https://kierkegaard.space/blog/
- group: auth
  href: https://artifacts.apis.io/kierkegaard-space/security/kierkegaard-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kierkegaard-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kierkegaard.space/
coverage:
  checked: '2026-11-13'
  detail: The provider is a personal consulting site with no public API documentation or contracts.
  evidence:
  - status: 200
    url: https://kierkegaard.space/
  reason: not-a-software-company
  state: none
created: '2026-11-13'
description: David Pere is an AI agents and trading systems engineer offering consulting, development, and product services for crypto venues, funds, and fintech teams. He builds AI agents, risk models, execution infrastructure, and trading systems across Solana, Ethereum, Base, and Arbitrum, providing SDKs, risk gating, and market-data replay tools. His work includes the Zinger Core for Polymarket, ATOMIC terminal, and ChessOnChain products, with a focus on secure, replay‑first trading automation.
image: https://kierkegaard.space/david-pere-grain.png
layout: provider
modified: '2026-11-13'
name: David Pere
nav: Providers
network: true
overview: 'David Pere is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trading, Cryptocurrency, Consulting, and Engineering.


  David Pere''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.94
      facet: regulatory
      mean: 20.6
      score: 1.0
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.96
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kierkegaard-space/kierkegaard-space-2026-12-08T222739.png
security:
- kind: domain-security
  name: David Pere Domain Security
  slug: kierkegaard-space-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kierkegaard-space
tags:
- Artificial Intelligence
- Trading
- Cryptocurrency
- Consulting
- Engineering
website: https://kierkegaard.space/
---
