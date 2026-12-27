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
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/sealed/rate-limits/sealed-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sealed-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/sealed/security/sealed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sealed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sealed.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sealed.com/in-the-news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sealed.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sealedinc
- group: start
  title: ''
  type: Login
  url: https://app.sealed.com/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sealed
- group: agent
  href: https://artifacts.apis.io/sealed/llms/sealed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sealed-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sealed/plans/sealed-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sealed-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sealed/privacy/sealed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sealed-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: Sealed ships software (the Sealed Pro contractor platform) but only as an end-user web application — the full 308-URL sitemap for www.sealed.com contains no developer, API, docs or integration page, and the only API-shaped surface is the private authenticated backend behind app.sealed.com whose paths under /api/ answer {"detail":"Not Found"} with interactive docs disabled and no contract published.
  evidence:
  - status: 404
    url: https://www.sealed.com/developers
  - status: 404
    url: https://www.sealed.com/api-docs
  - status: 404
    url: https://www.sealed.com/openapi.json
  - status: 404
    url: https://www.sealed.com/llms.txt
  - status: 404
    url: https://app.sealed.com/api/docs
  - status: 404
    url: https://app.sealed.com/api/openapi.json
  - status: 404
    url: https://www.sealed.com/.well-known/agent-card.json
  - status: 200
    url: https://www.sealed.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: Sealed is a New York-based climate technology company, founded in 2012, whose Sealed Pro platform helps home-improvement contractors sell and finance home weatherization and electrification projects — insulation, air sealing, heat pumps, smart thermostats and heat-pump water heaters. Sealed pairs energy data and analytics with a rebate and incentive engine that qualifies a project at the point of sale, guarantees a minimum rebate amount, files the utility and Inflation Reduction Act (HOMES / HEAR) paperwork on the contractor's behalf, and pays the contractor after installation while Sealed carries the incentive-collection risk. The company began as a direct-to-consumer home energy retrofit provider with the first residential energy-savings guarantee, and relaunched as Sealed Pro, a contractor-facing software platform, working with utilities and state energy offices on measured- and modeled-savings programs.
image: https://www.sealed.com/gcs/sealed-dev.appspot.com/web/sealed-logo.svg
layout: provider
modified: '2026-08-26'
name: Sealed
nav: Providers
network: true
overview: 'Sealed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Energy Efficiency, Climate Tech, and Home Services.


  Sealed''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Sealed Plans Pricing
  plan_count: 0
  slug: sealed-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Sealed Rate Limits
  slug: sealed-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 10.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sealed/sealed-2026-09-02T154630.png
security:
- kind: domain-security
  name: Sealed Domain Security
  slug: sealed-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sealed
tags:
- Company
- Energy
- Energy Efficiency
- Climate Tech
- Home Services
- HVAC
- Electrification
- Rebates
- Incentives
- Contractors
- Utilities
- Weatherization
website: https://www.sealed.com/
---
