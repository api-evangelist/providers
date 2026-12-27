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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Food Safety and Inspection Service Agentic Access
  operation_count: 1
  slug: food-safety-and-inspection-service-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://www.fsis.usda.gov/fsis/api
  baseurl_source: declared
  description: FSIS recall and public health alert records.
  name: Food Safety and Inspection Service Recalls API
  slug: food-safety-and-inspection-service-recalls-api
artifact_total: 9
collections:
- collection_type: open
  name: FSIS Recall Recalls API
  slug: open-food-safety-and-inspection-service-recalls-api
- collection_type: open
  name: FSIS Recall API
  slug: open-fsis-recall
common:
- group: commercial
  href: https://artifacts.apis.io/food-safety-and-inspection-service/plans/food-safety-and-inspection-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/food-safety-and-inspection-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/food-safety-and-inspection-service/rate-limits/food-safety-and-inspection-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/food-safety-and-inspection-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/food-safety-and-inspection-service/finops/food-safety-and-inspection-service-finops.yml
  title: ''
  type: FinOps
  url: finops/food-safety-and-inspection-service-finops.yml
- group: agent
  href: https://artifacts.apis.io/food-safety-and-inspection-service/agentic-access/food-safety-and-inspection-service-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/food-safety-and-inspection-service-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/food-safety-and-inspection-service/security/food-safety-and-inspection-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/food-safety-and-inspection-service-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usda-fsis
- group: company
  title: ''
  type: Website
  url: https://www.fsis.usda.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fsis.usda.gov/science-data/developer-resources/recall-api
- group: other
  title: ''
  type: Recalls
  url: https://www.fsis.usda.gov/recalls
created: '2024-12-03'
description: The Food Safety and Inspection Service (FSIS) is a branch of the United States Department of Agriculture (USDA) responsible for ensuring the safety of the nation's commercial supply of meat, poultry, and egg products. FSIS publishes a Recall API that provides machine-readable access to recall and public health alert records.
finops:
- has_sources: false
  method: generated
  name: Food Safety and Inspection Service Finops
  primary_unit: request
  service_category: API
  slug: food-safety-and-inspection-service-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/food-safety-and-inspection-service.png
layout: provider
modified: '2026-05-19'
name: Food Safety and Inspection Service
nav: Providers
network: true
overview: 'Food Safety and Inspection Service publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Recalls API. Tagged areas include Federal Government, Food, Food Safety, Inspection, and Recalls.


  The Food Safety and Inspection Service catalog on APIs.io includes 1 Spectral governance ruleset.


  Food Safety and Inspection Service''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Food Safety and Inspection Service Plans Pricing
  plan_count: 3
  slug: food-safety-and-inspection-service-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Food Safety and Inspection Service Rate Limits
  slug: food-safety-and-inspection-service-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Food Safety and Inspection Service — fsis recall rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: fsis-recall-rules
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 23.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.84
  coverage:
    artifact_dirs: 12
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 50.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/food-safety-and-inspection-service/food-safety-and-inspection-service-2026-06-20T181357.png
security:
- kind: domain-security
  name: Food Safety and Inspection Service Domain Security
  slug: food-safety-and-inspection-service-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: food-safety-and-inspection-service
tags:
- Federal Government
- Food
- Food Safety
- Inspection
- Recalls
- Meat
- Poultry
- Eggs
website: https://www.fsis.usda.gov/
---
