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
  href: https://artifacts.apis.io/curb-mobility/hosts/curb-mobility-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curb-mobility-hosts.yml
- group: other
  href: https://artifacts.apis.io/curb-mobility/vendors/curb-mobility-vendors.yml
  title: ''
  type: Vendors
  url: vendors/curb-mobility-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.gocurb.com/press
- group: auth
  href: https://artifacts.apis.io/curb-mobility/security/curb-mobility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curb-mobility-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gocurb.com/
- group: company
  title: ''
  type: Blog
  url: https://www.gocurb.com/blog
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.gocurb.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gocurb.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.gocurb.com/support
coverage:
  checked: '2026-11-16'
  detail: Documentation at https://api.way2cloud.gocurb.com/docs/ provides only file listings without a machine‑readable API spec.
  evidence:
  - status: 200
    url: https://api.way2cloud.gocurb.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Curb provides a platform for riders, drivers, and fleet operators to request, pay for, and manage taxi rides. The service offers rider and driver apps, fleet management tools, digital meters, dispatch, and advertising solutions. Curb’s technology enables flexible, on‑demand transportation, supporting both individual drivers and large fleets across many U.S. cities. It also offers business solutions such as e‑fleet management, payment processing, and marketing services for transportation providers.
image: https://cdn.prod.website-files.com/611e89c803b9cf81b119072e/621639c46cc1db00bf0f4b5e_CurbMobility-OpenGraph.JPG
layout: provider
modified: '2026-11-16'
name: Curb Mobility
nav: Providers
network: true
overview: 'Curb Mobility is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Taxi, Ride Hailing, and Fleet Management.


  Curb Mobility''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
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
security:
- kind: domain-security
  name: Curb Mobility Domain Security
  slug: curb-mobility-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: curb-mobility
tags:
- Company
- Mobility
- Taxi
- Ride Hailing
- Fleet Management
website: https://gocurb.com/
---
