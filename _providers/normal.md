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
- description: Parametric CAD and design review for hardware teams
  name: Normal API
  slug: normal-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/normal/well-known/normal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/normal-security.txt
- group: agent
  href: https://artifacts.apis.io/normal/well-known/normal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/normal-well-known.yml
- group: other
  href: https://artifacts.apis.io/normal/hosts/normal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/normal-hosts.yml
- group: other
  href: https://artifacts.apis.io/normal/vendors/normal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/normal-vendors.yml
- group: auth
  href: https://artifacts.apis.io/normal/security/normal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/normal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-17'
  detail: Normal's website provides no developer documentation or API reference pages, and no machine-readable contracts were discovered.
  evidence:
  - status: 200
    url: https://normal.ai/
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Nasdaq Private Market provides a platform for buying and selling private company stock, offering liquidity programs such as tender offers and buybacks for employees and shareholders. It also delivers data and intelligence on private market pricing, a patented settlement engine for faster trade clearance, and capital solutions that connect private companies with institutional investors for primary and secondary fundraising.
layout: provider
modified: '2026-12-17'
name: Normal
nav: Providers
network: true
overview: Normal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Liquidity Programs, Pre-IPO Trading, Private Market Data, Settlement Technology, and Capital Solutions.
random_paper: 9
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 7.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.65
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 6.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Normal Domain Security
  slug: normal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: normal
tags:
- Liquidity Programs
- Pre-IPO Trading
- Private Market Data
- Settlement Technology
- Capital Solutions
- Institutional Investors
website: https://www.nasdaqprivatemarket.com/
---
