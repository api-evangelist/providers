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
    openapi_examples: documented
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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Shipping.com provides a marketplace and intelligence platform for the ocean freight and logistics industry. The platform aggregates freight rates from major carriers and provides rate comparison, mark
  name: Shipping.com Rate Intelligence Platform
  slug: shipping-platform
- description: The Freightos Baltic Index is the global benchmark for container freight rates, providing weekly assessments of freight rates across major trade lanes. The FBX provides spot market freight rate data f
  name: Freightos Baltic Index (FBX)
  slug: freightos-baltic-index
- description: The World Bank provides commodity price data including shipping-related indices such as the Baltic Dry Index (BDI) and fuel prices that affect freight rates. This data is used for freight market analy
  name: World Bank Commodity Markets Data
  slug: world-bank-commodity-markets
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/shipping/plans/shipping-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipping-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shipping/rate-limits/shipping-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shipping-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shipping/finops/shipping-finops.yml
  title: ''
  type: FinOps
  url: finops/shipping-finops.yml
- group: auth
  href: https://artifacts.apis.io/shipping/security/shipping-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipping-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shipping.com/
- group: company
  title: ''
  type: Blog
  url: https://www.shipping.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shipping-com/
- group: docs
  href: https://artifacts.apis.io/shipping/json-schema/shipping-rate-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/shipping-rate-schema.json
- group: design
  href: https://artifacts.apis.io/shipping/json-structure/shipping-rate-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/shipping-rate-structure.json
- group: design
  href: https://artifacts.apis.io/shipping/json-ld/shipping-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/shipping-context.jsonld
- group: build
  href: https://artifacts.apis.io/shipping/examples/shipping-rate-example.json
  title: ''
  type: Examples
  url: examples/shipping-rate-example.json
- group: design
  href: https://artifacts.apis.io/shipping/vocabulary/shipping-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shipping-vocabulary.yml
created: '2026-05-02'
description: Shipping.com is a shipping intelligence and marketplace platform that provides inside information on the best deals across the shipping industry worldwide. The platform enables carriers, shippers, and third-party logistics companies (3PLs) to access reduced shipping rates, improve revenue opportunities, and optimize transportation supply chain operations. Shipping.com is headquartered in New York City and connects members of the transportation and logistics industry with competitive pricing and market intelligence across all major ocean freight trade lanes.
examples:
- key_count: 14
  name: Shipping.com Rate Example
  slug: shipping-rate-example
finops:
- has_sources: false
  method: generated
  name: Shipping.com Finops
  primary_unit: request
  service_category: API
  slug: shipping-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shipping.png
json_schemas:
- name: Shipping Rate
  property_count: 14
  slug: shipping-rate
json_structures:
- name: Shipping.com Rate Structure
  property_count: 0
  slug: shipping-rate-structure
jsonld:
- class_count: 31
  name: Shipping Context
  property_count: 4
  slug: shipping-context
layout: provider
modified: '2026-05-02'
name: Shipping.com
nav: Providers
network: true
overview: 'Shipping.com is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Shipping, Freight, Logistics, Transportation, and Marketplace.


  The Shipping.com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Shipping.com''s developer surface includes engineering blog, code examples, and 10 more developer resources.'
plans:
- name: Shipping.com Plans Pricing
  plan_count: 3
  slug: shipping-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Shipping.com Rate Limits
  slug: shipping-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Shipping.com — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: shipping-jsonschema-spectral-rules
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 19.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.3
  coverage:
    artifact_dirs: 13
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 20.5
    developer_ergonomics: 17.4
    discoverability: 62.5
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shipping.com Domain Security
  slug: shipping-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shipping
tags:
- Shipping
- Freight
- Logistics
- Transportation
- Marketplace
- Rate Intelligence
- Ocean Freight
- Supply Chain
website: https://www.shipping.com/
---
