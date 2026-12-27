---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: BankruptcyWatch Agentic Access
  operation_count: 9
  slug: bankruptcywatch-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.bankruptcywatch.com/v1
  baseurl_source: declared
  description: The Cases API from BankruptcyWatch — 2 operation(s) for cases.
  name: BankruptcyWatch Cases API
  slug: bankruptcywatch-cases-api
- baseURL: https://api.bankruptcywatch.com/v1
  baseurl_source: declared
  description: The Claims API from BankruptcyWatch — 1 operation(s) for claims.
  name: BankruptcyWatch Claims API
  slug: bankruptcywatch-claims-api
- baseURL: https://api.bankruptcywatch.com/v1
  baseurl_source: declared
  description: The Docket API from BankruptcyWatch — 1 operation(s) for docket.
  name: BankruptcyWatch Docket API
  slug: bankruptcywatch-docket-api
- baseURL: https://api.bankruptcywatch.com/v1
  baseurl_source: declared
  description: The Monitoring API from BankruptcyWatch — 2 operation(s) for monitoring.
  name: BankruptcyWatch Monitoring API
  slug: bankruptcywatch-monitoring-api
artifact_total: 72
collections:
- collection_type: open
  name: BankruptcyWatch PACER Cases API
  slug: open-bankruptcywatch-cases-api
- collection_type: open
  name: BankruptcyWatch PACER Cases Claims API
  slug: open-bankruptcywatch-claims-api
- collection_type: open
  name: BankruptcyWatch PACER Cases Docket API
  slug: open-bankruptcywatch-docket-api
- collection_type: open
  name: BankruptcyWatch PACER Cases Monitoring API
  slug: open-bankruptcywatch-monitoring-api
- collection_type: open
  name: BankruptcyWatch PACER API
  slug: open-bankruptcywatch-pacer-api
common:
- group: commercial
  href: https://artifacts.apis.io/bankruptcywatch/plans/bankruptcywatch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bankruptcywatch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bankruptcywatch/rate-limits/bankruptcywatch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bankruptcywatch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bankruptcywatch/finops/bankruptcywatch-finops.yml
  title: ''
  type: FinOps
  url: finops/bankruptcywatch-finops.yml
- group: agent
  href: https://artifacts.apis.io/bankruptcywatch/agentic-access/bankruptcywatch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bankruptcywatch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bankruptcywatch/security/bankruptcywatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bankruptcywatch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bankruptcywatch/authentication/bankruptcywatch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bankruptcywatch-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.bankruptcywatch.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BKWatch
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bankruptcywatch
- group: company
  title: BankruptcyWatch
  type: Website
  url: https://www.bankruptcywatch.com/
- group: docs
  title: API Kickoff Guide
  type: Documentation
  url: https://www.bankruptcywatch.com/api-kickoff
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.bankruptcywatch.com/terms
- group: design
  href: https://artifacts.apis.io/bankruptcywatch/rules/bankruptcywatch-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/bankruptcywatch-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bankruptcywatch/vocabulary/bankruptcywatch-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/bankruptcywatch-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/bankruptcywatch/json-ld/bankruptcywatch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bankruptcywatch-context.jsonld
created: '2024-11-25'
description: BankruptcyWatch is the proven creditor bankruptcy platform built with machine learning and intelligent automation to elevate every bankruptcy interaction. The PACER API provides access to US bankruptcy court data enabling creditors, lenders, and legal teams to search for cases, retrieve dockets, manage claims, file Proof of Claim documents, and automate bankruptcy monitoring across all federal bankruptcy court districts.
examples:
- key_count: 11
  name: Case Example
  slug: case-example
- key_count: 4
  name: Casesearchresponse Example
  slug: casesearchresponse-example
- key_count: 9
  name: Claim Example
  slug: claim-example
- key_count: 3
  name: Claimsresponse Example
  slug: claimsresponse-example
- key_count: 7
  name: Docketentry Example
  slug: docketentry-example
- key_count: 3
  name: Docketresponse Example
  slug: docketresponse-example
- key_count: 3
  name: Errorresponse Example
  slug: errorresponse-example
- key_count: 7
  name: Monitor Example
  slug: monitor-example
- key_count: 2
  name: Monitorlistresponse Example
  slug: monitorlistresponse-example
- key_count: 5
  name: Monitorrequest Example
  slug: monitorrequest-example
- key_count: 7
  name: Proofofclaimrequest Example
  slug: proofofclaimrequest-example
- key_count: 5
  name: Proofofclaimresponse Example
  slug: proofofclaimresponse-example
features:
- description: Search for bankruptcy cases across all US federal bankruptcy court districts.
  name: Case Search
- description: Retrieve case docket entries and court filings via PACER.
  name: Docket Retrieval
- description: Access the full claims register for any bankruptcy case.
  name: Claims Register
- description: Programmatically file Proof of Claim documents with bankruptcy courts.
  name: Proof of Claim Filing
- description: Automated alerts when monitored debtors or entities file for bankruptcy.
  name: Bankruptcy Monitoring
- description: ML-powered document parsing and case classification.
  name: Machine Learning
- description: Native integrations with Zapier, Salesforce, and Google Sheets.
  name: No-Code Integrations
- description: Real-time webhook notifications for bankruptcy events.
  name: Webhooks
finops:
- has_sources: false
  method: generated
  name: BankruptcyWatch Finops
  primary_unit: request
  service_category: API
  slug: bankruptcywatch-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bankruptcywatch.png
integrations:
- name: Zapier
- name: Salesforce
- name: Google Sheets
- name: PACER (US Federal Courts)
json_schemas:
- name: Case
  property_count: 11
  slug: case
- name: CaseSearchResponse
  property_count: 4
  slug: casesearchresponse
- name: Claim
  property_count: 9
  slug: claim
- name: ClaimsResponse
  property_count: 3
  slug: claimsresponse
- name: DocketEntry
  property_count: 7
  slug: docketentry
- name: DocketResponse
  property_count: 3
  slug: docketresponse
- name: ErrorResponse
  property_count: 3
  slug: errorresponse
- name: Monitor
  property_count: 7
  slug: monitor
- name: MonitorListResponse
  property_count: 2
  slug: monitorlistresponse
- name: MonitorRequest
  property_count: 5
  slug: monitorrequest
- name: ProofOfClaimRequest
  property_count: 7
  slug: proofofclaimrequest
- name: ProofOfClaimResponse
  property_count: 5
  slug: proofofclaimresponse
json_structures:
- name: Case Structure
  property_count: 0
  slug: case-structure
- name: Casesearchresponse Structure
  property_count: 0
  slug: casesearchresponse-structure
- name: Claim Structure
  property_count: 0
  slug: claim-structure
- name: Claimsresponse Structure
  property_count: 0
  slug: claimsresponse-structure
- name: Docketentry Structure
  property_count: 0
  slug: docketentry-structure
- name: Docketresponse Structure
  property_count: 0
  slug: docketresponse-structure
- name: Errorresponse Structure
  property_count: 0
  slug: errorresponse-structure
- name: Monitor Structure
  property_count: 0
  slug: monitor-structure
- name: Monitorlistresponse Structure
  property_count: 0
  slug: monitorlistresponse-structure
- name: Monitorrequest Structure
  property_count: 0
  slug: monitorrequest-structure
- name: Proofofclaimrequest Structure
  property_count: 0
  slug: proofofclaimrequest-structure
- name: Proofofclaimresponse Structure
  property_count: 0
  slug: proofofclaimresponse-structure
jsonld:
- class_count: 0
  name: Bankruptcywatch Context
  property_count: 59
  slug: bankruptcywatch-context
layout: provider
modified: '2026-05-19'
name: BankruptcyWatch
nav: Providers
network: true
overview: 'BankruptcyWatch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Cases API, Claims API, Docket API, and 1 more. Tagged areas include Bankruptcy, Compliance, Court Data, Legal, and Lending.


  The BankruptcyWatch catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  BankruptcyWatch''s developer surface includes authentication, engineering blog, documentation, and 12 more developer resources.'
plans:
- name: BankruptcyWatch Plans Pricing
  plan_count: 3
  slug: bankruptcywatch-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: BankruptcyWatch Rate Limits
  slug: bankruptcywatch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BankruptcyWatch — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bankruptcywatch-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: BankruptcyWatch API Rules
  rule_count: 23
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 13
  slug: bankruptcywatch-spectral-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.95
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 57.8
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bankruptcywatch/bankruptcywatch-2026-06-20T172956.png
security:
- kind: authentication
  name: BankruptcyWatch Authentication
  slug: bankruptcywatch-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: BankruptcyWatch Domain Security
  slug: bankruptcywatch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bankruptcywatch
tags:
- Bankruptcy
- Compliance
- Court Data
- Legal
- Lending
- PACER
use_cases:
- description: Automate detection, research, and response to customer bankruptcy filings.
  name: Creditor Bankruptcy Management
- description: Monitor loan portfolios for borrower bankruptcy filings in real time.
  name: Loan Portfolio Monitoring
- description: Automatically file Proof of Claim documents when debtors file bankruptcy.
  name: Proof of Claim Automation
- description: Manage multiple client creditor representations in bankruptcy proceedings.
  name: Legal Case Management
- description: Research and evaluate bankruptcy debt for acquisition or restructuring.
  name: Debt Portfolio Acquisition
- description: Automated bankruptcy event detection for regulatory compliance.
  name: Compliance Reporting
website: https://www.bankruptcywatch.com/
---
