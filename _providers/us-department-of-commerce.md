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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: US Department of Commerce Agentic Access
  operation_count: 5
  slug: us-department-of-commerce-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: The Census Bureau's Data API provides access to a broad range of demographic, economic, and geographic datasets including the American Community Survey, Decennial Census, Economic Census, and speciali
  name: US Census Bureau Data API
  slug: census-bureau-api
- description: The Bureau of Economic Analysis API provides access to national, regional, and international economic data including GDP, personal income, corporate profits, international trade and investment, and in
  name: Bureau of Economic Analysis API
  slug: bea-api
- description: The International Trade Administration Data Services Platform provides authoritative information on U.S. exporting and international trade, aggregating data from multiple federal agencies including th
  name: International Trade Administration Trade Data API
  slug: ita-trade-api
- description: The NOAA Climate Data Online Web Services API provides access to climate data including temperature, precipitation, wind, and weather observations from NOAA's National Centers for Environmental Inform
  name: NOAA Climate and Weather API
  slug: noaa-api
- description: The National Institute of Standards and Technology provides a Data Discovery API giving access to NIST's public data collections and research datasets covering materials science, chemistry, physics, e
  name: NIST Data Discovery API
  slug: nist-api
- description: The Commerce Data Hub Open Data Portal API (version 2.3) provides REST access to the Department of Commerce's open data catalog with rich search capabilities for discovering and accessing Commerce dat
  name: Commerce Data Hub Open Data Portal API
  slug: commerce-data-hub-api
- baseURL: https://www.commerce.gov
  baseurl_source: spec
  description: Blog posts published on Commerce.gov
  name: US Department of Commerce Blogs API
  slug: us-department-of-commerce-blogs-api
- baseURL: https://www.commerce.gov
  baseurl_source: spec
  description: Images published on Commerce.gov
  name: US Department of Commerce Images API
  slug: us-department-of-commerce-images-api
- baseURL: https://www.commerce.gov
  baseurl_source: spec
  description: News articles published on Commerce.gov
  name: US Department of Commerce News API
  slug: us-department-of-commerce-news-api
artifact_total: 24
collections:
- collection_type: open
  name: Commerce.gov API
  slug: open-commerce-gov-api
- collection_type: open
  name: Commerce.gov Blogs API
  slug: open-us-department-of-commerce-blogs-api
- collection_type: open
  name: Commerce.gov Blogs Images API
  slug: open-us-department-of-commerce-images-api
- collection_type: open
  name: Commerce.gov Blogs News API
  slug: open-us-department-of-commerce-news-api
common:
- group: commercial
  href: https://artifacts.apis.io/us-department-of-commerce/plans/us-department-of-commerce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-department-of-commerce-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-department-of-commerce/rate-limits/us-department-of-commerce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-department-of-commerce-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-department-of-commerce/finops/us-department-of-commerce-finops.yml
  title: ''
  type: FinOps
  url: finops/us-department-of-commerce-finops.yml
- group: agent
  href: https://artifacts.apis.io/us-department-of-commerce/agentic-access/us-department-of-commerce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/us-department-of-commerce-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/us-department-of-commerce/security/us-department-of-commerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-department-of-commerce-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/commercegov
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/u-s-department-of-commerce
created: '2024-12-03'
description: The US Department of Commerce is responsible for promoting economic growth and job creation in the United States. It oversees various programs and initiatives aimed at supporting businesses, industries, and communities across the country. The department works to ensure fair trade practices, protect intellectual property, and promote innovation and entrepreneurship. It also collects and analyzes economic data to inform policy decisions and help businesses make informed decisions. The Commerce Department houses bureaus including the Census Bureau, Bureau of Economic Analysis, International Trade Administration, NOAA, and NIST, each offering public APIs for their respective data domains.
examples:
- key_count: 3
  name: Commerce Gov List News Example
  slug: commerce-gov-list-news-example
finops:
- has_sources: true
  method: generated
  name: US Department of Commerce Finops
  primary_unit: ''
  service_category: Government Open Data
  slug: us-department-of-commerce-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-department-of-commerce.png
json_schemas:
- name: Commerce.gov News Article
  property_count: 9
  slug: commerce-gov-news-article
json_structures:
- name: Commerce Gov News Article Structure
  property_count: 0
  slug: commerce-gov-news-article-structure
jsonld:
- class_count: 11
  name: Us Department Of Commerce Context
  property_count: 6
  slug: us-department-of-commerce-context
layout: provider
modified: '2026-05-19'
name: US Department of Commerce
nav: Providers
network: true
overview: 'US Department of Commerce publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Blogs API, Images API, News API, and 6 more. Tagged areas include Commerce, Federal Government, Open Data, Trade, and Economic Data.


  The US Department of Commerce catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.'
plans:
- name: US Department of Commerce Plans Pricing
  plan_count: 1
  slug: us-department-of-commerce-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: US Department of Commerce Rate Limits
  slug: us-department-of-commerce-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: US Department of Commerce — commerce gov api rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 7
  slug: commerce-gov-api-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US Department of Commerce — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: us-department-of-commerce-jsonschema-spectral-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 13.3
      score: 9.1
      weight: 0.15
    base: 25.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.95
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 55.9
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.0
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
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/us-department-of-commerce/us-department-of-commerce-2026-06-20T200620.png
security:
- kind: domain-security
  name: US Department of Commerce Domain Security
  slug: us-department-of-commerce-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: us-department-of-commerce
tags:
- Commerce
- Federal Government
- Open Data
- Trade
- Economic Data
- Climate
- Standards
---
