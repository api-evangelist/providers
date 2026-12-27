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
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/locana/well-known/locana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/locana-well-known.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trccompanies.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.trccompanies.com/news-and-insights-category/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.trccompanies.com/about/leadership/
- group: other
  href: https://artifacts.apis.io/locana/hosts/locana-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/locana-hosts.yml
- group: other
  href: https://artifacts.apis.io/locana/vendors/locana-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/locana-vendors.yml
- group: auth
  href: https://artifacts.apis.io/locana/security/locana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/locana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://locana.co
coverage:
  checked: '2026-12-21'
  detail: The Locana brand is part of TRC Companies and its site provides only service information with no API reference or specs.
  evidence:
  - status: 200
    url: https://www.trccompanies.com/services/intelligent-grid-solutions/
  reason: not-a-software-company
  state: none
created: '2026-12-06'
description: TRC Companies, now a member of WSP, provides smart grid solutions and related consulting, engineering, and digital services to utilities, energy providers, transportation, government, and other infrastructure customers. Its offerings include advanced metering infrastructure, AI‑driven analytics, IT/OT advisory, and modern cloud and geospatial solutions designed to modernize operations, lower costs, and improve efficiency.
image: https://www.trccompanies.com/wp-content/uploads/2024/12/GettyImages-905106562-1024x683.jpg
layout: provider
modified: '2026-12-06'
name: Locana
nav: Providers
network: true
overview: Locana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Smart Grid, Utilities, Energy, Consulting, and Engineering.
random_paper: 22
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 13.2
      score: 9.7
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.7
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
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
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/locana/locana-2026-12-08T225127.png
security:
- kind: domain-security
  name: Locana Domain Security
  slug: locana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: locana
tags:
- Smart Grid
- Utilities
- Energy
- Consulting
- Engineering
website: https://locana.co
---
