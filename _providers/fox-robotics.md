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
- description: API for Fox Robotics autonomous forklift solutions
  name: Fox Robotics API
  slug: fox-robotics-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/fox-robotics/hosts/fox-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fox-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/fox-robotics/vendors/fox-robotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fox-robotics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foxrobotics.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foxrobotics.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://foxrobotics.com/media
- group: company
  title: ''
  type: Blog
  url: https://foxrobotics.com/blog
- group: auth
  href: https://artifacts.apis.io/fox-robotics/security/fox-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fox-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foxrobotics.com/
created: '2026-12-02'
description: Fox Robotics provides autonomous forklift solutions that automate loading and unloading of pallets and trailers. Their FoxBot ATL forklift combines robotics, machine learning, and optimization to increase warehouse efficiency, reduce labor costs, and improve safety. The company targets logistics and supply‑chain operations, offering a plug‑and‑play system that requires no IT or WMS integration and can be installed in an hour.
image: https://foxrobotics.com/hubfs/foxrobotics_featuredImage.jpg
layout: provider
modified: '2026-12-02'
name: Fox Robotics
nav: Providers
network: true
overview: 'Fox Robotics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Automation, Logistics, Warehouse, and Forklift.


  Fox Robotics'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.93
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fox-robotics/fox-robotics-2026-12-08T210624.png
security:
- kind: domain-security
  name: Fox Robotics Domain Security
  slug: fox-robotics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fox-robotics
tags:
- Robotics
- Automation
- Logistics
- Warehouse
- Forklift
website: https://foxrobotics.com/
---
