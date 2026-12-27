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
  href: https://artifacts.apis.io/xos-trucks-nas-xos/hosts/xos-trucks-nas-xos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xos-trucks-nas-xos-hosts.yml
- group: other
  href: https://artifacts.apis.io/xos-trucks-nas-xos/vendors/xos-trucks-nas-xos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xos-trucks-nas-xos-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xostrucks.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xostrucks.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.xostrucks.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.xostrucks.com/
- group: auth
  href: https://artifacts.apis.io/xos-trucks-nas-xos/security/xos-trucks-nas-xos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xos-trucks-nas-xos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xostrucks.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://investors.xostrucks.com/mcp
  - status: 200
    url: https://xostrucks.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Xos Trucks Nas Xos is a provider of commercial fleet electrification solutions, offering electric trucks and related services. The company focuses on sustainable transportation, integrating advanced battery technology, telematics, and fleet management software to help businesses transition to zero-emission vehicles. Their platform includes vehicle specifications, charging infrastructure guidance, and support for regulatory compliance, aiming to reduce carbon footprints and operational costs for fleet operators.
image: http://static1.squarespace.com/static/6334c9da00f79124428d327f/t/66d78a3df06ddc7b0b3cc840/1765491761445/XOS_wm_black_rev_WEB.jpg?format=1500w
layout: provider
modified: '2026-12-14'
name: Xos Trucks Nas Xos
nav: Providers
network: true
overview: 'Xos Trucks Nas Xos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Electric Vehicles, Fleet Electrification, Commercial Trucks, Energy Storage, and Charging Infrastructure.


  Xos Trucks Nas Xos'' developer surface includes engineering blog, documentation, and 6 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 13.2
      score: 8.6
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.85
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xos Trucks Nas Xos Domain Security
  slug: xos-trucks-nas-xos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xos-trucks-nas-xos
tags:
- Electric Vehicles
- Fleet Electrification
- Commercial Trucks
- Energy Storage
- Charging Infrastructure
- Government Fleet
website: https://xostrucks.com
---
