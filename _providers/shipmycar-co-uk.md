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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'ShipMyCar API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: ShipMyCar API
  slug: shipmycar-co-uk-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/shipmycar-co-uk/vendors/shipmycar-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shipmycar-co-uk-vendors.yml
- group: design
  href: https://artifacts.apis.io/shipmycar-co-uk/rules/shipmycar-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/shipmycar-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/shipmycar-co-uk/json-ld/shipmycar-co-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shipmycar-co-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/shipmycar-co-uk/vocabulary/shipmycar-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shipmycar-co-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shipmycar-co-uk/data-model/shipmycar-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shipmycar-co-uk-data-model.yml
- group: design
  href: https://artifacts.apis.io/shipmycar-co-uk/conformance/shipmycar-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipmycar-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shipmycar-co-uk/llms/shipmycar-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipmycar-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/shipmycar-co-uk/hosts/shipmycar-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipmycar-co-uk-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shipmycar.co.uk/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shipmycar.co.uk/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.shipmycar.co.uk/news/car-compare-client-portal
- group: docs
  title: ''
  type: Documentation
  url: https://www.shipmycar.co.uk/guides/uk-crackdown-untaxed-foreign-vehicles
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.shipmycar.co.uk
- group: auth
  href: https://artifacts.apis.io/shipmycar-co-uk/security/shipmycar-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipmycar-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shipmycar.co.uk/
created: '2026-11-24'
description: ShipMyCar provides vehicle shipping, import, export, customs clearance, IVA/MOT testing and DVLA registration services across the UK and internationally. Established in 2006, the Milton Keynes‑based company assists both private and trade customers with end‑to‑end logistics, offering instant online quotes, tracking and compliance support for shipments to and from Europe, the USA, Canada, Australia, Japan and beyond.
image: https://d206zkcl1xcfd6.cloudfront.net/img/og-image.jpg
json_schemas:
- name: PostApiV1QuotesRequest
  property_count: 4
  slug: shipmycar-co-uk-post-api-v1-quotes-request
- name: PostApiV1QuotesResponse
  property_count: 14
  slug: shipmycar-co-uk-post-api-v1-quotes-response
jsonld:
- class_count: 2
  name: Shipmycar Co Uk Context
  property_count: 15
  slug: shipmycar-co-uk-context
layout: provider
modified: '2026-11-24'
name: ShipMyCar
nav: Providers
network: true
overview: 'ShipMyCar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shipping, Vehicle Logistics, Import Export, and United Kingdom.


  The ShipMyCar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ShipMyCar''s developer surface includes documentation and 14 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: ShipMyCar API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: shipmycar-co-uk-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 22.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.57
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShipMyCar Domain Security
  slug: shipmycar-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shipmycar-co-uk
tags:
- Company
- Shipping
- Vehicle Logistics
- Import Export
- United Kingdom
website: https://shipmycar.co.uk/
---
