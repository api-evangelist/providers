---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Workday Reporting Agentic Access
  operation_count: 2
  slug: workday-reporting-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: API for managing and executing custom reports programmatically.
  name: Workday Custom Reports API
  slug: workday-custom-reports-api
- description: API for accessing advanced reporting features including matrix reports and composite reports.
  name: Workday Advanced Reports API
  slug: workday-advanced-reports-api
- description: REST API for working with Workday Prism Analytics tables, data change tasks, and datasets. Enables programmatic creation and management of analytics data including ingesting external data, building tr
  name: Workday Prism Analytics REST API
  slug: workday-prism-analytics-rest-api
- description: SOAP web service for creating, editing, and retrieving objects related to Prism Analytics, including analytic dimension business objects, analytic dimension hierarchies, and analytic dimension values.
  name: Workday Prism Analytics SOAP Web Service
  slug: workday-prism-analytics-soap-web-service
- description: Workday Query Language (WQL) API enabling SQL-like querying of Workday data through REST endpoints. Provides high-performance data access for reporting and analytics use cases, with support for pagina
  name: Workday WQL API
  slug: workday-wql-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service/{tenant}/Reporting
  baseurl_source: declared
  description: Retrieve metadata about report fields, prompts, and filter parameters
  name: Workday Reporting Report Metadata API
  slug: workday-reporting-report-metadata-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service/{tenant}/Reporting
  baseurl_source: declared
  description: Execute and retrieve data from custom and standard Workday reports configured as web services
  name: Workday Reporting Reports API
  slug: workday-reporting-reports-api
artifact_total: 26
collections:
- collection_type: postman
  name: Workday Reporting Workday Report-as-a-Service (RaaS) Report Metadata API
  slug: postman-workday-reporting-report-metadata-api
- collection_type: postman
  name: Workday Reporting Workday Report-as-a-Service (RaaS) Report Metadata Reports API
  slug: postman-workday-reporting-reports-api
- collection_type: open
  name: Workday Reporting Workday Report-as-a-Service (RaaS) API
  slug: open-workday-reporting-raas
- collection_type: open
  name: Workday Reporting Workday Report-as-a-Service (RaaS) Report Metadata API
  slug: open-workday-reporting-report-metadata-api
- collection_type: open
  name: Workday Reporting Workday Report-as-a-Service (RaaS) Report Metadata Reports API
  slug: open-workday-reporting-reports-api
common:
- group: commercial
  href: https://artifacts.apis.io/workday-reporting/plans/workday-reporting-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workday-reporting-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/workday-reporting/finops/workday-reporting-finops.yml
  title: ''
  type: FinOps
  url: finops/workday-reporting-finops.yml
- group: other
  href: https://artifacts.apis.io/workday-reporting/capabilities/workday-reporting-capability-edges.yml
  title: Workday Reporting Business Capability Map
  type: CapabilityMap
  url: capabilities/workday-reporting-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/workday-reporting/overview
- group: agent
  href: https://artifacts.apis.io/workday-reporting/agentic-access/workday-reporting-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workday-reporting-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workday-reporting/security/workday-reporting-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workday-reporting-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workday-reporting/security/workday-reporting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workday-reporting-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workday-reporting/authentication/workday-reporting-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workday-reporting-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.workday.com
- group: operate
  title: ''
  type: Community
  url: https://community.workday.com
- group: start
  title: ''
  type: GettingStarted
  url: https://community.workday.com/api-start
- group: docs
  title: ''
  type: Documentation
  url: https://community.workday.com/api
- group: auth
  title: ''
  type: Authentication
  url: https://doc.workday.com/admin-guide/en-us/lef1569276711011/kqh1569276711095.html
- group: operate
  title: ''
  type: RateLimits
  url: https://doc.workday.com/reader/J1YvI9CYZUWl1U7_PSHyHA/f8K9WJ7Kh5FfQDNnvlHNFQ
- group: operate
  title: ''
  type: StatusPage
  url: https://community.workday.com/trust/status
- group: operate
  title: ''
  type: Support
  url: https://www.workday.com/en-us/customer-experience/support.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workday.com/en-us/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workday.com/en-us/privacy.html
- group: company
  title: ''
  type: Blog
  url: https://blog.workday.com/en-us/application-development.html
- group: company
  title: ''
  type: Website
  url: https://www.workday.com
- group: start
  title: ''
  type: Signup
  url: https://resourcecenter.workday.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Workday
- group: docs
  title: ''
  type: Reference
  url: https://community.workday.com/sites/default/files/file-hosting/productionapi/index.html
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.workday.com/en-US/home
- group: company
  title: ''
  type: Partners
  url: https://www.workday.com/en-us/company/partners/overview.html
- group: other
  href: https://artifacts.apis.io/workday-reporting/privacy/workday-reporting-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workday-reporting-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workday-reporting/compliance/workday-reporting-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workday-reporting-compliance.yml
created: '2024-01-01'
description: APIs for accessing Workday reporting functionality including custom reports, report data extraction, and report management.
finops:
- has_sources: true
  method: generated
  name: Workday Reporting Finops
  primary_unit: ''
  service_category: HR / Finance / Analytics SaaS
  slug: workday-reporting-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workday-reporting.png
json_schemas:
- name: Error
  property_count: 2
  slug: workday-reporting-error
- name: ReportField
  property_count: 3
  slug: workday-reporting-reportfield
- name: ReportMetadata
  property_count: 4
  slug: workday-reporting-reportmetadata
- name: ReportPrompt
  property_count: 4
  slug: workday-reporting-reportprompt
- name: ReportResponse
  property_count: 3
  slug: workday-reporting-reportresponse
json_structures:
- name: Workday Reporting Structure
  property_count: 0
  slug: workday-reporting-structure
layout: provider
modified: '2026-05-19'
name: Workday Reporting
nav: Providers
network: true
overview: 'Workday Reporting publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Report Metadata API, Reports API, and 5 more. Tagged areas include Analytics, Business Intelligence, Financial Reporting, HR Data, and Reporting.


  The Workday Reporting catalog on APIs.io includes 1 Spectral governance ruleset.


  Workday Reporting''s developer surface includes authentication, getting-started guide, documentation, support, engineering blog, signup flow, and 21 more developer resources.'
plans:
- name: Workday Reporting Plans Pricing
  plan_count: 1
  slug: workday-reporting-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Workday Reporting Rate Limits
  slug: workday-reporting-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Workday Reporting — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: workday-reporting-jsonschema-spectral-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 38.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.59
  coverage:
    artifact_dirs: 21
    catalog_earned: 39.3
    catalog_earned_first_party: 0.0
    catalog_gap: 75.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 9.8
    contract_quality: 58.0
    developer_ergonomics: 24.4
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/workday-reporting/workday-reporting-2026-06-20T201611.png
security:
- kind: authentication
  name: Workday Reporting Authentication
  slug: workday-reporting-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Workday Reporting Domain Security
  slug: workday-reporting-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Workday Reporting Trust Center
  slug: workday-reporting-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
slug: workday-reporting
tags:
- Analytics
- Business Intelligence
- Financial Reporting
- HR Data
- Reporting
website: https://www.workday.com
---
