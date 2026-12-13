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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/linhuiba/hosts/linhuiba-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linhuiba-hosts.yml
- group: other
  href: https://artifacts.apis.io/linhuiba/vendors/linhuiba-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linhuiba-vendors.yml
- group: auth
  href: https://artifacts.apis.io/linhuiba/security/linhuiba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linhuiba-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/linhuiba
created: '2026-12-05'
description: Linhuiba, operating as Hangzhou Linhuiba Network Technology Co., Ltd., is a Chinese platform focused on offline commercial space leasing. It provides brands with data‑driven location services for pop‑up stores, ground‑level promotions, and unmanned retail equipment deployment. The service aggregates over 20,000 venues across malls, office buildings, CBDs, schools, and transit hubs, covering more than 1.6 million square meters in over 50 cities.
layout: provider
modified: '2026-12-05'
name: Linhuiba
nav: Providers
network: true
overview: Linhuiba is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 4
score:
  band: minimal
  composite: 1.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.31
  coverage:
    artifact_dirs: 5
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
    - owner: catalog
      reason: venue_as_website
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linhuiba/linhuiba-2026-12-08T224813.png
security:
- kind: domain-security
  name: Linhuiba Domain Security
  slug: linhuiba-domain-security
  summary_line: TLSv1.3 · DMARC
slug: linhuiba
tags:
- Company
website: https://equityzen.com/company/linhuiba
---
