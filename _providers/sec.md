---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: false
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: SEC EDGAR Agentic Access
  operation_count: 26
  slug: sec-agentic-access
  summary_line: 26 operations · 12 acting
api_count: 4
apis:
- baseURL: https://data.sec.gov
  baseurl_source: declared
  description: Historical values for a single XBRL concept
  name: SEC EDGAR Company Concept API
  slug: sec-company-concept-api
- baseURL: https://data.sec.gov
  baseurl_source: declared
  description: XBRL financial disclosures for a company
  name: SEC EDGAR Company Facts API
  slug: sec-company-facts-api
- baseURL: https://api.edgarfiling.sec.gov
  baseurl_source: contract
  description: This API reports the status of the EDGAR system. This resource requires presentation of a Filer API Token only.
  name: SEC EDGAR Operational Status API
  slug: sec-edgar-operational-status-api-api
- baseURL: https://api.edgarfiling.sec.gov
  baseurl_source: contract
  description: A set of API endpoints that allows you to verify permissions, get filer information, manage CCC, manage individuals, and manage delegations.
  name: SEC EDGAR Filer Management API
  slug: sec-filer-management-api-api
- baseURL: https://data.sec.gov
  baseurl_source: declared
  description: Cross-company data for a concept in a specific period
  name: SEC EDGAR Frames API
  slug: sec-frames-api
- baseURL: https://efts.sec.gov
  baseurl_source: contract
  description: Full-text search across EDGAR filing documents
  name: SEC EDGAR Search API
  slug: sec-search-api
- baseURL: https://api.edgarfiling.sec.gov
  baseurl_source: contract
  description: Submission of filings to EDGAR by API can be made through the Submission API. The Submission API requires the presentation of a Filer API Token in combination with a User API Token. Optionally, filers
  name: SEC EDGAR Submission API
  slug: sec-submission-api-api
- baseURL: https://api.edgarfiling.sec.gov
  baseurl_source: contract
  description: The Submission Status API provides information from the EDGAR system. It requires a Filer API Token and accession number(s). To obtain information about a submission through the Submission Status API,
  name: SEC EDGAR Submission Status API
  slug: sec-submission-status-api-api
- baseURL: https://data.sec.gov
  baseurl_source: declared
  description: Company filing history and metadata by CIK
  name: SEC EDGAR Submissions API
  slug: sec-submissions-api
- description: The SEC EDGAR (Electronic Data Gathering, Analysis, and Retrieval) system provides REST APIs for accessing company filings, XBRL financial data, and full-text search across SEC submissions. APIs deliv
  name: SEC EDGAR Company Filings API
  slug: sec-edgar-company-filings-api
- baseURL: https://data.sec.gov
  baseurl_source: declared
  description: Full-text search across all EDGAR filings
  name: SEC EDGAR Full-Text Search API
  slug: sec-full-text-search-api
- baseURL: https://data.sec.gov
  baseurl_source: declared
  description: Structured XBRL financial data
  name: SEC EDGAR XBRL API
  slug: sec-xbrl-api
artifact_total: 39
collections:
- collection_type: open
  name: SEC EDGAR Data Company Concept API
  slug: open-sec-company-concept-api
- collection_type: open
  name: SEC EDGAR Data Company Concept Company Facts API
  slug: open-sec-company-facts-api
- collection_type: open
  name: SEC EDGAR Data Company Concept EDGAR Operational Status API API
  slug: open-sec-edgar-operational-status-api-api
- collection_type: open
  name: SEC EDGAR Data Company Concept Filer Management API API
  slug: open-sec-filer-management-api-api
- collection_type: open
  name: SEC EDGAR Data Company Concept Frames API
  slug: open-sec-frames-api
- collection_type: open
  name: SEC EDGAR Data Company Concept Search API
  slug: open-sec-search-api
- collection_type: open
  name: SEC EDGAR Data Company Concept Submission API API
  slug: open-sec-submission-api-api
- collection_type: open
  name: SEC EDGAR Data Company Concept Submission Status API API
  slug: open-sec-submission-status-api-api
- collection_type: open
  name: SEC EDGAR Data Company Concept Submissions API
  slug: open-sec-submissions-api
common:
- group: design
  href: https://artifacts.apis.io/sec/rules/sec-rules.yml
  title: ''
  type: Spectral
  url: rules/sec-rules.yml
- group: design
  href: https://artifacts.apis.io/sec/rules/sec-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sec-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sec/json-ld/sec-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sec-context.jsonld
- group: agent
  href: https://artifacts.apis.io/sec/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sec/data-model/sec-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sec-data-model.yml
- group: design
  href: https://artifacts.apis.io/sec/errors/sec-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sec-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sec/conformance/sec-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sec-conformance.yml
- group: other
  href: https://artifacts.apis.io/sec/overlays/sec-search-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sec-search-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sec/hosts/sec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sec-hosts.yml
- group: other
  href: https://artifacts.apis.io/sec/vendors/sec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sec-vendors.yml
- group: other
  href: https://artifacts.apis.io/sec/capabilities/sec-capability-edges.yml
  title: SEC EDGAR Business Capability Map
  type: CapabilityMap
  url: capabilities/sec-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sec/agentic-access/sec-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sec-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sec/security/sec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sec-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sec/authentication/sec-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sec-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.sec.gov
- group: docs
  title: ''
  type: Documentation
  url: https://www.sec.gov/edgar/sec-api-documentation
- group: other
  title: ''
  type: Developer
  url: https://www.sec.gov/about/developer-resources
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/sec-gov
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/us-securities-and-exchange-commission
- group: company
  title: ''
  type: Blog
  url: https://www.sec.gov/newsroom
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sec.gov/edgar/sec-api-documentation
- group: other
  title: ''
  type: X
  url: https://x.com/SEC_News
- group: commercial
  href: https://artifacts.apis.io/sec/plans/sec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sec-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sec/rate-limits/sec-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sec-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sec/finops/sec-finops.yml
  title: ''
  type: FinOps
  url: finops/sec-finops.yml
- group: design
  href: https://artifacts.apis.io/sec/vocabulary/sec-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sec-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sec/json-ld/sec-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/sec-context.jsonld
created: '2026-06-12'
description: The U.S. Securities and Exchange Commission (SEC) EDGAR (Electronic Data Gathering, Analysis, and Retrieval) system provides free public access to corporate financial filings submitted to the SEC. The EDGAR REST API at data.sec.gov delivers JSON-formatted data without requiring authentication or API keys, covering company submissions, XBRL financial facts, and company concept data. Endpoints support CIK lookups, full filing history, structured XBRL financial disclosures across reporting periods, and cross-company comparative frames for US-GAAP and IFRS taxonomies.
examples:
- key_count: 24
  name: SEC EDGAR Company Submissions Example
  slug: sec-company-submissions-example
- key_count: 7
  name: SEC EDGAR Xbrl Company Concept Example
  slug: sec-xbrl-company-concept-example
- key_count: 8
  name: SEC EDGAR Xbrl Frames Example
  slug: sec-xbrl-frames-example
finops:
- has_sources: false
  method: generated
  name: SEC EDGAR Finops
  primary_unit: ''
  service_category: ''
  slug: sec-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sec.png
json_schemas:
- name: CompanyConcept
  property_count: 7
  slug: sec-company-concept
- name: SEC EDGAR Company Submissions
  property_count: 24
  slug: sec-company-submissions
- name: SearchResults
  property_count: 1
  slug: sec-search-results
- name: SEC EDGAR XBRL Fact Value
  property_count: 9
  slug: sec-xbrl-fact-value
- name: XBRLFrames
  property_count: 8
  slug: sec-xbrlframes
jsonld:
- class_count: 5
  name: Sec Context
  property_count: 40
  slug: sec-context
layout: provider
modified: '2026-09-16'
name: SEC EDGAR
nav: Providers
network: true
overview: 'SEC EDGAR publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Company Concept API, Company Facts API, Operational Status API, and 9 more. Tagged areas include Financial Data, SEC, EDGAR, Public Company Filings, and XBRL.


  The SEC EDGAR catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SEC EDGAR''s developer surface includes authentication, documentation, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: SEC EDGAR Plans Pricing
  plan_count: 1
  slug: sec-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: SEC EDGAR Rate Limits
  slug: sec-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SEC EDGAR — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sec-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: SEC EDGAR API Rules
  rule_count: 74
  severity_counts:
    error: 54
    hint: 0
    info: 8
    warn: 12
  slug: sec-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.26
      facet: regulatory
      mean: 20.6
      score: 18.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.02
  coverage:
    artifact_dirs: 31
    catalog_earned: 73.0
    catalog_earned_first_party: 0.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 31.8
    contract_quality: 75.3
    developer_ergonomics: 32.0
    discoverability: 71.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 36.4
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sec/sec-2026-06-20T193619.png
security:
- kind: authentication
  name: SEC EDGAR Authentication
  slug: sec-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SEC EDGAR Domain Security
  slug: sec-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: sec-manage-filer-account
  slug: sec-manage-filer-account
  url: https://artifacts.apis.io/sec/skills/sec-manage-filer-account.md
slug: sec
tags:
- Financial Data
- SEC
- EDGAR
- Public Company Filings
- XBRL
- Regulatory
- Government
- Financial Reporting
- Company Submissions
- Securities
- Government Data
website: https://www.sec.gov
---
