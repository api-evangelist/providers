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
  href: https://artifacts.apis.io/mineral-resources/llms/mineral-resources-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mineral-resources-llms.txt
- group: other
  href: https://artifacts.apis.io/mineral-resources/hosts/mineral-resources-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mineral-resources-hosts.yml
- group: other
  href: https://artifacts.apis.io/mineral-resources/vendors/mineral-resources-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mineral-resources-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mineral-resources/security/mineral-resources-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mineral-resources-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mineralresources.com.au/
- group: company
  title: ''
  type: About
  url: https://www.mineralresources.com.au/about-us/who-we-are/
- group: other
  title: ''
  type: Leadership
  url: https://www.mineralresources.com.au/about-us/leadership/
- group: company
  title: ''
  type: Newsroom
  url: https://www.mineralresources.com.au/news/
- group: operate
  title: ''
  type: Support
  url: https://www.mineralresources.com.au/get-in-touch/
- group: company
  title: ''
  type: Careers
  url: https://www.mineralresources.com.au/careers/
- group: company
  title: ''
  type: Investors
  url: https://www.mineralresources.com.au/investor-centre/
- group: other
  title: ''
  type: Sustainability
  url: https://www.mineralresources.com.au/sustainability/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mineralresources.com.au/privacy-policy/
- group: other
  title: ''
  type: Disclaimer
  url: https://www.mineralresources.com.au/disclaimer/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mineral-resources-limited
- group: other
  title: ''
  type: X
  url: https://twitter.com/mrlminres
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/mineralresourceslimited
- group: other
  href: https://artifacts.apis.io/mineral-resources/privacy/mineral-resources-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mineral-resources-privacy-policy.yml
coverage:
  checked: '2026-10-22'
  detail: MinRes is an ASX-listed mining services, iron ore and lithium company; its site, sitemap and llms.txt name no API, developer portal or spec, and /openapi.json returns 404.
  evidence:
  - status: 200
    url: https://www.mineralresources.com.au/
  - status: 200
    url: https://www.mineralresources.com.au/llms.txt
  - status: 404
    url: https://www.mineralresources.com.au/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-10-21'
description: 'Mineral Resources Limited (MinRes, ASX: MIN) is an Australian mining services and diversified resources company with operations in iron ore and lithium, spanning mining services (mining and processing, transport and logistics, innovation, manufacturing), engineering and construction, iron ore (Onslow Iron, Pilbara Hub), lithium (Wodgina, Mt Marion, Bald Hill) and energy (exploration, gas production, power). Its website publishes no public API, developer portal or API documentation; this profile records the company''s published web presence.'
image: https://www.mineralresources.com.au/_next/static/media/open-graph.3jjb6q4v1_7bp.png
layout: provider
modified: '2026-10-22'
name: Mineral Resources
nav: Providers
network: true
overview: 'Mineral Resources is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Mining Services, Iron Ore, and Lithium.


  Mineral Resources'' developer surface includes support, YouTube channel, and 16 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 9.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mineral-resources/mineral-resources-2026-11-03T135626.png
security:
- kind: domain-security
  name: Mineral Resources Domain Security
  slug: mineral-resources-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mineral-resources
tags:
- Company
- Mining
- Mining Services
- Iron Ore
- Lithium
- Energy
- Australia
website: https://www.mineralresources.com.au/
---
