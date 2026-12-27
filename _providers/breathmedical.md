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
  href: https://artifacts.apis.io/breathmedical/hosts/breathmedical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/breathmedical-hosts.yml
- group: other
  href: https://artifacts.apis.io/breathmedical/vendors/breathmedical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/breathmedical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/breathmedical/security/breathmedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breathmedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/breathmedical
coverage:
  checked: '2026-10-03'
  detail: No owned website or developer documentation was found; the domain breathmedical.com is for sale.
  evidence:
  - status: 200
    url: https://breathmedical.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: Breathmedical is a healthcare technology company focused on developing innovative respiratory monitoring solutions. The company aims to empower clinicians and patients with real-time data and analytics to improve diagnosis, treatment, and management of respiratory conditions. While currently a stub in the API Evangelist network, Breathmedical plans to expose APIs for device data ingestion, patient monitoring dashboards, and integration with electronic health record systems, fostering a more connected healthcare ecosystem.
layout: provider
modified: '2026-10-03'
name: Breathmedical
nav: Providers
network: true
overview: Breathmedical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Respiratory, Monitoring, and Technology.
random_paper: 29
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.92
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/breathmedical/breathmedical-2026-11-03T122536.png
security:
- kind: domain-security
  name: Breathmedical Domain Security
  slug: breathmedical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: breathmedical
tags:
- Company
- Healthcare
- Respiratory
- Monitoring
- Technology
website: https://equityzen.com/company/breathmedical
---
