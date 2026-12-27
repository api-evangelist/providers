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
  href: https://artifacts.apis.io/sorgenia/llms/sorgenia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sorgenia-llms.txt
- group: other
  href: https://artifacts.apis.io/sorgenia/hosts/sorgenia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sorgenia-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sorgenia.it/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://areaclienti.sorgenia.it/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sorgenia
- group: auth
  href: https://artifacts.apis.io/sorgenia/security/sorgenia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sorgenia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sorgenia.it
created: '2026-12-14'
description: Sorgenia S.p.A. is an Italian energy company providing electricity, gas, and renewable energy solutions to residential and business customers. With over 25 years of experience, it offers fixed‑price plans, green electricity from solar sources, and digital tools for managing consumption and billing. The company emphasizes sustainability, customer service, and innovative tariffs, positioning itself as a leading utility provider in Italy.
image: https://www.sorgenia.it/sites/default/themes/sorgenia/assets/images/sorgenia-card.jpg
layout: provider
modified: '2026-12-14'
name: Sorgenia
nav: Providers
network: true
overview: Sorgenia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Utilities, Italy, and Renewables.
random_paper: 16
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    base: 9.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.99
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sorgenia Domain Security
  slug: sorgenia-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sorgenia
tags:
- Company
- Energy
- Utilities
- Italy
- Renewables
website: https://sorgenia.it
---
