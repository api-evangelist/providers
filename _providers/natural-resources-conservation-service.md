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
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Natural Resources Conservation Service Agentic Access
  operation_count: 4
  slug: natural-resources-conservation-service-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- description: Soil Data Access (SDA) is a USDA-NRCS web service that supports ad hoc query and real-time delivery of official soil survey data (SSURGO and STATSGO2) for any user-defined geographic area. The service
  name: NRCS Soil Data Access
  slug: soil-data-access-api
- baseURL: https://sdmdataaccess.nrcs.usda.gov
  baseurl_source: declared
  description: The Query API from Natural Resources Conservation Service — 1 operation(s) for query.
  name: Natural Resources Conservation Service Query API
  slug: natural-resources-conservation-service-query-api
- baseURL: https://sdmdataaccess.nrcs.usda.gov
  baseurl_source: declared
  description: The SOAP API from Natural Resources Conservation Service — 1 operation(s) for soap.
  name: Natural Resources Conservation Service SOAP API
  slug: natural-resources-conservation-service-soap-api
- baseURL: https://sdmdataaccess.nrcs.usda.gov
  baseurl_source: declared
  description: The Spatial API from Natural Resources Conservation Service — 2 operation(s) for spatial.
  name: Natural Resources Conservation Service Spatial API
  slug: natural-resources-conservation-service-spatial-api
artifact_total: 14
collections:
- collection_type: open
  name: USDA NRCS Soil Data Access Query API
  slug: open-natural-resources-conservation-service-query-api
- collection_type: open
  name: USDA NRCS Soil Data Access Query SOAP API
  slug: open-natural-resources-conservation-service-soap-api
- collection_type: open
  name: USDA NRCS Soil Data Access Query Spatial API
  slug: open-natural-resources-conservation-service-spatial-api
- collection_type: open
  name: USDA NRCS Soil Data Access
  slug: open-natural-resources-conservation-service
common:
- group: commercial
  href: https://artifacts.apis.io/natural-resources-conservation-service/plans/natural-resources-conservation-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/natural-resources-conservation-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/natural-resources-conservation-service/rate-limits/natural-resources-conservation-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/natural-resources-conservation-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/natural-resources-conservation-service/finops/natural-resources-conservation-service-finops.yml
  title: ''
  type: FinOps
  url: finops/natural-resources-conservation-service-finops.yml
- group: agent
  href: https://artifacts.apis.io/natural-resources-conservation-service/agentic-access/natural-resources-conservation-service-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/natural-resources-conservation-service-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/natural-resources-conservation-service/security/natural-resources-conservation-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/natural-resources-conservation-service-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/USDA-NRCS
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/natural-resources-conservation-service
- group: company
  title: ''
  type: Website
  url: https://www.nrcs.usda.gov
- group: docs
  title: ''
  type: Documentation
  url: https://www.nrcs.usda.gov/resources/data-and-reports
- group: other
  title: ''
  type: Data
  url: https://sdmdataaccess.nrcs.usda.gov
created: '2024-12-03'
description: The Natural Resources Conservation Service (NRCS) is a federal agency under the United States Department of Agriculture that works to help farmers, ranchers, and landowners conserve and protect natural resources. They provide technical assistance, financial assistance, and conservation planning to help individuals and communities implement conservation practices that improve soil health, water quality, and wildlife habitat.
finops:
- has_sources: false
  method: generated
  name: Natural Resources Conservation Service Finops
  primary_unit: request
  service_category: API
  slug: natural-resources-conservation-service-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/natural-resources-conservation-service.png
layout: provider
modified: '2026-05-02'
name: Natural Resources Conservation Service
nav: Providers
network: true
overview: 'Natural Resources Conservation Service publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Query API, SOAP API, Spatial API, and 1 more. Tagged areas include Federal Government, Agriculture, Conservation, Soil, and Natural Resources.


  The Natural Resources Conservation Service catalog on APIs.io includes 1 Spectral governance ruleset.


  Natural Resources Conservation Service''s developer surface includes documentation and 9 more developer resources.'
plans:
- name: Natural Resources Conservation Service Plans Pricing
  plan_count: 3
  slug: natural-resources-conservation-service-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Natural Resources Conservation Service Rate Limits
  slug: natural-resources-conservation-service-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Natural Resources Conservation Service API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: natural-resources-conservation-service-rules
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.19
  coverage:
    artifact_dirs: 13
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.6
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/natural-resources-conservation-service/natural-resources-conservation-service-2026-06-20T190054.png
security:
- kind: domain-security
  name: Natural Resources Conservation Service Domain Security
  slug: natural-resources-conservation-service-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: natural-resources-conservation-service
tags:
- Federal Government
- Agriculture
- Conservation
- Soil
- Natural Resources
website: https://www.nrcs.usda.gov
---
