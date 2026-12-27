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
api_count: 1
apis:
- description: UCDI® Technology API documentation
  name: Co2 Recycling Research Institute API
  slug: co2-recycling-research-institute-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/co2recyclingresearchinstitute/hosts/co2recyclingresearchinstitute-hosts.yml
  title: ''
  type: Hosts
  url: hosts/co2recyclingresearchinstitute-hosts.yml
- group: other
  href: https://artifacts.apis.io/co2recyclingresearchinstitute/vendors/co2recyclingresearchinstitute-vendors.yml
  title: ''
  type: Vendors
  url: vendors/co2recyclingresearchinstitute-vendors.yml
- group: auth
  href: https://artifacts.apis.io/co2recyclingresearchinstitute/security/co2recyclingresearchinstitute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/co2recyclingresearchinstitute-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.co2.co.jp
- group: docs
  title: ''
  type: Documentation
  url: https://www.co2.co.jp/en/technology
- group: start
  title: ''
  type: GettingStarted
  url: https://www.co2.co.jp/en/about
- group: operate
  title: ''
  type: Support
  url: https://www.co2.co.jp/en/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.co2.co.jp/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.co2.co.jp/en/usage
- group: commercial
  href: https://artifacts.apis.io/co2recyclingresearchinstitute/terms/co2recyclingresearchinstitute-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/co2recyclingresearchinstitute-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/co2recyclingresearchinstitute/privacy/co2recyclingresearchinstitute-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/co2recyclingresearchinstitute-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/co2recyclingresearchinstitute/data-license/co2recyclingresearchinstitute-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/co2recyclingresearchinstitute-data-license.yml
coverage:
  checked: '2026-10-09'
  detail: The technology page provides documentation but no machine‑readable OpenAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://www.co2.co.jp/en/technology
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-09'
description: Co2recyclingresearchinstitute is an alternative protein startup based in Tokyo, Japan, focused on research, development, manufacturing, and sales of artificial protein resources derived from carbon dioxide recycling. The institute aims to create sustainable protein solutions by converting CO2 into valuable food ingredients, addressing global food security and climate change challenges. It has raised Series B funding and is positioned as a key player in the emerging carbon recycling industry.
image: http://static1.squarespace.com/static/5f03cca39538b147e0e06520/t/5f76d8ee13077e6ecd66d3bd/1601624305425/SNS%E3%82%B7%E3%82%A7%E3%82%A2%E7%94%A8%E3%83%AD%E3%82%B3%E3%82%99_jp.png?format=1500w
layout: provider
modified: '2026-10-09'
name: Co2recyclingresearchinstitute
nav: Providers
network: true
overview: 'Co2recyclingresearchinstitute is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Alternative Protein, Carbon Recycling, Sustainable Food, and Tokyo.


  Co2recyclingresearchinstitute''s developer surface includes documentation, getting-started guide, support, and 9 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 16.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 15.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/co2recyclingresearchinstitute/co2recyclingresearchinstitute-2026-11-03T124649.png
security:
- kind: domain-security
  name: Co2recyclingresearchinstitute Domain Security
  slug: co2recyclingresearchinstitute-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: co2recyclingresearchinstitute
tags:
- Company
- Alternative Protein
- Carbon Recycling
- Sustainable Food
- Tokyo
website: https://www.co2.co.jp
---
