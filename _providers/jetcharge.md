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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/jetcharge/llms/jetcharge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jetcharge-llms.txt
- group: auth
  href: https://artifacts.apis.io/jetcharge/well-known/jetcharge-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jetcharge-support-security.txt
- group: auth
  href: https://artifacts.apis.io/jetcharge/well-known/jetcharge-service-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jetcharge-service-security.txt
- group: agent
  href: https://artifacts.apis.io/jetcharge/well-known/jetcharge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jetcharge-well-known.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.jetcharge.com.au/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jetcharge.com.au/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.jetcharge.com.au
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jetcharge.com.au/
- group: other
  title: ''
  type: Leadership
  url: https://jetcharge.com.au/leadership/
- group: company
  title: ''
  type: Blog
  url: https://jetcharge.com.au/blog/
- group: other
  href: https://artifacts.apis.io/jetcharge/hosts/jetcharge-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jetcharge-hosts.yml
- group: other
  href: https://artifacts.apis.io/jetcharge/vendors/jetcharge-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jetcharge-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jetcharge/security/jetcharge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jetcharge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jetcharge.com.au
created: '2026-12-04'
description: JET Charge provides commercial electric vehicle (EV) charging solutions in Australia and New Zealand, offering hardware, software, and services for workplaces, public sites, apartments, and employee homes. It serves fleets, councils, property developers, logistics, bus operators, dealers, owners corporations, and electrical contractors.
image: https://jetcharge.com.au/wp-content/uploads/2024/06/JET-Charge-Brandmark-RGB-On-White-1.png
layout: provider
modified: '2026-12-04'
name: Jetcharge
nav: Providers
network: true
overview: 'Jetcharge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include EV Charging, Workplace Charging, Public Charging, Apartment Charging, and Fleet Charging.


  Jetcharge''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 13.2
      score: 14.5
      weight: 0.15
    base: 14.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.8
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jetcharge/jetcharge-2026-12-08T221720.png
security:
- kind: domain-security
  name: Jetcharge Domain Security
  slug: jetcharge-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jetcharge
tags:
- EV Charging
- Workplace Charging
- Public Charging
- Apartment Charging
- Fleet Charging
- Charging Management Software
- Operations & Maintenance
website: https://www.jetcharge.com.au
---
