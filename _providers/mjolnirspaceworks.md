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
- group: company
  title: ''
  type: Newsroom
  url: https://mjolnir-sw.com/news/
- group: other
  href: https://artifacts.apis.io/mjolnirspaceworks/hosts/mjolnirspaceworks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mjolnirspaceworks-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mjolnirspaceworks/security/mjolnirspaceworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mjolnirspaceworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mjolnir-sw.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mjolnir-sw.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://mjolnir-sw.com/contact/
coverage:
  checked: '2026-12-19'
  detail: Provider's website and API host contain no API documentation or contract files.
  evidence:
  - status: 0
    url: https://api.mjolnir-sw.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Mjolnir SPACEWORKS Co., Ltd. is a Japanese aerospace company developing hybrid rocket engines and weld‑less fuel tanks for mass‑production of launch vehicles. The firm aims to make space access as common as automobile travel, leveraging automotive‑scale manufacturing techniques. It provides product information, technology details, and news, but currently offers no public API documentation or machine‑readable specifications.
image: https://mjolnir-sw.com/wp-content/uploads/2023/07/msw-ogp-1.png
layout: provider
modified: '2026-12-16'
name: Mjolnirspaceworks
nav: Providers
network: true
overview: Mjolnirspaceworks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Hybrid Rockets, Space Technology, and Japan.
random_paper: 13
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.32
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.6
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mjolnirspaceworks Domain Security
  slug: mjolnirspaceworks-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mjolnirspaceworks
tags:
- Company
- Aerospace
- Hybrid Rockets
- Space Technology
- Japan
website: https://mjolnir-sw.com
---
