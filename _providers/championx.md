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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/championx/security/championx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/championx-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/championx/security/championx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/championx-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/we-are-championx
- group: company
  title: ''
  type: Website
  url: https://www.championx.com
- group: start
  title: ''
  type: CustomerPortal
  url: https://www.championx.com/customer-portals
created: '2026-05-04'
description: ChampionX provides oilfield and gas technology solutions, including chemical technologies, artificial lift systems, digital monitoring platforms, and emissions monitoring equipment. The company serves upstream and midstream operators around the world. ChampionX does not publish a public developer API portal.
layout: provider
modified: '2026-05-04'
name: ChampionX
nav: Providers
network: true
overview: ChampionX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Oil and Gas, Oilfield Services, Chemical Technologies, and Industrial.
random_paper: 7
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 13.2
      score: 14.1
      weight: 0.15
    base: 5.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.3
  coverage:
    artifact_dirs: 3
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 9.5
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/championx/championx-2026-06-20T174207.png
security:
- kind: domain-security
  name: ChampionX Domain Security
  slug: championx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ChampionX Vulnerability Disclosure
  slug: championx-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: championx
tags:
- Energy
- Oil and Gas
- Oilfield Services
- Chemical Technologies
- Industrial
website: https://www.championx.com
---
