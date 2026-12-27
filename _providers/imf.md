---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: International Monetary Fund Agentic Access
  operation_count: 5
  slug: imf-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.imf.org/external/sdmx/3.0
  baseurl_source: declared
  description: Retrieve actual statistical data observations from IMF datasets
  name: IMF Data API
  slug: imf-data-api
- baseURL: https://api.imf.org/external/sdmx/3.0
  baseurl_source: declared
  conformant_ops: 1
  description: Retrieve dataset metadata including dataflows, data structures, codelists, and concept schemes
  name: IMF Data Structure API
  slug: imf-structure-api
artifact_total: 25
collections:
- collection_type: open
  name: IMF SDMX 3.0 Data API
  slug: open-imf-data-api
- collection_type: open
  name: IMF SDMX 3.0 Data Structure API
  slug: open-imf-structure-api
common:
- group: design
  href: https://artifacts.apis.io/imf/rules/imf-rules.yml
  title: ''
  type: Spectral
  url: rules/imf-rules.yml
- group: design
  href: https://artifacts.apis.io/imf/rules/imf-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/imf-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/imf/json-ld/imf-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/imf-context.jsonld
- group: design
  href: https://artifacts.apis.io/imf/vocabulary/imf-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imf-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/imf/data-model/imf-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imf-data-model.yml
- group: design
  href: https://artifacts.apis.io/imf/errors/imf-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/imf-problem-types.yml
- group: design
  href: https://artifacts.apis.io/imf/conformance/imf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imf-conformance.yml
- group: other
  href: https://artifacts.apis.io/imf/hosts/imf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imf-hosts.yml
- group: other
  href: https://artifacts.apis.io/imf/vendors/imf-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imf-vendors.yml
- group: agent
  href: https://artifacts.apis.io/imf/agentic-access/imf-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/imf-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/imf/security/imf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.imf.org/en/Data
- group: docs
  title: ''
  type: Documentation
  url: https://datahelp.imf.org/knowledgebase/articles/667294-using-json-restful-web-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/international-monetary-fund
- group: company
  title: ''
  type: Blog
  url: https://www.imf.org/en/Blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.imf.org/en/Data
- group: operate
  title: ''
  type: StatusPage
  url: https://data.imf.org/
- group: commercial
  href: https://artifacts.apis.io/imf/plans/imf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imf-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/imf/rate-limits/imf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/imf-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/imf/finops/imf-finops.yml
  title: ''
  type: FinOps
  url: finops/imf-finops.yml
created: '2026-06-13'
description: International Monetary Fund data REST API for accessing financial statistics, economic indicators, balance of payments, exchange rates, and international financial data. The API follows the SDMX 3.0 standard and provides access to hundreds of datasets covering macroeconomic indicators, fiscal monitor data, monetary and financial statistics, government finance statistics, and balance of payments across IMF member countries.
examples:
- key_count: 2
  name: Get Codelist Response
  slug: get-codelist-response
- key_count: 2
  name: Get Data Response
  slug: get-data-response
- key_count: 2
  name: List Dataflows Response
  slug: list-dataflows-response
finops:
- has_sources: false
  method: generated
  name: International Monetary Fund Finops
  primary_unit: ''
  service_category: ''
  slug: imf-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/imf.png
json_schemas:
- name: Codelist
  property_count: 5
  slug: codelist
- name: DataMessage
  property_count: 2
  slug: data-message
- name: DataStructure
  property_count: 3
  slug: data-structure
- name: Dataflow
  property_count: 6
  slug: dataflow
- name: Codelist
  property_count: 3
  slug: imf-codelist
- name: DataMessage
  property_count: 2
  slug: imf-data-message
- name: DataStructure
  property_count: 3
  slug: imf-data-structure
- name: Dataflow
  property_count: 6
  slug: imf-dataflow
jsonld:
- class_count: 39
  name: context Context
  property_count: 10
  slug: context
- class_count: 0
  name: Imf Api Context
  property_count: 0
  slug: imf-api
- class_count: 6
  name: Imf Context
  property_count: 17
  slug: imf-context
layout: provider
modified: '2026-09-16'
name: International Monetary Fund
nav: Providers
network: true
overview: 'International Monetary Fund publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: IMF Data API and IMF Data Structure API. Tagged areas include Financial Data, Economic Indicators, Balance of Payments, Exchange Rates, and International Finance.


  The International Monetary Fund catalog on APIs.io includes 3 JSON-LD contexts and 2 Spectral governance rulesets.


  International Monetary Fund''s developer surface includes documentation, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: International Monetary Fund Plans Pricing
  plan_count: 1
  slug: imf-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: International Monetary Fund Rate Limits
  slug: imf-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: International Monetary Fund — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: imf-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: International Monetary Fund API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: imf-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 19.5
      score: 6.3
      weight: 0.15
    base: 32.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.83
  coverage:
    artifact_dirs: 27
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 30.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/imf/imf-2026-06-20T183250.png
security:
- kind: domain-security
  name: International Monetary Fund Domain Security
  slug: imf-domain-security
  summary_line: TLSv1.3 · DMARC
slug: imf
tags:
- Financial Data
- Economic Indicators
- Balance of Payments
- Exchange Rates
- International Finance
- SDMX
- Macroeconomics
- Fiscal Policy
- Monetary Statistics
- Government Finance
website: https://www.imf.org/en/Data
---
