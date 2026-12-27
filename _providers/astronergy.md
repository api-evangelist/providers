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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.astronergy.com/feed/
- group: auth
  href: https://artifacts.apis.io/astronergy/security/astronergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astronergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.astronergy.com/
- group: company
  title: ''
  type: About
  url: https://www.astronergy.com/about-astronergy/
- group: company
  title: ''
  type: Blog
  url: https://www.astronergy.com/blog/
- group: company
  title: ''
  type: News
  url: https://www.astronergy.com/news/
- group: other
  title: ''
  type: Products
  url: https://www.astronergy.com/product-series/
- group: other
  title: ''
  type: Downloads
  url: https://www.astronergy.com/download-center/
- group: auth
  title: ''
  type: Compliance
  url: https://www.astronergy.com/compliance/
- group: other
  title: ''
  type: Sustainability
  url: https://www.astronergy.com/sustainability/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.astronergy.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.astronergy.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.astronergy.com/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/astronergy-solar/
- group: other
  title: ''
  type: Parent
  url: https://www.chint.com/
- group: agent
  href: https://artifacts.apis.io/astronergy/llms/astronergy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astronergy-llms.txt
- group: other
  title: Hiive secondary-market listing
  type: Profile
  url: https://www.hiive.com/securities/astronergy-stock
- group: commercial
  href: https://artifacts.apis.io/astronergy/terms/astronergy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astronergy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astronergy/privacy/astronergy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astronergy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astronergy/eligibility/astronergy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astronergy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/astronergy/ai-preferences/astronergy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/astronergy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/astronergy/data-license/astronergy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/astronergy-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: Astronergy manufactures PV cells and modules, and its whole 37-page astronergy.com sitemap is marketing, PDF datasheets and two web-form tools (module-authenticity, PV Planner) with no developer section — the WordPress REST API answers 401 rest_forbidden and the live api.astronergy.com backend returns a Spring Boot JSON 404 at every spec, well-known and MCP path probed.
  evidence:
  - status: 200
    url: https://www.astronergy.com/sitemap.xml
  - status: 401
    url: https://www.astronergy.com/wp-json/
  - status: 404
    url: https://api.astronergy.com/openapi.json
  - status: 404
    url: https://api.astronergy.com/.well-known/agent-card.json
  - status: 404
    url: https://www.astronergy.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Astronergy (Chint New Energy Technology Co., Ltd.) is the photovoltaic cell and module manufacturing arm of China''s CHINT Group. Founded in 2006, it is one of the earliest private Chinese enterprises in the PV sector and is ranked among the world''s largest module suppliers. It designs, manufactures and sells high-efficiency crystalline-silicon PV cells and modules — notably the n-type TOPCon ASTRO N series in bifacial and monofacial form — for utility-scale power stations, commercial and industrial rooftops, and residential systems. Astronergy sells into more than 140 countries and regions and operates manufacturing bases and sales centers in markets including Germany, Spain, the USA, Brazil and Turkey. Its public web surface is a marketing and product-download site: datasheets, installation manuals, warranty and certification PDFs, a module-authenticity checker and a PV Planner yield calculator. It publishes no developer program, API documentation or machine-readable API
  contract.'
image: https://www.astronergy.com/wp-content/uploads/2023/05/logo_w.png
layout: provider
modified: '2026-10-06'
name: Astronergy
nav: Providers
network: true
overview: 'Astronergy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar, Photovoltaics, Renewable Energy, and Energy.


  Astronergy''s developer surface includes engineering blog, product news, and 20 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 13.2
      score: 11.1
      weight: 0.15
    base: 13.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.52
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astronergy/astronergy-2026-08-07T161819.png
security:
- kind: domain-security
  name: Astronergy Domain Security
  slug: astronergy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: astronergy
tags:
- Company
- Solar
- Photovoltaics
- Renewable Energy
- Energy
- Manufacturing
- Hardware
- Sustainability
- Climate
website: https://www.astronergy.com/
---
