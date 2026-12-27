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
  href: https://artifacts.apis.io/heroesports/hosts/heroesports-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heroesports-hosts.yml
- group: auth
  href: https://artifacts.apis.io/heroesports/security/heroesports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heroesports-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heroesports.com
coverage:
  checked: '2026-12-13'
  detail: The public website loads content via JavaScript, preventing machine‑readable discovery of API specifications.
  evidence:
  - status: 200
    url: https://heroesports.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Hero Esports is Asia's leading esports company, organising over 7,000 esports competitions annually and captivating more than 800 million fans worldwide. It offers integrated esports solutions, production services, and runs major leagues across titles like League of Legends and PUBG. The company employs over 1,300 staff dedicated to esports and operates venues across Asia, delivering thousands of broadcast hours each year.
image: https://vspo-official-cdn.heroesports.com/vspo-official/frontend/share-img.png
layout: provider
modified: '2026-12-13'
name: Hero Esports
nav: Providers
network: true
overview: Hero Esports is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Esports, Gaming, Asia, Live Broadcast, and Tournament.
random_paper: 14
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hero Esports Domain Security
  slug: heroesports-domain-security
  summary_line: TLSv1.3
slug: heroesports
tags:
- Esports
- Gaming
- Asia
- Live Broadcast
- Tournament
website: https://heroesports.com
---
