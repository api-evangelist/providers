---
access_model:
  confidence: low
  gated: private
  gated_source:
  - apis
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
api_count: 2
apis:
- description: The Shippers Group provides third-party logistics services including warehousing, co-packaging, fulfillment, and transportation management. As a national 3PL provider operating across 12 US locations,
  name: The Shippers Group Logistics Operations
  provenance: unpublished
  slug: shippers-group-logistics
- description: Kenco Group acquired The Shippers Group in December 2023. Kenco is a leading 3PL provider offering warehousing, distribution, transportation management, and material handling equipment services. Kenco
  name: Kenco Group (Parent Company)
  provenance: unpublished
  slug: kenco-group
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/shippers-group/plans/shippers-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shippers-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shippers-group/rate-limits/shippers-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shippers-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shippers-group/finops/shippers-group-finops.yml
  title: ''
  type: FinOps
  url: finops/shippers-group-finops.yml
- group: auth
  href: https://artifacts.apis.io/shippers-group/security/shippers-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shippers-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.theshippersgroup.com/
- group: other
  title: ''
  type: Services
  url: https://www.theshippersgroup.com/services/
- group: other
  title: ''
  type: WarehousingServices
  url: https://www.theshippersgroup.com/services/warehousing/
- group: agent
  title: ''
  type: FulfillmentServices
  url: https://www.theshippersgroup.com/services/fulfillment/
- group: other
  title: ''
  type: CoPackagingServices
  url: https://www.theshippersgroup.com/services/co-packaging/
- group: other
  title: ''
  type: TransportationServices
  url: https://www.theshippersgroup.com/services/transportation/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.kencogroup.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-shippers-group/
- group: docs
  href: https://artifacts.apis.io/shippers-group/json-schema/shippers-group-warehouse-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/shippers-group-warehouse-schema.json
- group: design
  href: https://artifacts.apis.io/shippers-group/json-structure/shippers-group-warehouse-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/shippers-group-warehouse-structure.json
- group: design
  href: https://artifacts.apis.io/shippers-group/json-ld/shippers-group-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/shippers-group-context.jsonld
- group: build
  href: https://artifacts.apis.io/shippers-group/examples/shippers-group-warehouse-example.json
  title: ''
  type: Examples
  url: examples/shippers-group-warehouse-example.json
- group: design
  href: https://artifacts.apis.io/shippers-group/vocabulary/shippers-group-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shippers-group-vocabulary.yml
created: '2026-05-02'
description: The Shippers Group is a leading national third-party logistics (3PL) company headquartered in Dallas, Texas. Founded in 1901, the company provides warehousing, co-packaging, fulfillment, and transportation management services across 12 locations totaling over 5 million square feet of space. The Shippers Group serves brand leaders and market innovators in industries including food, consumer packaged goods, and retail. The company was acquired by Kenco Group in December 2023. Client integrations are handled via EDI connections and logistics technology partnerships with warehouse management systems and transportation management systems.
examples:
- key_count: 13
  name: The Shippers Group Warehouse Example
  slug: shippers-group-warehouse-example
finops:
- has_sources: false
  method: generated
  name: The Shippers Group Finops
  primary_unit: request
  service_category: API
  slug: shippers-group-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shippers-group.png
json_schemas:
- name: Warehouse
  property_count: 13
  slug: shippers-group-warehouse
json_structures:
- name: The Shippers Group Warehouse Structure
  property_count: 0
  slug: shippers-group-warehouse-structure
jsonld:
- class_count: 33
  name: Shippers Group Context
  property_count: 2
  slug: shippers-group-context
layout: provider
modified: '2026-05-02'
name: The Shippers Group
nav: Providers
network: true
overview: 'The Shippers Group publishes no API. The 2 entries listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Third Party Logistics, Warehousing, Fulfillment, Supply Chain, and Transportation Management.


  The The Shippers Group catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Shippers Group''s developer surface includes code examples and 16 more developer resources.'
plans:
- name: The Shippers Group Plans Pricing
  plan_count: 3
  slug: shippers-group-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: The Shippers Group Rate Limits
  slug: shippers-group-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: The Shippers Group — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: shippers-group-jsonschema-spectral-rules
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 17.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 20.5
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shippers-group/shippers-group-2026-10-11T125825.png
security:
- kind: domain-security
  name: The Shippers Group Domain Security
  slug: shippers-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shippers-group
tags:
- Third Party Logistics
- Warehousing
- Fulfillment
- Supply Chain
- Transportation Management
- Co-Packaging
- Consumer Packaged Goods
website: https://www.theshippersgroup.com/
---
