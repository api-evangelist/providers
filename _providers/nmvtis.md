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
  href: https://artifacts.apis.io/nmvtis/hosts/nmvtis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nmvtis-hosts.yml
- group: other
  href: https://artifacts.apis.io/nmvtis/vendors/nmvtis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nmvtis-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://vehiclehistory.bja.ojp.gov/news
- group: auth
  href: https://artifacts.apis.io/nmvtis/security/nmvtis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nmvtis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vehiclehistory.bja.ojp.gov/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vehiclehistory.bja.ojp.gov/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vehiclehistory.bja.ojp.gov/
coverage:
  checked: '2026-11-16'
  detail: The provider's site only serves HTML pages and no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://vehiclehistory.bja.ojp.gov/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: The National Motor Vehicle Title Information System (NMVTIS) is a U.S. Department of Justice program designed to protect consumers from fraud and unsafe vehicles, prevent the resale of stolen vehicles, and assist law enforcement and state agencies in deterring title fraud. It provides vehicle history reports, annual reports, stakeholder information, and various resources for consumers, law enforcement, and reporting entities.
image: https://vehiclehistory.bja.ojp.gov/sites/vehiclehist/files/styles/max_size/public/images/2023-04/vh%20og%20image.png
layout: provider
modified: '2026-11-16'
name: NMVTIS
nav: Providers
network: true
overview: NMVTIS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Vehicle History, Consumer Protection, Law Enforcement, and Data Reporting.
random_paper: 33
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.26
      facet: regulatory
      mean: 13.3
      score: 11.6
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.15
  coverage:
    artifact_dirs: 6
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NMVTIS Domain Security
  slug: nmvtis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nmvtis
tags:
- Government
- Vehicle History
- Consumer Protection
- Law Enforcement
- Data Reporting
website: https://vehiclehistory.bja.ojp.gov/
---
