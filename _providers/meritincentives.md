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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Merit Incentives provides loyalty, points exchange, and rewards platform APIs (details not publicly machine‑readable).
  name: Merit Incentives API
  slug: merit-incentives-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/meritincentives/hosts/meritincentives-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meritincentives-hosts.yml
- group: other
  href: https://artifacts.apis.io/meritincentives/vendors/meritincentives-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meritincentives-vendors.yml
- group: auth
  href: https://artifacts.apis.io/meritincentives/security/meritincentives-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meritincentives-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meritincentives.com/
coverage:
  checked: '2026-12-19'
  detail: Main site and LMS pages require JavaScript rendering, blocking access to machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://meritincentives.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: 'Meritincentives is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-15'
name: Meritincentives
nav: Providers
network: true
overview: Meritincentives is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 25
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.94
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Meritincentives Domain Security
  slug: meritincentives-domain-security
  summary_line: TLSv1.3 · DMARC
slug: meritincentives
tags:
- Company
website: https://meritincentives.com/
---
