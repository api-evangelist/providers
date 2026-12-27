---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/sakuu/security/sakuu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sakuu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sakuu.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sakuu.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.sakuu.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sakuu.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sakuu.com/privacy
- group: commercial
  href: https://artifacts.apis.io/sakuu/plans/sakuu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sakuu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sakuu/rate-limits/sakuu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sakuu-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/sakuu/privacy/sakuu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sakuu-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: Sakuu sells the Kavian dry-electrode printing machine to battery manufacturers — capital equipment, not software — and its six-page marketing site (Manufacturing, Technology, News, Company, Careers, Contact) has no developer, docs, login or platform section at all; api., developer., docs., app. and portal..sakuu.com do not resolve.
  evidence:
  - status: 404
    url: https://www.sakuu.com/openapi.json
  - status: 404
    url: https://www.sakuu.com/llms.txt
  - status: 404
    url: https://www.sakuu.com/.well-known/agent-card.json
  - status: 404
    url: https://www.sakuu.com/developers
  - status: 404
    url: https://api.github.com/orgs/sakuu
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Sakuu Corporation is a Silicon Valley advanced-manufacturing company that builds commercial-scale printing equipment for the battery and supercapacitor industries. Founded in 2016 as KeraCel and renamed Sakuu in 2021, it develops the Kavian platform — a dry-process electrode printing system that produces cathodes and anodes without solvents or drying ovens, covering NCA, NCM, LFP, LTO, graphite and silicon-graphite chemistries as well as sodium-ion, aluminum-ion and solid-state formulations. Kavian was named a TIME Best Invention of 2024 and a Fast Company World Changing Idea of 2025, and the Kavian 2000 platform is sold to battery makers serving AI data centers, energy storage, two- and three-wheel mobility, aerospace and industrial electrification. Sakuu sells capital equipment and process technology; it does not operate a software product, a developer program, or any public API.
image: https://www.sakuu.com/media/uploads/home/homepage/Open_Graph_Banner.png
layout: provider
modified: '2026-08-26'
name: Sakuu
nav: Providers
network: true
overview: 'Sakuu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Advanced Manufacturing, Batteries, and Energy Storage.


  Sakuu''s developer surface includes engineering blog, support, and 7 more developer resources.'
plans:
- name: Sakuu Plans Pricing
  plan_count: 0
  slug: sakuu-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Sakuu Rate Limits
  slug: sakuu-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 10.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.72
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sakuu/sakuu-2026-09-02T154309.png
security:
- kind: domain-security
  name: Sakuu Domain Security
  slug: sakuu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sakuu
tags:
- Company
- Manufacturing
- Advanced Manufacturing
- Batteries
- Energy Storage
- Materials Science
- Hardware
- Clean Energy
- Industrial Equipment
website: https://www.sakuu.com/
---
