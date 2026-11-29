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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: IMF Data Agentic Access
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
artifact_total: 19
collections:
- collection_type: open
  name: IMF SDMX 3.0 Data API
  slug: open-imf-data-api
- collection_type: open
  name: IMF SDMX 3.0 Data Structure API
  slug: open-imf-structure-api
common:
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
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/IMFStatistics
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
- group: other
  title: ''
  type: X
  url: https://x.com/IMFData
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
  name: IMF Data Finops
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
jsonld:
- class_count: 39
  name: context Context
  property_count: 10
  slug: context
- class_count: 0
  name: Imf Api Context
  property_count: 0
  slug: imf-api
layout: provider
modified: '2026-09-16'
name: IMF Data
nav: Providers
network: true
overview: 'IMF Data publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Structure API, and 1 more. Tagged areas include Financial Data, Economic Indicators, Balance of Payments, Exchange Rates, and International Finance.


  The IMF Data catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  IMF Data''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: IMF Data Plans Pricing
  plan_count: 1
  slug: imf-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: IMF Data Rate Limits
  slug: imf-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: IMF Data — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: imf-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.25
      facet: regulatory
      mean: 19.5
      score: 4.5
      weight: 0.15
    base: 30.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.99
  coverage:
    artifact_dirs: 17
    catalog_earned: 55.3
    catalog_earned_first_party: 0.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 61.5
    developer_ergonomics: 7.1
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/imf/imf-2026-06-20T183250.png
security:
- kind: domain-security
  name: IMF Data Domain Security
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
