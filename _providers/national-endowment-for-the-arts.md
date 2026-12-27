---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/national-endowment-for-the-arts/security/national-endowment-for-the-arts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-endowment-for-the-arts-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-endowment-for-the-arts
- group: company
  title: ''
  type: Website
  url: https://www.arts.gov/
- group: other
  title: ''
  type: Grants
  url: https://www.arts.gov/grants
- group: other
  title: ''
  type: Research
  url: https://www.arts.gov/impact/research
- group: company
  title: ''
  type: PartnerData
  url: https://www.bea.gov/data/special-topics/arts-and-cultural
- group: operate
  title: ''
  type: Contact
  url: https://www.arts.gov/about/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.arts.gov/rss.xml
created: '2024-12-03'
description: The National Endowment for the Arts is an independent federal agency that funds, promotes, and strengthens the creative capacity of our communities by providing all Americans with diverse opportunities for arts participation. NEA does not currently expose a documented public REST API; arts and culture data is available through partner programs such as the Arts and Cultural Production Satellite Account (with BEA) and the Survey of Public Participation in the Arts (with the U.S. Census Bureau).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-endowment-for-the-arts.png
layout: provider
modified: '2026-04-28'
name: National Endowment for the Arts
nav: Providers
network: true
overview: 'National Endowment for the Arts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Arts, Federal Government, Culture, and Grants.


  National Endowment for the Arts'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 4.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/national-endowment-for-the-arts/national-endowment-for-the-arts-2026-06-20T190012.png
security:
- kind: domain-security
  name: National Endowment for the Arts Domain Security
  slug: national-endowment-for-the-arts-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: national-endowment-for-the-arts
tags:
- Arts
- Federal Government
- Culture
- Grants
website: https://www.arts.gov/
---
