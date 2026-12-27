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
  href: https://artifacts.apis.io/ora-banda-mining/llms/ora-banda-mining-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ora-banda-mining-llms.txt
- group: other
  href: https://artifacts.apis.io/ora-banda-mining/hosts/ora-banda-mining-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ora-banda-mining-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ora-banda-mining/security/ora-banda-mining-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ora-banda-mining-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orabandamining.com.au/
- group: company
  title: ''
  type: About
  url: https://orabandamining.com.au/about/
- group: company
  title: ''
  type: Investors
  url: https://orabandamining.com.au/investors/
- group: operate
  title: ''
  type: Support
  url: https://orabandamining.com.au/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orabandamining.com.au/wp-content/uploads/2026/02/OBM-COR-POL-012-Privacy-Policy.pdf
- group: company
  title: ''
  type: Careers
  url: https://orabandamining.com.au/job-vacancies/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/orabandamining/
- group: other
  href: https://artifacts.apis.io/ora-banda-mining/privacy/ora-banda-mining-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ora-banda-mining-privacy-policy.yml
created: '2026-10-22'
description: Ora Banda Mining Ltd (OBM) is a West Australian gold producer based in the historic Eastern Goldfields. Its Davyhurst gold project comprises several operating mines (the Riverina and Sand King underground mines) and the established Davyhurst processing plant, with systematic exploration across the Riverina, Round Dam, Siberia, Mulline, Callion and Python trends. The company states a strategy of creating value through exploring, developing and delivering organic growth. Surfaced via the API Evangelist harvest backlog (australia-apidays-2026); the company website publishes no developer portal, API documentation or public API.
image: https://orabandamining.com.au/wp-content/uploads/2026/02/obm.png
layout: provider
modified: '2026-10-22'
name: Ora Banda Mining
nav: Providers
network: true
overview: 'Ora Banda Mining is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Gold, Gold Production, and Mineral Exploration.


  Ora Banda Mining''s developer surface includes support and 10 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.66
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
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
  previous_composite: 7.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ora-banda-mining/ora-banda-mining-2026-11-03T140724.png
security:
- kind: domain-security
  name: Ora Banda Mining Domain Security
  slug: ora-banda-mining-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ora-banda-mining
tags:
- Company
- Mining
- Gold
- Gold Production
- Mineral Exploration
- Western Australia
- Australia
website: https://orabandamining.com.au/
---
