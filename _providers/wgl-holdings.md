---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: WGL Energy Services is an unregulated retail energy subsidiary of WGL Holdings that sells natural gas and electricity to commercial, industrial, and residential customers in Maryland, Virginia, Delawa
  name: WGL Energy Services
  slug: wgl-energy-services
- description: WGL Midstream, Inc. is a subsidiary of Washington Gas Resources engaged in acquiring and optimizing natural gas storage and transportation assets. It focuses on midstream energy services including gas
  name: WGL Midstream
  slug: wgl-midstream
- description: Hampshire Gas Company owns and operates interests in natural gas storage facilities in and around Hampshire County, West Virginia. It provides underground natural gas storage services that support pip
  name: Hampshire Gas
  slug: hampshire-gas
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/wgl-holdings/plans/wgl-holdings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wgl-holdings-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wgl-holdings/rate-limits/wgl-holdings-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wgl-holdings-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wgl-holdings/finops/wgl-holdings-finops.yml
  title: ''
  type: FinOps
  url: finops/wgl-holdings-finops.yml
- group: auth
  href: https://artifacts.apis.io/wgl-holdings/security/wgl-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wgl-holdings-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wgl
- group: company
  title: ''
  type: Website
  url: https://www.wglholdings.com
- group: other
  title: ''
  type: Parent Company
  url: https://www.altagas.ca
- group: other
  title: ''
  type: Washington Gas
  url: https://www.washingtongas.com
- group: other
  title: ''
  type: WGL Energy
  url: https://www.wglenergy.com
- group: other
  title: ''
  type: Sustainability
  url: https://sustainability.wglholdings.com
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/WGL_Holdings
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/wgl-holdings/refs/heads/main/vocabulary/wgl-holdings-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/wgl-holdings/refs/heads/main/json-ld/wgl-holdings-context.jsonld
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/wgl-holdings/refs/heads/main/json-schema/wgl-holdings-customer-account-schema.json
created: '2026-03-24'
description: WGL Holdings was an integrated energy holding company headquartered in Washington, D.C., serving over 1 million customers across the District of Columbia, Maryland, and Virginia. Its operations spanned regulated natural gas distribution (Washington Gas), retail energy marketing (WGL Energy Services), commercial energy systems, and midstream energy services (WGL Midstream, Hampshire Gas). WGL Holdings was acquired by AltaGas on July 6, 2018, and continues to operate as a subsidiary.
finops:
- has_sources: false
  method: generated
  name: WGL Holdings Finops
  primary_unit: request
  service_category: API
  slug: wgl-holdings-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wgl-holdings.png
json_schemas:
- name: WGL Holdings Customer Account
  property_count: 10
  slug: wgl-holdings-customer-account
json_structures:
- name: WGL Holdings Customer Account Structure
  property_count: 0
  slug: wgl-holdings-customer-account-structure
jsonld:
- class_count: 39
  name: Wgl Holdings Context
  property_count: 0
  slug: wgl-holdings-context
layout: provider
modified: '2026-07-25'
name: WGL Holdings
nav: Providers
network: true
overview: 'WGL Holdings is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Natural Gas, Utilities, Electricity, and Retail Energy.


  The WGL Holdings catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: WGL Holdings Plans Pricing
  plan_count: 3
  slug: wgl-holdings-plans-pricing
press:
- date: ''
  title: Ronald Blauch - WGL Holdings Inc
  url: https://www.linkedin.com/in/ronald-blauch-84b339122
- date: ''
  title: XBRL Viewer
  url: https://www.sec.gov/ix?doc=/Archives/edgar/data/0001561894/000156189424000038/hasi-20240404.htm
- date: ''
  title: Dissecting Corporate Culture Using Generative AI
  url: https://www.ecgi.global/sites/default/files/Paper%3A%20Dissecting%20Corporate%20Culture%20Using%20Generative%20AI%20%20%E2%80%93%20Insights%20from%20Analyst%20Reports.pdf
- date: ''
  title: Visteon Set to Join S&P MidCap 400
  url: https://www.prnewswire.com/news-releases/visteon-set-to-join-sp-midcap-400-300676803.html
- date: ''
  title: Climate and Energy
  url: https://www.asyousow.org/our-work/climate-and-energy
random_paper: 31
rate_limits:
- limit_count: 5
  name: WGL Holdings Rate Limits
  slug: wgl-holdings-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WGL Holdings — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: wgl-holdings-jsonschema-spectral-rules
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 13.2
      score: 5.8
      weight: 0.15
    base: 16.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.46
  coverage:
    artifact_dirs: 14
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WGL Holdings Domain Security
  slug: wgl-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wgl-holdings
tags:
- Energy
- Natural Gas
- Utilities
- Electricity
- Retail Energy
- Midstream
- Fortune 1000
website: https://www.wglholdings.com
---
