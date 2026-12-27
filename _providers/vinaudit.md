---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: VINaudit Agentic Access
  operation_count: 10
  slug: vinaudit-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 4
apis:
- description: 'Retrieve standardized vehicle specifications by VIN or year/make/model/trim including engine details, transmission, fuel economy, dimensions, colors, equipment, NHTSA recalls, warranties, and vehicle '
  name: VINaudit Vehicle Specifications API
  slug: vinaudit-vehicle-specifications-api
- description: Estimate the current market value of a vehicle using aggregated data from millions of recent sale listings, returning low, average, and high-end values with a statistical certainty score.
  name: VINaudit Vehicle Market Value API
  slug: vinaudit-vehicle-market-value-api
- description: Calculate 5-year total cost of ownership by VIN, factoring in depreciation, insurance, fuel, maintenance, repairs, and taxes.
  name: VINaudit Vehicle Ownership Cost API
  slug: vinaudit-vehicle-ownership-cost-api
- description: Access original stock vehicle images by make, model, year, and trim. Beta API providing clean, professional car images retrieved by VIN or year/make/model/trim.
  name: VINaudit Vehicle Image API
  slug: vinaudit-vehicle-image-api
- baseURL: https://api.vinaudit.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Getownershipcost.php API from VINaudit — 1 operation(s) for getownershipcost.php.
  name: VINaudit Getownershipcost.php API
  slug: vinaudit-getownershipcost-php-api
- baseURL: https://api.vinaudit.com
  baseurl_source: declared
  description: The Pullreport API from VINaudit — 1 operation(s) for pullreport.
  name: VINaudit Pullreport API
  slug: vinaudit-pullreport-api
- baseURL: https://api.vinaudit.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Query API from VINaudit — 1 operation(s) for query.
  name: VINaudit Query API
  slug: vinaudit-query-api
- baseURL: https://api.vinaudit.com
  baseurl_source: declared
  description: The Report API from VINaudit — 1 operation(s) for report.
  name: VINaudit Report API
  slug: vinaudit-report-api
- baseURL: https://api.vinaudit.com
  baseurl_source: declared
  description: The Selections API from VINaudit — 1 operation(s) for selections.
  name: VINaudit Selections API
  slug: vinaudit-selections-api
- baseURL: https://api.vinaudit.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Specifications API from VINaudit — 1 operation(s) for specifications.
  name: VINaudit Specifications API
  slug: vinaudit-specifications-api
- baseURL: https://specifications.vinaudit.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Market Value API from VINaudit — 1 operation(s) for market value.
  name: VINaudit Market Value API
  slug: vinaudit-market-value-api
artifact_total: 32
collections:
- collection_type: open
  name: VINaudit Vehicle History Getownershipcost.php API
  slug: open-vinaudit-getownershipcost-php-api
- collection_type: open
  name: VINaudit Vehicle History Getownershipcost.php Marketvalue API
  slug: open-vinaudit-marketvalue-api
- collection_type: open
  name: VINaudit Vehicle History Getownershipcost.php Pullreport API
  slug: open-vinaudit-pullreport-api
- collection_type: open
  name: VINaudit Vehicle History Getownershipcost.php Query API
  slug: open-vinaudit-query-api
- collection_type: open
  name: VINaudit Vehicle History Getownershipcost.php Report API
  slug: open-vinaudit-report-api
- collection_type: open
  name: VINaudit Vehicle History Getownershipcost.php Selections API
  slug: open-vinaudit-selections-api
- collection_type: open
  name: VINaudit Vehicle History Getownershipcost.php Specifications API
  slug: open-vinaudit-specifications-api
common:
- group: agent
  href: https://artifacts.apis.io/vinaudit/agentic-access/vinaudit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vinaudit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vinaudit/security/vinaudit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vinaudit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vinaudit.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.vinaudit.com/vehicle-data-api
- group: docs
  title: ''
  type: Developer Guide
  url: https://www.vinaudit.com/vin-api-developers-guide
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/revdapp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vinaudit
- group: company
  title: ''
  type: Blog
  url: https://www.vinaudit.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vinaudit.com/affordable-vs-premium-vehicle-history-api
- group: other
  title: ''
  type: X
  url: https://twitter.com/vinauditllc
- group: commercial
  href: https://artifacts.apis.io/vinaudit/plans/vinaudit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vinaudit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vinaudit/rate-limits/vinaudit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vinaudit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vinaudit/finops/vinaudit-finops.yml
  title: ''
  type: FinOps
  url: finops/vinaudit-finops.yml
created: '2026-06-13'
description: Vehicle history and VIN decoding REST API for accessing accident records, title information, mileage history, ownership records, and NHTSA recall data for any US vehicle. VINaudit is an NMVTIS-approved data provider offering vehicle history, specifications, market value, ownership cost, and vehicle image APIs.
examples:
- key_count: 3
  name: VINaudit Market Value Example
  slug: vinaudit-market-value-example
- key_count: 3
  name: VINaudit Query Vin Example
  slug: vinaudit-query-vin-example
- key_count: 3
  name: VINaudit Vehicle Specifications Example
  slug: vinaudit-vehicle-specifications-example
finops:
- has_sources: false
  method: generated
  name: VINaudit Finops
  primary_unit: ''
  service_category: ''
  slug: vinaudit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vinaudit.png
json_schemas:
- name: VINaudit Vehicle History Report
  property_count: 18
  slug: vinaudit-vehicle-history
- name: VINaudit Vehicle Market Value
  property_count: 14
  slug: vinaudit-vehicle-market-value
- name: VINaudit Vehicle Ownership Cost
  property_count: 14
  slug: vinaudit-vehicle-ownership-cost
- name: VINaudit Vehicle Specifications
  property_count: 10
  slug: vinaudit-vehicle-specifications
jsonld:
- class_count: 0
  name: Vinaudit Context
  property_count: 43
  slug: vinaudit-context
layout: provider
modified: '2026-06-13'
name: VINaudit
nav: Providers
network: true
overview: 'VINaudit publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Getownershipcost.php API, Pullreport API, Query API, and 8 more. Tagged areas include Vehicle History, VIN Decoding, Automotive, NMVTIS, and Vehicle Specifications.


  The VINaudit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VINaudit''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: VINaudit Plans Pricing
  plan_count: 4
  slug: vinaudit-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: VINaudit Rate Limits
  slug: vinaudit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: VINaudit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vinaudit-jsonschema-spectral-rules
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.73
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 56.8
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 25.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vinaudit/vinaudit-2026-06-20T201030.png
security:
- kind: domain-security
  name: VINaudit Domain Security
  slug: vinaudit-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vinaudit
tags:
- Vehicle History
- VIN Decoding
- Automotive
- NMVTIS
- Vehicle Specifications
- Market Value
- Recall Data
- REST
website: https://www.vinaudit.com
---
