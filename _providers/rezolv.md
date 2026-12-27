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
- group: agent
  href: https://artifacts.apis.io/rezolv/llms/rezolv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rezolv-llms.txt
- group: other
  href: https://artifacts.apis.io/rezolv/hosts/rezolv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rezolv-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rezolv.energy/wp-content/uploads/2022/09/Privacy-Policy.pdf
- group: company
  title: ''
  type: Newsroom
  url: https://rezolv.energy/category/news/
- group: other
  title: ''
  type: Leadership
  url: https://rezolv.energy/team/
- group: auth
  href: https://artifacts.apis.io/rezolv/security/rezolv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rezolv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rezolv.energy
coverage:
  checked: '2026-12-14'
  detail: Rezolv Energy provides renewable power services and does not expose a public API; attempts to fetch OpenAPI specs returned 404 pages.
  evidence:
  - status: 404
    url: https://rezolv.energy/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-14'
description: Rezolv Energy is an independent renewable energy producer delivering clean power at stable, long‑term prices for industrial and commercial customers across Europe. Backed by Actis and Mubadala, the company operates, constructs and develops wind, solar and battery storage projects, with a portfolio exceeding 2 GW of capacity. It facilitates corporate Power Purchase Agreements (PPAs) to help businesses meet sustainability goals, and publishes project updates, news, and resources through its website.
layout: provider
modified: '2026-12-14'
name: Rezolv
nav: Providers
network: true
overview: Rezolv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Renewable Energy, Clean Power, Corporate PPAs, Sustainability, and Europe.
random_paper: 34
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 13.2
      score: 5.5
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.09
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rezolv Domain Security
  slug: rezolv-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: rezolv
tags:
- Renewable Energy
- Clean Power
- Corporate PPAs
- Sustainability
- Europe
website: https://rezolv.energy
---
