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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/trovastorage-it/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/trovastorage-it/llms/trovastorage-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trovastorage-it-llms.txt
- group: other
  href: https://artifacts.apis.io/trovastorage-it/hosts/trovastorage-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trovastorage-it-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://trovastorage.it/login
- group: auth
  href: https://artifacts.apis.io/trovastorage-it/security/trovastorage-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trovastorage-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trovastorage.it/
- group: company
  title: ''
  type: Blog
  url: https://trovastorage.it/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trovastorage.it/termini
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trovastorage.it/privacy
- group: operate
  title: ''
  type: Support
  url: https://trovastorage.it/per-operatori
created: '2026-11-27'
description: TrovaStorage is an Italian self‑storage platform that aggregates data from over 175 storage centers across 113 cities. It helps users find, compare, and request quotes from multiple operators, offering free, non‑binding estimates. The service also provides tools for operators to list their facilities and manage inquiries. TrovaStorage emphasizes transparent pricing, up‑to‑date public data sources, and a user‑friendly interface for both renters and storage providers.
image: https://trovastorage.it/static/og-image.png?v=681b3fa81038
layout: provider
modified: '2026-11-27'
name: TrovaStorage
nav: Providers
network: true
overview: 'TrovaStorage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Storage, Self Storage, Italy, Real Estate, and Logistics.


  TrovaStorage''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.92
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 12.9
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TrovaStorage Domain Security
  slug: trovastorage-it-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trovastorage-it
tags:
- Storage
- Self Storage
- Italy
- Real Estate
- Logistics
website: https://trovastorage.it/
---
