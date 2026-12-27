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
  href: https://artifacts.apis.io/freyrenergy/llms/freyrenergy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freyrenergy-llms.txt
- group: agent
  href: https://artifacts.apis.io/freyrenergy/well-known/freyrenergy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freyrenergy-well-known.yml
- group: other
  href: https://artifacts.apis.io/freyrenergy/hosts/freyrenergy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freyrenergy-hosts.yml
- group: other
  href: https://artifacts.apis.io/freyrenergy/vendors/freyrenergy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freyrenergy-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freyrenergy.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://freyrenergy.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FreyrEnergy
- group: auth
  href: https://artifacts.apis.io/freyrenergy/security/freyrenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freyrenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freyrenergy.com
coverage:
  checked: '2026-12-02'
  detail: Freyr Energy website provides no developer documentation or API endpoints.
  evidence:
  - status: 200
    url: https://freyrenergy.com
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: Freyrenergy (Freyr Energy Services Pvt Ltd) is an Indian rooftop solar and EPC company founded in 2014, offering solar panel installation, financing, and maintenance services for residential, commercial, and industrial customers across India. The company operates nationwide with multiple offices, provides a mobile app for solar adoption, and is empanelled with the Ministry of New and Renewable Energy (MNRE). It emphasizes sustainable energy solutions, government subsidies, and end‑to‑end project execution.
layout: provider
modified: '2026-12-02'
name: Freyrenergy
nav: Providers
network: true
overview: Freyrenergy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Rooftop Solar, Solar Installation, Renewable Energy, EPC, and Solar Financing.
random_paper: 2
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 13.2
      score: 9.7
      weight: 0.15
    base: 7.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freyrenergy/freyrenergy-2026-12-08T210848.png
security:
- kind: domain-security
  name: Freyrenergy Domain Security
  slug: freyrenergy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freyrenergy
tags:
- Rooftop Solar
- Solar Installation
- Renewable Energy
- EPC
- Solar Financing
website: https://freyrenergy.com
---
