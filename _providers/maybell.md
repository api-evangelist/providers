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
  url: https://www.maybellquantum.com/news
- group: other
  href: https://artifacts.apis.io/maybell/hosts/maybell-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/maybell-hosts.yml
- group: other
  href: https://artifacts.apis.io/maybell/vendors/maybell-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/maybell-vendors.yml
- group: auth
  href: https://artifacts.apis.io/maybell/security/maybell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maybell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maybellquantum.com
coverage:
  checked: '2026-12-21'
  detail: Maybell's website provides no API documentation or developer portal.
  evidence:
  - status: 200
    url: https://maybellquantum.com
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Maybell designs and manufactures dilution refrigerators for the quantum industry, offering models such as the Fast Fridge, the Fridge, the Fridge+, and the Big Fridge. It also provides wiring solutions, HTS and LTS magnets, and custom shielding accessories for laboratory use. All products are made in Denver, Colorado and are intended for research labs that need reliable, low‑temperature cryogenic infrastructure.
image: https://cdn.prod.website-files.com/683e54374dd7ad1332af2db7/68bb716a2f6ae71bb56d67ea_maybell-og-img.png
layout: provider
modified: '2026-12-15'
name: Maybell
nav: Providers
network: true
overview: Maybell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include dilution refrigerators, quantum infrastructure, Cryogenics, and Magnets.
random_paper: 22
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.18
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.6
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.6
  provenance:
    mcp: derived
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
  name: Maybell Domain Security
  slug: maybell-domain-security
  summary_line: TLSv1.3 · HSTS
slug: maybell
tags:
- dilution refrigerators
- quantum infrastructure
- Cryogenics
- Magnets
website: https://maybellquantum.com
---
