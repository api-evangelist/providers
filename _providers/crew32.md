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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.comparably.com:443/feed.xml
- group: auth
  href: https://artifacts.apis.io/crew32/security/crew32-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crew32-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://comparably.com
created: '2026-07-17'
description: Crew32 was a stealth-stage technology startup based in Santa Monica, California, working in the human resources, employment, and workplace-culture space. It was founded by Jason Nazar (previously co-founder and CEO of Docstoc), George Ishii (co-founder of Betterworks, Geni, and Yammer), and Yadid Ramot, and raised roughly $5.8 million in early funding around 2016. The company is publicly associated with the comparably.com workplace-culture and compensation review platform. Crew32 was surfaced as a portfolio company of 500 Global and added to the API Evangelist network as a company lead; no public API, developer portal, or SDK has been identified for this company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crew32.png
layout: provider
modified: '2026-10-06'
name: Crew32
nav: Providers
network: true
overview: Crew32 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Employment, Workplace Culture, and Compensation.
random_paper: 14
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.32
      facet: regulatory
      mean: 18.8
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.5
  coverage:
    artifact_dirs: 5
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
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crew32/crew32-2026-07-25T210732.png
security:
- kind: domain-security
  name: Crew32 Domain Security
  slug: crew32-domain-security
  summary_line: TLSv1.2 · DMARC
slug: crew32
tags:
- Company
- Human Resources
- Employment
- Workplace Culture
- Compensation
- Startups
- Santa Monica
website: https://comparably.com
---
