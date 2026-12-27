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
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/pbs-systems/llms/pbs-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pbs-systems-llms.txt
- group: agent
  href: https://artifacts.apis.io/pbs-systems/well-known/pbs-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pbs-systems-well-known.yml
- group: other
  href: https://artifacts.apis.io/pbs-systems/hosts/pbs-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pbs-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/pbs-systems/vendors/pbs-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pbs-systems-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.pbssystems.com/news/categories/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.pbssystems.com/news
- group: auth
  href: https://artifacts.apis.io/pbs-systems/security/pbs-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pbs-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pbssystems.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pbssystems.com/dms
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pbssystems.com
- group: operate
  title: ''
  type: Support
  url: https://www.pbssystems.com/support
- group: company
  title: ''
  type: Careers
  url: https://www.pbssystems.com/careers
coverage:
  checked: '2026-11-16'
  detail: PBS Systems provides dealer management software but offers no public developer API or documentation.
  evidence:
  - status: 200
    url: https://www.pbssystems.com/
  reason: no-developer-program
  state: none
created: '2026-11-16'
description: PBS Systems provides an all‑in‑one Dealer Management System (DMS) platform for automotive dealerships, offering modules for accounting, sales, service, parts, CRM, and digital service suite. With over 35 years of innovation, the company delivers flexible, future‑ready solutions to streamline dealership operations, improve customer experience, and support growth across North America.
image: https://static.wixstatic.com/media/97cfbb_a5f281a8e3de4176ab5c5d0f3a6be622%7Emv2.png/v1/fit/w_2500,h_1330,al_c/97cfbb_a5f281a8e3de4176ab5c5d0f3a6be622%7Emv2.png
layout: provider
modified: '2026-11-16'
name: PBS Systems
nav: Providers
network: true
overview: 'PBS Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Dealer Management, DMS, Software, and Canada.


  PBS Systems'' developer surface includes documentation, support, and 10 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 11.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.68
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PBS Systems Domain Security
  slug: pbs-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pbs-systems
tags:
- Automotive
- Dealer Management
- DMS
- Software
- Canada
website: https://pbssystems.com/
---
