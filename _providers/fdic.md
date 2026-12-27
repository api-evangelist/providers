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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FDIC Agentic Access
  operation_count: 8
  slug: fdic-agentic-access
  summary_line: 8 operations
api_count: 2
apis:
- baseURL: https://api.fdic.gov/banks
  baseurl_source: declared
  description: Demographics Information
  name: FDIC Demographics API
  slug: fdic-demographics-api
- baseURL: https://api.fdic.gov/banks
  baseurl_source: declared
  description: List of bank failures to date
  name: FDIC Failures API
  slug: fdic-failures-api
- baseURL: https://api.fdic.gov/banks
  baseurl_source: declared
  description: Financial Information
  name: FDIC Financials API
  slug: fdic-financials-api
- baseURL: https://api.fdic.gov/banks
  baseurl_source: declared
  description: Historical data from 1934 onward regarding financial institutions.
  name: FDIC Historical API
  slug: fdic-historical-api
- baseURL: https://api.fdic.gov/banks
  baseurl_source: declared
  description: List of structure change events
  name: FDIC History API
  slug: fdic-history-api
- baseURL: https://api.fdic.gov/banks
  baseurl_source: declared
  description: Financial institution demographic and location information
  name: FDIC Structure API
  slug: fdic-structure-api
- baseURL: https://api.fdic.gov/banks
  baseurl_source: declared
  description: List of Summary of Deposits
  name: FDIC Summary of Deposits API
  slug: fdic-summary-of-deposits-api
artifact_total: 35
collections:
- collection_type: open
  name: FDIC Bank Data API (Beta) Demographics API
  slug: open-fdic-demographics-api
- collection_type: open
  name: FDIC Bank Data API (Beta) Demographics Failures API
  slug: open-fdic-failures-api
- collection_type: open
  name: FDIC Bank Data API (Beta) Demographics Financials API
  slug: open-fdic-financials-api
- collection_type: open
  name: FDIC Bank Data API (Beta) Demographics Historical API
  slug: open-fdic-historical-api
- collection_type: open
  name: FDIC Bank Data API (Beta) Demographics History API
  slug: open-fdic-history-api
- collection_type: open
  name: FDIC Bank Data API (Beta) Demographics Structure API
  slug: open-fdic-structure-api
- collection_type: open
  name: FDIC Bank Data API (Beta) Demographics Summary of Deposits API
  slug: open-fdic-summary-of-deposits-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.fdic.gov/
- group: other
  href: https://artifacts.apis.io/fdic/vendors/fdic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fdic-vendors.yml
- group: design
  href: https://artifacts.apis.io/fdic/rules/fdic-rules.yml
  title: ''
  type: Spectral
  url: rules/fdic-rules.yml
- group: design
  href: https://artifacts.apis.io/fdic/rules/fdic-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fdic-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fdic/json-ld/fdic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fdic-context.jsonld
- group: design
  href: https://artifacts.apis.io/fdic/vocabulary/fdic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fdic-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fdic/data-model/fdic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fdic-data-model.yml
- group: design
  href: https://artifacts.apis.io/fdic/errors/fdic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fdic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fdic/conformance/fdic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fdic-conformance.yml
- group: other
  href: https://artifacts.apis.io/fdic/hosts/fdic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fdic-hosts.yml
- group: build
  href: https://artifacts.apis.io/fdic/integrations/fdic-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fdic-integration-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://www.fdic.gov/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fdic.gov/about/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.fdic.gov/about/leadership/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.fdic.gov/banks/docs
created: '2026-06-13'
description: The Federal Deposit Insurance Corporation (FDIC) provides the BankFind Suite REST API, offering developers programmatic access to publicly available data on FDIC-insured financial institutions. The API enables searching, filtering, and downloading information about bank institutions, branch locations, financial reports, structure change history, failed banks, and summary deposit data. All data is provided free of charge under the U.S. public domain license.
examples:
- key_count: 3
  name: FDIC Failure Example
  slug: fdic-failure-example
- key_count: 2
  name: FDIC Financials Example
  slug: fdic-financials-example
- key_count: 2
  name: FDIC Institution Example
  slug: fdic-institution-example
finops:
- has_sources: false
  method: generated
  name: FDIC Finops
  primary_unit: ''
  service_category: ''
  slug: fdic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fdic.png
json_schemas:
- name: demographics
  property_count: 0
  slug: fdic-demographics
- name: FDIC Bank Failure
  property_count: 12
  slug: fdic-failure
- name: FDIC Financial Report
  property_count: 12
  slug: fdic-financial
- name: history
  property_count: 0
  slug: fdic-history
- name: FDIC Institution
  property_count: 18
  slug: fdic-institution
- name: FDIC Institution Location
  property_count: 11
  slug: fdic-location
- name: metadata
  property_count: 3
  slug: fdic-metadata
- name: sod
  property_count: 0
  slug: fdic-sod
- name: summary
  property_count: 0
  slug: fdic-summary
- name: totals
  property_count: 1
  slug: fdic-totals
jsonld:
- class_count: 6
  name: Fdic Context
  property_count: 46
  slug: fdic-context
layout: provider
modified: '2026-06-13'
name: FDIC
nav: Providers
network: true
overview: 'FDIC publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Demographics API, Failures API, Financials API, and 4 more. Tagged areas include Banking, Finance, Government, FDIC, and Financial Data.


  The FDIC catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  FDIC''s developer surface includes support and 14 more developer resources.'
plans:
- name: FDIC Plans Pricing
  plan_count: 1
  slug: fdic-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: FDIC Rate Limits
  slug: fdic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: FDIC — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: fdic-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: FDIC API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: fdic-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 20.4
      score: 9.5
      weight: 0.15
    base: 35.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.04
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 31.8
    contract_quality: 68.9
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 4.8
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fdic/fdic-2026-06-20T181105.png
security:
- kind: domain-security
  name: FDIC Domain Security
  slug: fdic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fdic
tags:
- Banking
- Finance
- Government
- FDIC
- Financial Data
- Bank Data
- Regulatory
website: https://www.fdic.gov/
---
