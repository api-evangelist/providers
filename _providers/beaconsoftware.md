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
  href: https://artifacts.apis.io/beaconsoftware/hosts/beaconsoftware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beaconsoftware-hosts.yml
- group: other
  href: https://artifacts.apis.io/beaconsoftware/vendors/beaconsoftware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beaconsoftware-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beaconholdings.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beaconholdings.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.beaconholdings.com/news
- group: auth
  href: https://artifacts.apis.io/beaconsoftware/security/beaconsoftware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beaconsoftware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beaconholdings.com
coverage:
  checked: '2026-12-10'
  detail: Beacon Holdings is an investment firm with no public API surface.
  evidence:
  - status: 200
    url: https://www.beaconholdings.com
  reason: not-a-software-company
  state: none
created: '2026-12-10'
description: Beacon provides a centralized platform that acquires and grows essential businesses, empowering founders with technology and expertise to better serve their customers. The company focuses on essential technology solutions for essential businesses, offering tools for growth, operational efficiency, and strategic support across various industries.
image: https://www.beaconholdings.com/opengraph-image.png?opengraph-image.3tj0rhll88yye.png
layout: provider
modified: '2026-12-10'
name: Beacon
nav: Providers
network: true
overview: Beacon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Technology, Platform, Growth, Founders, and Essential Business.
random_paper: 11
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.74
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Beacon Domain Security
  slug: beaconsoftware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beaconsoftware
tags:
- Technology
- Platform
- Growth
- Founders
- Essential Business
website: https://beaconholdings.com
---
