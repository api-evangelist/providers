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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: US AbilityOne Commission Agentic Access
  operation_count: 6
  slug: us-abilityone-commission-agentic-access
  summary_line: 6 operations
api_count: 4
apis:
- baseURL: https://plims.abilityone.gov
  baseurl_source: declared
  description: Nonprofit agencies participating in the AbilityOne program
  name: US AbilityOne Commission Agencies API
  slug: us-abilityone-commission-agencies-api
- baseURL: https://plims.abilityone.gov
  baseurl_source: declared
  description: AbilityOne Procurement List products identified by NSN
  name: US AbilityOne Commission Products API
  slug: us-abilityone-commission-products-api
- baseURL: https://plims.abilityone.gov
  baseurl_source: declared
  description: Procurement list reports and data downloads
  name: US AbilityOne Commission Reports API
  slug: us-abilityone-commission-reports-api
- baseURL: https://plims.abilityone.gov
  baseurl_source: declared
  description: AbilityOne Procurement List services
  name: US AbilityOne Commission Services API
  slug: us-abilityone-commission-services-api
artifact_total: 53
collections:
- collection_type: open
  name: AbilityOne Procurement List API
  slug: open-abilityone-procurement-list-api
- collection_type: open
  name: AbilityOne Procurement List Agencies API
  slug: open-us-abilityone-commission-agencies-api
- collection_type: open
  name: AbilityOne Procurement List Agencies Products API
  slug: open-us-abilityone-commission-products-api
- collection_type: open
  name: AbilityOne Procurement List Agencies Reports API
  slug: open-us-abilityone-commission-reports-api
- collection_type: open
  name: AbilityOne Procurement List Agencies Services API
  slug: open-us-abilityone-commission-services-api
common:
- group: commercial
  href: https://artifacts.apis.io/us-abilityone-commission/plans/us-abilityone-commission-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-abilityone-commission-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-abilityone-commission/rate-limits/us-abilityone-commission-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-abilityone-commission-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-abilityone-commission/finops/us-abilityone-commission-finops.yml
  title: ''
  type: FinOps
  url: finops/us-abilityone-commission-finops.yml
- group: agent
  href: https://artifacts.apis.io/us-abilityone-commission/agentic-access/us-abilityone-commission-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/us-abilityone-commission-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/us-abilityone-commission/security/us-abilityone-commission-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-abilityone-commission-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/us-abilityone-commission
- group: company
  title: ''
  type: Website
  url: https://www.abilityone.gov
- group: start
  title: PLIMS - Procurement List Information Management System
  type: Portal
  url: https://plims.abilityone.gov
- group: docs
  title: ''
  type: Documentation
  url: https://www.abilityone.gov/procurement_list/
- group: other
  title: Procurement List Data Downloads
  type: DataAPI
  url: https://plims.abilityone.gov/reports/
- group: design
  href: https://artifacts.apis.io/us-abilityone-commission/json-ld/us-abilityone-commission-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/us-abilityone-commission-context.jsonld
- group: design
  href: https://artifacts.apis.io/us-abilityone-commission/rules/us-abilityone-commission-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/us-abilityone-commission-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/us-abilityone-commission/vocabulary/us-abilityone-commission-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/us-abilityone-commission-vocabulary.yaml
created: '2024-11-20'
description: The US AbilityOne Commission is an independent federal agency that administers the AbilityOne Program, which creates employment opportunities for individuals who are blind or have significant disabilities. Operating under the Javits-Wagner-O'Day (JWOD) Act, the Commission maintains the AbilityOne Procurement List — a catalog of products and services that federal agencies are required to purchase from qualified nonprofit agencies employing people who are blind or have significant disabilities. The PLIMS (Procurement List Information Management System) provides web-based search access to the products and services list. Two central nonprofit agencies, NIB (National Industries for the Blind) and SourceAmerica, manage the affiliated nonprofit network.
examples:
- key_count: 10
  name: Procurement List Api Agency Example
  slug: procurement-list-api-agency-example
- key_count: 2
  name: Procurement List Api Agencylistresponse Example
  slug: procurement-list-api-agencylistresponse-example
- key_count: 3
  name: Procurement List Api Apierror Example
  slug: procurement-list-api-apierror-example
- key_count: 11
  name: Procurement List Api Product Example
  slug: procurement-list-api-product-example
- key_count: 4
  name: Procurement List Api Productsearchresponse Example
  slug: procurement-list-api-productsearchresponse-example
- key_count: 9
  name: Procurement List Api Service Example
  slug: procurement-list-api-service-example
- key_count: 4
  name: Procurement List Api Servicesearchresponse Example
  slug: procurement-list-api-servicesearchresponse-example
features:
- description: Web-based search of the AbilityOne Procurement List by NSN, product description, agency, and nonprofit affiliate via PLIMS.
  name: Procurement List Search
- description: Searchable and downloadable catalog of products on the AbilityOne Procurement List, identified by National Stock Number (NSN).
  name: Products List
- description: Searchable catalog of services on the AbilityOne Procurement List, organized by service category and performing nonprofit agency.
  name: Services List
- description: Directory of NIB-affiliated and SourceAmerica-affiliated nonprofit agencies that employ people who are blind or have significant disabilities.
  name: Nonprofit Agency Directory
- description: Downloadable Excel reports of the Procurement List products and services, nonprofit agency rosters, and distributor lists.
  name: Reports and Data Downloads
finops:
- has_sources: false
  method: generated
  name: US AbilityOne Commission Finops
  primary_unit: request
  service_category: API
  slug: us-abilityone-commission-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-abilityone-commission.png
integrations:
- description: Central nonprofit agency managing blind-employing organizations participating in the AbilityOne program.
  name: NIB (National Industries for the Blind)
- description: Central nonprofit agency managing organizations employing people with significant disabilities in the AbilityOne program.
  name: SourceAmerica
- description: GSA procurement platform where AbilityOne products are listed and available for federal purchase.
  name: GSA Advantage
- description: System for Award Management integration for federal contract and acquisition data linked to AbilityOne awards.
  name: SAM.gov
- description: Federal Procurement Data System tracking AbilityOne program spending and contract awards across federal agencies.
  name: FPDS
json_schemas:
- name: Agency
  property_count: 10
  slug: procurement-list-api-agency
- name: AgencyListResponse
  property_count: 2
  slug: procurement-list-api-agencylistresponse
- name: APIError
  property_count: 3
  slug: procurement-list-api-apierror
- name: Product
  property_count: 11
  slug: procurement-list-api-product
- name: ProductSearchResponse
  property_count: 4
  slug: procurement-list-api-productsearchresponse
- name: Service
  property_count: 9
  slug: procurement-list-api-service
- name: ServiceSearchResponse
  property_count: 4
  slug: procurement-list-api-servicesearchresponse
- name: AgencyListResponse
  property_count: 2
  slug: us-abilityone-commission-agency-list-response
json_structures:
- name: Procurement List Api Agency Structure
  property_count: 0
  slug: procurement-list-api-agency-structure
- name: Procurement List Api Agencylistresponse Structure
  property_count: 0
  slug: procurement-list-api-agencylistresponse-structure
- name: Procurement List Api Apierror Structure
  property_count: 0
  slug: procurement-list-api-apierror-structure
- name: Procurement List Api Product Structure
  property_count: 0
  slug: procurement-list-api-product-structure
- name: Procurement List Api Productsearchresponse Structure
  property_count: 0
  slug: procurement-list-api-productsearchresponse-structure
- name: Procurement List Api Service Structure
  property_count: 0
  slug: procurement-list-api-service-structure
- name: Procurement List Api Servicesearchresponse Structure
  property_count: 0
  slug: procurement-list-api-servicesearchresponse-structure
jsonld:
- class_count: 23
  name: Us Abilityone Commission Context
  property_count: 16
  slug: us-abilityone-commission-context
layout: provider
modified: '2026-05-19'
name: US AbilityOne Commission
nav: Providers
network: true
overview: 'US AbilityOne Commission is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Agencies API, Products API, Reports API, and 1 more. Tagged areas include Federal Government, Disability Employment, Procurement, Non-Profit, and Accessibility.


  The US AbilityOne Commission catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  US AbilityOne Commission''s developer surface includes developer portal, documentation, and 11 more developer resources.'
plans:
- name: US AbilityOne Commission Plans Pricing
  plan_count: 3
  slug: us-abilityone-commission-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: US AbilityOne Commission Rate Limits
  slug: us-abilityone-commission-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US AbilityOne Commission — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: us-abilityone-commission-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: US AbilityOne Commission API Rules
  rule_count: 33
  severity_counts:
    error: 7
    hint: 7
    info: 1
    warn: 18
  slug: us-abilityone-commission-spectral-rules
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.3
      score: 6.9
      weight: 0.15
    base: 23.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.53
  coverage:
    artifact_dirs: 16
    catalog_earned: 71.4
    catalog_earned_first_party: 0.0
    catalog_gap: 43.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 28.6
    developer_ergonomics: 18.6
    discoverability: 71.4
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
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
screenshot: https://apis.io/screenshots/us-abilityone-commission/us-abilityone-commission-2026-06-20T200541.png
security:
- kind: domain-security
  name: US AbilityOne Commission Domain Security
  slug: us-abilityone-commission-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: us-abilityone-commission
tags:
- Federal Government
- Disability Employment
- Procurement
- Non-Profit
- Accessibility
use_cases:
- description: Federal contracting officers verifying mandatory source requirements for AbilityOne products and services before placing orders.
  name: Federal Acquisition Compliance
- description: Defense and civilian agencies searching by NSN to determine if a product must be procured through the AbilityOne program.
  name: Procurement List Lookup
- description: Federal buyers identifying which nonprofit agency supplies a specific product or service in their geographic region.
  name: Nonprofit Agency Discovery
- description: Authorized distributors accessing the Procurement List to maintain current product catalogs and pricing.
  name: Distributor Integration
website: https://www.abilityone.gov
---
