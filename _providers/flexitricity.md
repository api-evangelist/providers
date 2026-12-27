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
  href: https://artifacts.apis.io/flexitricity/security/flexitricity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexitricity-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/flexitricity/llms/flexitricity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flexitricity-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.flexitricity.com/
- group: company
  title: ''
  type: About
  url: https://www.flexitricity.com/about
- group: other
  title: ''
  type: OurStory
  url: https://www.flexitricity.com/about/our-story
- group: other
  title: ''
  type: Team
  url: https://www.flexitricity.com/about/our-team
- group: other
  title: ''
  type: Services
  url: https://www.flexitricity.com/services
- group: operate
  title: ''
  type: Contact
  url: https://www.flexitricity.com/contact
- group: other
  title: FlexGO
  type: Product
  url: https://flexgo.energy/
- group: start
  title: ''
  type: Portal
  url: https://portal.flexitricity.com/
- group: start
  title: ''
  type: Login
  url: https://portal.flexitricity.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.flexitricity.com/blog
- group: other
  title: ''
  type: Resources
  url: https://www.flexitricity.com/resources/brochures-white-papers
- group: learn
  title: ''
  type: Videos
  url: https://www.flexitricity.com/videos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flexitricity.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flexitricity.com/legal/terms-conditions
- group: auth
  title: ''
  type: Compliance
  url: https://www.flexitricity.com/legal/license-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flexitricity/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/FlexitricityLtd
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Flexitricity
- group: commercial
  href: https://artifacts.apis.io/flexitricity/terms/flexitricity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flexitricity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flexitricity/privacy/flexitricity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flexitricity-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/flexitricity/data-license/flexitricity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flexitricity-data-license.yml
created: '2026-07-27'
description: 'Flexitricity Limited is an Edinburgh-based energy flexibility aggregator and licensed electricity supplier operating what it describes as the first, largest and most advanced demand response portfolio in Great Britain — a virtual power plant exceeding 1GW. Founded in 2004 by Dr Alastair Martin, acquired by Alpiq in 2014, merged with Quinbrook''s Velox Power in 2022, and per the company''s own timeline acquired by Drax in 2026, it sits in the value chain between commercial, industrial and aggregated domestic energy assets and the GB wholesale and balancing markets. It routes customer assets — batteries, standby generation, industrial load, hydrogen electrolysers, co-located sites and, through its FlexGO product, residential EV charging — into the Balancing Mechanism, Capacity Market, frequency response, reserve services, the Demand Flexibility Service, DNO flexibility markets and wholesale trading. Its API posture is closed: Flexitricity publishes no developer portal, no documented
  public API, no OpenAPI, and no open market data of its own. The developer-facing subdomains developer., developers., docs., api. and data. do not resolve; the only interactive surface is portal.flexitricity.com, which requires a customer account. The United Kingdom has no consumer data-portability mandate comparable to Australia''s Consumer Data Right, so nothing compels Flexitricity to expose customer usage data through an API. The open, machine-readable data about Flexitricity is published by Elexon, not by Flexitricity — its 63 registered BM Units under lead party FLEXTRCY are retrievable anonymously from the Elexon BMRS Insights API. Open on the regulator''s side, closed on its own: that split is the finding.'
image: https://cms.flexitricity.com/uploads/icon_fb9283d967.png
layout: provider
modified: '2026-07-27'
name: Flexitricity
nav: Providers
network: true
overview: 'Flexitricity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, United Kingdom, Utilities, Electricity, and Demand Response.


  Flexitricity''s developer surface includes developer portal, engineering blog, YouTube channel, and 20 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 13.2
      score: 12.0
      weight: 0.15
    base: 16.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flexitricity/flexitricity-2026-08-07T165340.png
security:
- kind: domain-security
  name: Flexitricity Domain Security
  slug: flexitricity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flexitricity
tags:
- Energy
- United Kingdom
- Utilities
- Electricity
- Demand Response
- Energy Markets
- Grid
- DER
- Battery Storage
- Virtual Power Plant
- Flexibility
- EV Charging
website: https://www.flexitricity.com/
---
