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
api_count: 1
apis:
- description: Wick.Pics provides a community‑driven ecosystem on PulseChain with decentralized tools, marketplaces, and interactive experiences.
  name: Wick Pics API
  slug: wick-pics-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/wick-pics/llms/wick-pics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wick-pics-llms.txt
- group: other
  href: https://artifacts.apis.io/wick-pics/hosts/wick-pics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wick-pics-hosts.yml
- group: other
  href: https://artifacts.apis.io/wick-pics/vendors/wick-pics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wick-pics-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://wick.pics/news
- group: auth
  href: https://artifacts.apis.io/wick-pics/security/wick-pics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wick-pics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wick.pics/
- group: docs
  title: ''
  type: Documentation
  url: https://sites.wick.pics
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://wick.pics/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WICK.PICS is a community‑driven ecosystem on PulseChain that offers a suite of decentralized tools, marketplaces, and interactive experiences. It hosts a directory of over 50 community‑built sites, including token bridges, NFT marketplaces, gaming worlds, AI utilities, and merch stores. The platform emphasizes autonomous operation, on‑chain transparency, and open participation, providing users with swap helpers, token pair analytics, and a vibrant social hub for creators and traders.
image: https://wick.pics/og.png?v=1
layout: provider
modified: '2026-11-28'
name: WICK.PICS
nav: Providers
network: true
overview: 'WICK.PICS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Community, Decentralized, Pulse Chain, Marketplace, and Gaming.


  WICK.PICS''s developer surface includes documentation and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance:
    mcp: unknown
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
  name: WICK.PICS Domain Security
  slug: wick-pics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wick-pics
tags:
- Community
- Decentralized
- Pulse Chain
- Marketplace
- Gaming
website: https://wick.pics/
---
