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
  href: https://artifacts.apis.io/metis-labs/security/metis-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metis-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.metislabs.tech/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/metislabs
created: '2026-07-17'
description: Metis Labs Limited is a London-based industrial AI company founded in 2017 by Alex Appelbe and Bashir Beikzadeh (an Entrepreneur First EF8 alumnus and a Speedinvest portfolio company). Its product, Kelvin Analytics, is an intelligent factory-optimization platform that applies reinforcement machine-learning to real-time monitoring and predictive analysis, helping process manufacturers in consumer-packaged chemicals, food and beverage, and construction materials cut production-line waste, raise product quality, and improve throughput. Metis Labs was acquired by Ascalia in September 2024. No public API, developer portal, or documentation surface is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/metis-labs.png
layout: provider
modified: '2026-07-20'
name: Metis Labs
nav: Providers
network: true
overview: Metis Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Manufacturing, Industrial IoT, and Factory Optimization.
random_paper: 9
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.18
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metis-labs/metis-labs-2026-08-07T172714.png
security:
- kind: domain-security
  name: Metis Labs Domain Security
  slug: metis-labs-domain-security
  summary_line: TLSv1.3
slug: metis-labs
tags:
- Company
- Artificial Intelligence
- Manufacturing
- Industrial IoT
- Factory Optimization
- Machine Learning
- Process Manufacturing
website: https://www.metislabs.tech/
---
