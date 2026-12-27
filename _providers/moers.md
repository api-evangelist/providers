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
  href: https://artifacts.apis.io/moers/hosts/moers-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moers-hosts.yml
- group: other
  href: https://artifacts.apis.io/moers/vendors/moers-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moers-vendors.yml
- group: auth
  href: https://artifacts.apis.io/moers/security/moers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/moers/
coverage:
  checked: '2026-12-16'
  detail: The company's website is under construction with no developer documentation or API references.
  evidence:
  - status: 200
    url: https://www.moers.net
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Moers is a developer of haptic sports games and immersive entertainment experiences. Founded in 2014, the company creates tangible game systems based on sports simulators, music simulation, and mini‑games that let users engage in physical‑activity‑like play. Moors operates in the artificial‑intelligence, software, data and analytics sectors, offering next‑generation tangible games for entertainment and training purposes. The firm is listed on EquityZen, where investors can view its valuation, cap table, financials, and other corporate information.
layout: provider
modified: '2026-12-16'
name: Moers
nav: Providers
network: true
overview: Moers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Haptic, Artificial Intelligence, and Entertainment.
random_paper: 30
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.59
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moers Domain Security
  slug: moers-domain-security
  summary_line: TLSv1.3 · DMARC
slug: moers
tags:
- Company
- Gaming
- Haptic
- Artificial Intelligence
- Entertainment
website: https://equityzen.com/company/moers/
---
