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
  href: https://artifacts.apis.io/primelifescience/security/primelifescience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primelifescience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.primelifescience.com.cn
created: '2026-07-17'
description: Prime Life Science (璞睿生命科技) is a Chinese life-science technology company focused on digital and intelligent (数智化) clinical research. Its business spans the full lifecycle from clinical research to commercial decision-making, offering digital innovation solutions built on big data and artificial intelligence. The company positions itself as a "digital intelligent clinical research accelerator" aimed at driving innovative drug and device development, health management, and improved clinical-research decision-making and operational efficiency in China. Surfaced as a portfolio company of the Qiming venture fund and added to the API Evangelist network; the public presence is a WordPress marketing site with no developer or API surface discovered during enrichment.
image: https://www.primelifescience.com.cn/wp-content/uploads/2023/07/00987-1-scaled.jpg
layout: provider
modified: '2026-07-20'
name: Prime Life Science
nav: Providers
network: true
overview: Prime Life Science is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Clinical Research, Healthcare, and Artificial Intelligence.
random_paper: 7
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.17
  coverage:
    artifact_dirs: 3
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/primelifescience/primelifescience-2026-09-02T152022.png
security:
- kind: domain-security
  name: Prime Life Science Domain Security
  slug: primelifescience-domain-security
  summary_line: no transport/DNS hardening detected
slug: primelifescience
tags:
- Company
- Life Sciences
- Clinical Research
- Healthcare
- Artificial Intelligence
- Big Data
- China
website: https://www.primelifescience.com.cn
---
