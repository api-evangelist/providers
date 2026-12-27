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
  href: https://artifacts.apis.io/boston-metal/security/boston-metal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boston-metal-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/boston-metal/llms/boston-metal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boston-metal-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.bostonmetal.com/
- group: company
  title: ''
  type: About
  url: https://www.bostonmetal.com/about/
- group: other
  title: ''
  type: Technology
  url: https://www.bostonmetal.com/moe-technology/
- group: company
  title: ''
  type: News
  url: https://www.bostonmetal.com/news/
- group: company
  title: ''
  type: Careers
  url: https://www.bostonmetal.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.bostonmetal.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bostonmetal.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bostonmetal.com/terms-of-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bostonmetal
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/boston-metal
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Boston_Metal
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/boston-metal_stock/
- group: commercial
  href: https://artifacts.apis.io/boston-metal/terms/boston-metal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boston-metal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boston-metal/eligibility/boston-metal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boston-metal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boston-metal/ai-preferences/boston-metal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boston-metal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boston-metal/data-license/boston-metal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boston-metal-data-license.yml
created: '2026-07-31'
description: Boston Metal is an industrial metals and materials company founded in 2013 and headquartered in Woburn, Massachusetts, with a wholly owned subsidiary and commercial plant in Brazil. The company commercializes Molten Oxide Electrolysis (MOE), a one-step electrochemical process that uses clean electricity rather than fossil fuels to reduce iron ore into liquid metal, producing steel with no direct CO2 emissions, and to recover high-value critical metals such as niobium and tantalum from low-grade ore and mining waste. Boston Metal commissioned a multi-inert-anode industrial MOE cell at its Woburn facility and has raised over $500 million from investors including Tata Steel. Boston Metal is a physical process-technology and manufacturing company; it publishes no public developer API, SDK, OpenAPI definition, developer portal, or machine-readable contract of any kind. This profile captures its public web, corporate, and domain-security posture only.
layout: provider
modified: '2026-07-31'
name: Boston Metal
nav: Providers
network: true
overview: 'Boston Metal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Green Steel, Metals, Molten Oxide Electrolysis, and Critical Minerals.


  Boston Metal''s developer surface includes product news and 17 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boston-metal/boston-metal-2026-08-07T162723.png
security:
- kind: domain-security
  name: Boston Metal Domain Security
  slug: boston-metal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: boston-metal
tags:
- Company
- Green Steel
- Metals
- Molten Oxide Electrolysis
- Critical Minerals
- Advanced Materials
- Manufacturing
- Decarbonization
- Climate Tech
website: https://www.bostonmetal.com/
---
