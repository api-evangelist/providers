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
  href: https://artifacts.apis.io/hydrogenintelligence/hosts/hydrogenintelligence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hydrogenintelligence-hosts.yml
- group: other
  href: https://artifacts.apis.io/hydrogenintelligence/vendors/hydrogenintelligence-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hydrogenintelligence-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hydrogenintelligence/security/hydrogenintelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hydrogenintelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/hydrogenintelligence
coverage:
  checked: '2026-12-03'
  detail: Domain hydrogenintelligence.com is parked with no site or API documentation, indicating the company does not expose a software API surface.
  evidence:
  - status: 200
    url: https://hydrogenintelligence.com
  reason: not-a-software-company
  state: none
created: '2026-12-03'
description: Hydrogenintelligence is a data‑driven analytics platform focused on providing actionable insights for the hydrogen energy sector. The company aggregates market data, project information, and technology trends to help investors, developers, and policymakers make informed decisions about hydrogen production, distribution, and adoption. By offering APIs that expose structured datasets, Hydrogenintelligence enables developers to integrate real‑time hydrogen market intelligence into applications, dashboards, and research tools.
layout: provider
modified: '2026-12-03'
name: Hydrogenintelligence
nav: Providers
network: true
overview: Hydrogenintelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hydrogen, Energy, Analytics, and Data.
random_paper: 11
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
  coverage:
    artifact_dirs: 5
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
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hydrogenintelligence/hydrogenintelligence-2026-12-08T215552.png
security:
- kind: domain-security
  name: Hydrogenintelligence Domain Security
  slug: hydrogenintelligence-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hydrogenintelligence
tags:
- Company
- Hydrogen
- Energy
- Analytics
- Data
website: https://equityzen.com/company/hydrogenintelligence
---
