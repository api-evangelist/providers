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
  href: https://artifacts.apis.io/utility-global/security/utility-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utility-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://utilityglobal.com/
- group: company
  title: ''
  type: About
  url: https://utilityglobal.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://utilityglobal.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://utilityglobal.com/feed/
- group: company
  title: ''
  type: Newsroom
  url: https://media.utilityglobal.com/news
- group: operate
  title: ''
  type: Contact
  url: https://utilityglobal.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/utilityglobal/
- group: agent
  href: https://artifacts.apis.io/utility-global/llms/utility-global-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/utility-global-llms.txt
coverage:
  checked: '2026-09-02'
  detail: Utility Global sells hydrogen-producing reactor hardware (H2Gen/eXERO) into steel and refining plants; utilityglobal.com is a WordPress marketing site with no developer section, no api./developer./docs. subdomain in DNS at all, and the only machine-readable endpoint on the domain is the stock WordPress core /wp-json/ CMS route index, which is infrastructure rather than a product API.
  evidence:
  - status: 404
    url: https://utilityglobal.com/openapi.json
  - status: 404
    url: https://utilityglobal.com/.well-known/agent-card.json
  - status: 404
    url: https://utilityglobal.com/llms.txt
  - status: 0
    url: https://api.utilityglobal.com/
  - status: 404
    url: https://api.github.com/orgs/utilityglobal
  - status: 200
    url: https://utilityglobal.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-09-02'
description: 'Utility Global is a Houston, Texas industrial decarbonization company founded in 2018. Its proprietary H2Gen and eXERO platform converts water into high-purity hydrogen using the residual electrochemical energy already present in industrial off-gases and biogenic gases — driving water electrolysis without electricity — while concentrating CO2 into a separate capture-ready stream. The company sells into steel, low-carbon fuels, and refining, petrochemicals and chemicals, and has run demonstration programs on blast-furnace off-gas at commercial steel facilities. It is a hardware and process-technology business, not a software vendor: its public web presence is a marketing site with no developer program, no API documentation, and no machine-readable contract of any kind.'
image: https://utilityglobal.com/wp-content/uploads/2025/04/UtilityGlobal_Logo_Primary-1024x232.webp
layout: provider
modified: '2026-09-02'
name: Utility Global
nav: Providers
network: true
overview: 'Utility Global is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Hydrogen, Decarbonization, and Clean Energy.


  Utility Global''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/utility-global/utility-global-2026-10-11T131541.png
security:
- kind: domain-security
  name: Utility Global Domain Security
  slug: utility-global-domain-security
  summary_line: TLSv1.3 · DMARC
slug: utility-global
tags:
- Company
- Energy
- Hydrogen
- Decarbonization
- Clean Energy
- Industrial
- Steel
- Climate Tech
- Chemicals
website: https://utilityglobal.com/
---
