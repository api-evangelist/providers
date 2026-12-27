---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    pagination_ratio: na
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
  score: 17.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SAM.gov Agentic Access
  operation_count: 3
  slug: sam.gov-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: The Get Opportunities Public API provides all published contract opportunity details based on request parameters. Returns solicitation notices, awards, and pre-solicitations from SAM.gov. Rate limited
  name: SAM.gov Get Opportunities Public API
  slug: get-opportunities-api
- description: 'The Opportunity Management API allows authorized users to programmatically submit, update, and manage contract opportunity notices in SAM.gov. Requires federal government or contractor system account '
  name: SAM.gov Opportunity Management API
  slug: opportunities-management-api
- description: The Entity Management API provides detailed entity (vendor/contractor) information from SAM.gov including registration status, hierarchy, security levels, points of contact, and certifications. Used t
  name: SAM.gov Entity Management API
  slug: entity-management-api
- description: The Federal Hierarchy Public API allows non-federal users to retrieve Federal Organization details down to the office level. Used to look up agency and organizational hierarchy for federal procurement
  name: SAM.gov Federal Hierarchy Public API
  slug: federal-hierarchy-public-api
- description: The Contract Awards API provides access to federal contract award information from SAM.gov, including award details, vendor information, award amounts, and performance period data.
  name: SAM.gov Contract Awards API
  slug: contract-awards-api
- baseURL: https://api.sam.gov
  baseurl_source: spec
  description: City lookup and validation
  name: SAM.gov Cities API
  slug: sam.gov-cities-api
- baseURL: https://api.sam.gov
  baseurl_source: spec
  description: State and province lookup
  name: SAM.gov States API
  slug: sam.gov-states-api
- baseURL: https://api.sam.gov
  baseurl_source: spec
  description: ZIP code validation
  name: SAM.gov ZIP Codes API
  slug: sam.gov-zip-codes-api
artifact_total: 27
collections:
- collection_type: open
  name: SAM.gov Public Location Services API
  slug: open-sam-gov-location-services
- collection_type: open
  name: SAM.gov Public Location Services Cities API
  slug: open-sam
- collection_type: open
  name: SAM.gov Public Location Services Cities States API
  slug: open-sam
- collection_type: open
  name: SAM.gov Public Location Services Cities ZIP Codes API
  slug: open-sam
common:
- group: commercial
  href: https://artifacts.apis.io/sam.gov/plans/sam.gov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sam.gov-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sam.gov/rate-limits/sam.gov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sam.gov-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sam.gov/finops/sam.gov-finops.yml
  title: ''
  type: FinOps
  url: finops/sam.gov-finops.yml
- group: agent
  href: https://artifacts.apis.io/sam.gov/agentic-access/sam.gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sam.gov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sam.gov/security/sam.gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sam.gov-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sam.gov
- group: start
  title: ''
  type: Portal
  url: https://open.gsa.gov/api/
- group: docs
  title: ''
  type: Documentation
  url: https://open.gsa.gov/api/
- group: auth
  title: ''
  type: APIKey
  url: https://open.gsa.gov/api/get-opportunities-public-api/#getting-started
- group: build
  title: ''
  type: GitHub
  url: https://github.com/GSA
- group: other
  title: ''
  type: DataCatalog
  url: https://catalog.data.gov
- group: operate
  title: ''
  type: StatusPage
  url: https://sam.gov/status
created: '2024-03-29'
description: SAM.gov (System for Award Management) is the official US government system for vendor registration and federal procurement. Operated by the General Services Administration (GSA), SAM.gov consolidates multiple legacy acquisition systems and provides APIs for contract opportunities, entity management, federal hierarchy, and location validation services.
examples:
- key_count: 2
  name: Sam Gov Get Cities Example
  slug: sam-gov-get-cities-example
- key_count: 2
  name: Sam Gov Validate Zip Example
  slug: sam-gov-validate-zip-example
finops:
- has_sources: true
  method: generated
  name: SAM.gov Finops
  primary_unit: ''
  service_category: Federal Government / Procurement Data
  slug: sam.gov-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sam.gov.png
json_schemas:
- name: SAM.gov City
  property_count: 9
  slug: sam-gov-city
- name: SAM.gov Contract Opportunity
  property_count: 21
  slug: sam-gov-opportunity
json_structures:
- name: Sam Gov City Structure
  property_count: 0
  slug: sam-gov-city-structure
- name: Sam Gov Opportunity Structure
  property_count: 0
  slug: sam-gov-opportunity-structure
- name: SAM.gov Structure
  property_count: 0
  slug: sam.gov-structure
jsonld:
- class_count: 0
  name: Sam Gov Context
  property_count: 5
  slug: sam-gov-context
layout: provider
modified: '2026-05-19'
name: SAM.gov
nav: Providers
network: true
overview: 'SAM.gov publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Cities API, States API, ZIP Codes API, and 5 more. Tagged areas include Federal Government, Procurement, Contracts, Entity Management, and Location Services.


  The SAM.gov catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SAM.gov''s developer surface includes developer portal, documentation, GitHub presence, and 9 more developer resources.'
plans:
- name: SAM.gov Plans Pricing
  plan_count: 1
  slug: sam.gov-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: SAM.gov Rate Limits
  slug: sam.gov-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: SAM.gov — sam gov rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 2
    info: 0
    warn: 4
  slug: sam-gov-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SAM.gov — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sam.gov-jsonschema-spectral-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.3
      score: 6.9
      weight: 0.15
    base: 26.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.62
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 53.7
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.6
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
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sam.gov/sam.gov-2026-06-20T193356.png
security:
- kind: domain-security
  name: SAM.gov Domain Security
  slug: sam.gov-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sam.gov
tags:
- Federal Government
- Procurement
- Contracts
- Entity Management
- Location Services
- GSA
website: https://sam.gov
---
