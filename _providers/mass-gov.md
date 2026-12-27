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
  href: https://artifacts.apis.io/mass-gov/hosts/mass-gov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mass-gov-hosts.yml
- group: other
  href: https://artifacts.apis.io/mass-gov/vendors/mass-gov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mass-gov-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mass-gov/security/mass-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mass-gov-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mass.gov/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.mass.gov/mcp
  - status: 403
    url: https://www.mass.gov/
  reason: no-developer-program
  state: none
created: '2026-11-09'
description: The Commonwealth of Massachusetts is the state government of the U.S. Commonwealth of Massachusetts, providing a wide range of public services, information, and digital resources to residents, businesses, and visitors. Its online presence offers access to data sets, APIs, and portals for transportation, health, public safety, licensing, and more, reflecting the state’s commitment to transparency, open data, and citizen engagement across numerous domains and initiatives.
layout: provider
modified: '2026-11-09'
name: Commonwealth of Massachusetts
nav: Providers
network: true
overview: Commonwealth of Massachusetts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Massachusetts, Public Data, and Open Data.
random_paper: 13
score:
  band: minimal
  composite: 2.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.07
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mass-gov/mass-gov-2026-12-08T230301.png
security:
- kind: domain-security
  name: Commonwealth of Massachusetts Domain Security
  slug: mass-gov-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: mass-gov
tags:
- Government
- Massachusetts
- Public Data
- Open Data
website: https://www.mass.gov/
---
