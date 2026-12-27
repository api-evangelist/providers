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
- group: auth
  href: https://artifacts.apis.io/247solar/security/247solar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/247solar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://247solar.com/
- group: company
  title: ''
  type: About
  url: https://247solar.com/about/
- group: company
  title: ''
  type: Blog
  url: https://247solar.com/solar-insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://247solar.com/feed/
- group: operate
  title: ''
  type: ContactUs
  url: https://247solar.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://247solar.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://247solar.com/privacy-policy/
- group: other
  title: ''
  type: Solutions
  url: https://247solar.com/sustainable-solar-solutions-products/
- group: company
  title: ''
  type: InvestorRelations
  url: https://247solar.com/our-investors/
- group: company
  title: ''
  type: Careers
  url: https://247solar.com/solar-energy-careers/
coverage:
  checked: '2026-09-05'
  detail: 247Solar sells concentrated-solar-power plants, Heat2Power turbines and HeatStore thermal storage as capital equipment and power purchase agreements, so there is no software product to put an API on; the only machine-readable surface on 247solar.com is the stock WordPress core REST API at /wp-json, whose 404 routes are entirely CMS plugin namespaces (Divi, Yoast, Wordfence, Newfold, Contact Form 7) and not a 247Solar product.
  evidence:
  - status: 404
    url: https://247solar.com/openapi.json
  - status: 404
    url: https://247solar.com/.well-known/agent-card.json
  - status: 404
    url: https://247solar.com/llms.txt
  - status: 200
    url: https://247solar.com/wp-json
  - status: 404
    url: https://api.github.com/users/247solar
  - status: 200
    url: https://247solar.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-09-05'
description: 247Solar, Inc. is a zero-carbon energy technology company with MIT origins that designs and builds modular third-generation concentrated solar power (CSP) systems delivering round-the-clock clean electricity and industrial-grade heat. Its 247Solar Plant couples a high-temperature solar receiver (~970C) with the Heat2Power turbine and HeatStore thermal storage, holding energy in ceramic pellets or ordinary sand for 20+ hours without batteries or molten salts. The company targets mining, microgrids, off-grid and rural electrification, industrial heat, economic development zones, grid support, data centers and green hydrogen, and sells through power purchase agreements as well as equipment. Headquartered in Great Falls, Virginia, 247Solar is a hardware and project-development business; it publishes no public API, developer program or machine-readable specification.
image: https://247solar.com/wp-content/uploads/2021/10/logo.png
layout: provider
modified: '2026-09-05'
name: 247Solar
nav: Providers
network: true
overview: '247Solar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Solar, Concentrated Solar Power, and Renewable Energy.


  247Solar''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.92
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.9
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
screenshot: https://apis.io/screenshots/247solar/247solar-2026-10-11T092032.png
security:
- kind: domain-security
  name: 247Solar Domain Security
  slug: 247solar-domain-security
  summary_line: TLSv1.3 · DMARC
slug: 247solar
tags:
- Company
- Energy
- Solar
- Concentrated Solar Power
- Renewable Energy
- Thermal Energy Storage
- Clean Technology
- Industrial Heat
- Microgrids
- Green Hydrogen
- Mining
- Climate Tech
website: https://247solar.com/
---
