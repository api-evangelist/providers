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
  href: https://artifacts.apis.io/wonder4/hosts/wonder4-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wonder4-hosts.yml
- group: other
  href: https://artifacts.apis.io/wonder4/vendors/wonder4-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wonder4-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wonder4/security/wonder4-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wonder4-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wonder.com/
- group: company
  title: ''
  type: Newsroom
  url: https://about.wonder.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wonderco/
- group: other
  title: ''
  type: Listing
  url: https://equityzen.com/company/wonder4/
created: '2026-12-25'
description: Wonder is a vertically integrated food technology company founded by Marc Lore. It covers everything from recipe development to kitchen robotics and autonomous delivery. Wonder runs food halls that serve in-house, chef-created and well-known restaurant brands, the Grubhub delivery marketplace, Blue Apron at-home meal kits and the Tastemade food media business, with the goal of becoming a "super app for mealtime". The company is privately held and its pre-IPO shares trade on the EquityZen secondary marketplace (listing slug wonder4). No public developer API or documentation was found during identity profiling.
layout: provider
modified: '2026-12-25'
name: Wonder
nav: Providers
network: true
overview: Wonder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Delivery, Food Technology, Restaurant, and Meal Kit.
random_paper: 27
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.54
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wonder Domain Security
  slug: wonder4-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wonder4
tags:
- Company
- Food Delivery
- Food Technology
- Restaurant
- Meal Kit
- Consumer
- Pre-IPO
website: https://www.wonder.com/
---
