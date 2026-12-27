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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/waypoint-transit/hosts/waypoint-transit-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/waypoint-transit-hosts.yml
- group: other
  href: https://artifacts.apis.io/waypoint-transit/vendors/waypoint-transit-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/waypoint-transit-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.waypointtransit.com/
- group: auth
  href: https://artifacts.apis.io/waypoint-transit/security/waypoint-transit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waypoint-transit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://waypointtransit.com
- group: start
  title: ''
  type: Login
  url: https://app.waypointtransit.com/
created: '2026-12-24'
description: Waypoint Transit (branded Waypoint, waypointtransit.com) is a Y Combinator and Kyber Knight backed company building AI-powered city planning tools for municipalities and planning firms. Its Waypoint Assistant connects planners' data sources (crash reports, GIS layers, transit feeds) and handles geospatial analysis in plain language, corridor studies, development and permit reviews, safety audits, Vision Zero and multimodal analysis. The site announces that Waypoint shut down on December 23, 2026.
image: https://www.waypointtransit.com/images/og-image.png
layout: provider
modified: '2026-12-24'
name: Waypoint Transit
nav: Providers
network: true
overview: 'Waypoint Transit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, City Planning, Transportation, GIS, and Artificial Intelligence.


  Waypoint Transit''s developer surface includes documentation and 5 more developer resources.'
plans:
- name: Waypoint Transit Plans Pricing
  plan_count: 0
  slug: waypoint-transit-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Waypoint Transit Rate Limits
  slug: waypoint-transit-rate-limits
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 13.3
      score: 3.1
      weight: 0.15
    base: 8.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Waypoint Transit Domain Security
  slug: waypoint-transit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: waypoint-transit
tags:
- Company
- City Planning
- Transportation
- GIS
- Artificial Intelligence
- Government
- Urban Planning
website: https://waypointtransit.com
---
