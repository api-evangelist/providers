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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Eve Air Mobility services and data
  name: Eve Air Mobility API
  slug: eve-air-mobility-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/eve-holding-nys-evex/well-known/eve-holding-nys-evex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eve-holding-nys-evex-well-known.yml
- group: other
  href: https://artifacts.apis.io/eve-holding-nys-evex/hosts/eve-holding-nys-evex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eve-holding-nys-evex-hosts.yml
- group: other
  href: https://artifacts.apis.io/eve-holding-nys-evex/vendors/eve-holding-nys-evex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eve-holding-nys-evex-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.eveairmobility.com/news
- group: auth
  href: https://artifacts.apis.io/eve-holding-nys-evex/security/eve-holding-nys-evex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eve-holding-nys-evex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eveairmobility.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eveairmobility.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eveairmobility.com/terms-of-service/
created: '2026-12-13'
description: Eve Air Mobility is a company developing electric vertical take‑off and landing (eVTOL) aircraft and air‑traffic‑management services. The firm combines human‑centric design with Embraer’s engineering heritage to create safe, sustainable, and accessible mobility solutions. It offers a portfolio of eVTOL vehicles, operational services, and UATM software, targeting urban air mobility markets worldwide.
layout: provider
modified: '2026-12-13'
name: Eve Air Mobility
nav: Providers
network: true
overview: Eve Air Mobility is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, eVTOL, Air Mobility, Aviation, and Technology.
random_paper: 22
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eve Air Mobility Domain Security
  slug: eve-holding-nys-evex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: eve-holding-nys-evex
tags:
- Company
- eVTOL
- Air Mobility
- Aviation
- Technology
website: https://www.eveairmobility.com
---
