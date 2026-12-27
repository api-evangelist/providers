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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/calisen/llms/calisen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calisen-llms.txt
- group: agent
  href: https://artifacts.apis.io/calisen/well-known/calisen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calisen-well-known.yml
- group: other
  href: https://artifacts.apis.io/calisen/hosts/calisen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calisen-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.calisen.com/knowledge-hub/news
- group: auth
  href: https://artifacts.apis.io/calisen/security/calisen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calisen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.calisen.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.calisen.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.calisen.com/terms-conditions
- group: company
  title: ''
  type: Blog
  url: https://www.calisen.com/knowledge-hub/blogs
coverage:
  checked: '2026-12-13'
  detail: Calisen provides energy services and smart metering but does not expose a public API.
  evidence:
  - status: 404
    url: https://www.calisen.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-12'
description: Calisen delivers smart metering, data services, and renewable energy solutions, helping build a smarter, more sustainable energy future for utilities and consumers across the UK. The company provides end‑to‑end asset management, financing, and installation of smart meters, supporting gas, electricity and water markets with innovative technology and customer‑focused services.
layout: provider
modified: '2026-12-12'
name: Calisen
nav: Providers
network: true
overview: 'Calisen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Smart Metering, Data Services, Renewable Energy, and United Kingdom.


  Calisen''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 13.2
      score: 12.1
      weight: 0.15
    base: 9.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Calisen Domain Security
  slug: calisen-domain-security
  summary_line: TLSv1.3 · DMARC
slug: calisen
tags:
- Energy
- Smart Metering
- Data Services
- Renewable Energy
- United Kingdom
website: https://www.calisen.com
---
