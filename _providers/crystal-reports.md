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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Crystal Reports Agentic Access
  operation_count: 20
  slug: crystal-reports-agentic-access
  summary_line: 20 operations · 3 acting
api_count: 9
apis:
- description: Software Development Kit for embedding Crystal Reports into applications.
  name: Crystal Reports SDK
  slug: sdk
- description: API for Crystal Reports Server administration and report management.
  name: Crystal Reports Server REST API
  slug: server-rest-api
- baseURL: https://api.sap.com/crystal/v1
  baseurl_source: declared
  description: Logon and session management
  name: Crystal Reports Authentication API
  slug: crystal-reports-authentication-api
- baseURL: https://api.sap.com/crystal/v1
  baseurl_source: declared
  description: Report export to various formats
  name: Crystal Reports Export API
  slug: crystal-reports-export-api
- baseURL: https://api.sap.com/crystal/v1
  baseurl_source: declared
  description: Transient report instance management
  name: Crystal Reports Instances API
  slug: crystal-reports-instances-api
- baseURL: https://api.sap.com/crystal/v1
  baseurl_source: declared
  description: Report structure and metadata
  name: Crystal Reports Metadata API
  slug: crystal-reports-metadata-api
- baseURL: https://api.sap.com/crystal/v1
  baseurl_source: declared
  description: Report summary and URI information
  name: Crystal Reports API
  slug: crystal-reports-reports-api
- baseURL: https://api.sap.com/crystal/v1
  baseurl_source: declared
  description: Infostore repository navigation and folder browsing
  name: Crystal Reports Repository API
  slug: crystal-reports-repository-api
- baseURL: https://www.sap.com/sdk/crystal
  baseurl_source: declared
  description: OData data service for report row and summary data
  name: Crystal Reports O Data API
  slug: crystal-reports-odata-api
artifact_total: 115
collections:
- collection_type: open
  name: SAP Crystal Reports RESTful Web Services Authentication API
  slug: open-crystal-reports-authentication-api
- collection_type: open
  name: SAP Crystal Reports RESTful Web Services Authentication Export API
  slug: open-crystal-reports-export-api
- collection_type: open
  name: SAP Crystal Reports RESTful Web Services Authentication Instances API
  slug: open-crystal-reports-instances-api
- collection_type: open
  name: SAP Crystal Reports RESTful Web Services Authentication Metadata API
  slug: open-crystal-reports-metadata-api
- collection_type: open
  name: SAP Crystal Reports RESTful Web Services Authentication OData API
  slug: open-crystal-reports-odata-api
- collection_type: open
  name: SAP Crystal RESTful Web Services Authentication Reports API
  slug: open-crystal-reports-reports-api
- collection_type: open
  name: SAP Crystal Reports RESTful Web Services Authentication Repository API
  slug: open-crystal-reports-repository-api
common:
- group: commercial
  href: https://artifacts.apis.io/crystal-reports/plans/crystal-reports-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crystal-reports-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crystal-reports/rate-limits/crystal-reports-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crystal-reports-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crystal-reports/finops/crystal-reports-finops.yml
  title: ''
  type: FinOps
  url: finops/crystal-reports-finops.yml
- group: agent
  href: https://artifacts.apis.io/crystal-reports/agentic-access/crystal-reports-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crystal-reports-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/crystal-reports/security/crystal-reports-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crystal-reports-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crystal-reports/security/crystal-reports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crystal-reports-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/crystal-reports/authentication/crystal-reports-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crystal-reports-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://api.sap.com
- group: company
  title: ''
  type: Blog
  url: https://blogs.sap.com/tags/73554900100800000134/
- group: operate
  title: ''
  type: Community
  url: https://community.sap.com/topics/crystal-reports
- group: operate
  title: ''
  type: Support
  url: https://support.sap.com/crystal-reports
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sap.com/about/legal/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sap.com/about/legal/privacy.html
- group: commercial
  href: https://artifacts.apis.io/crystal-reports/terms/crystal-reports-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crystal-reports-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crystal-reports/privacy/crystal-reports-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crystal-reports-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crystal-reports/eligibility/crystal-reports-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crystal-reports-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crystal-reports/ai-preferences/crystal-reports-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crystal-reports-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crystal-reports/data-license/crystal-reports-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crystal-reports-data-license.yml
created: '2024-01-01'
description: APIs and resources for Crystal Reports, a business intelligence application for designing and generating reports from various data sources.
examples:
- key_count: 4
  name: Crystal Reports Connection Info Example
  slug: crystal-reports-connection-info-example
- key_count: 3
  name: Crystal Reports Data Source Example
  slug: crystal-reports-data-source-example
- key_count: 2
  name: Crystal Reports Error Example
  slug: crystal-reports-error-example
- key_count: 2
  name: Crystal Reports File Format Version Example
  slug: crystal-reports-file-format-version-example
- key_count: 2
  name: Crystal Reports Formula Example
  slug: crystal-reports-formula-example
- key_count: 1
  name: Crystal Reports Grand Total Collection Example
  slug: crystal-reports-grand-total-collection-example
- key_count: 2
  name: Crystal Reports Group Condition Example
  slug: crystal-reports-group-condition-example
- key_count: 6
  name: Crystal Reports Infostore Entry Example
  slug: crystal-reports-infostore-entry-example
- key_count: 1
  name: Crystal Reports Infostore Entry List Example
  slug: crystal-reports-infostore-entry-list-example
- key_count: 2
  name: Crystal Reports Instance Form Example
  slug: crystal-reports-instance-form-example
- key_count: 3
  name: Crystal Reports Logon Request Example
  slug: crystal-reports-logon-request-example
- key_count: 1
  name: Crystal Reports Logon Response Example
  slug: crystal-reports-logon-response-example
- key_count: 2
  name: Crystal Reports O Data Field Value Example
  slug: crystal-reports-o-data-field-value-example
- key_count: 3
  name: Crystal Reports O Data Row Collection Example
  slug: crystal-reports-o-data-row-collection-example
- key_count: 1
  name: Crystal Reports O Data Service Document Example
  slug: crystal-reports-o-data-service-document-example
- key_count: 3
  name: Crystal Reports Report Instance Example
  slug: crystal-reports-report-instance-example
- key_count: 5
  name: Crystal Reports Report Parameter Example
  slug: crystal-reports-report-parameter-example
- key_count: 8
  name: Crystal Reports Report Structure Example
  slug: crystal-reports-report-structure-example
- key_count: 10
  name: Crystal Reports Report Summary Example
  slug: crystal-reports-report-summary-example
- key_count: 4
  name: Crystal Reports Running Total Example
  slug: crystal-reports-running-total-example
- key_count: 2
  name: Crystal Reports Subreport Example
  slug: crystal-reports-subreport-example
- key_count: 3
  name: Crystal Reports Summary Field Example
  slug: crystal-reports-summary-field-example
- key_count: 3
  name: Crystal Reports Used Field Example
  slug: crystal-reports-used-field-example
features:
- description: Generate formatted reports from relational databases, spreadsheets, and XML data sources.
  name: Report Generation
- description: Embed report viewers in web and desktop applications for interactive report consumption.
  name: Report Viewing
- description: Schedule automated report generation and delivery via email or file system.
  name: Report Scheduling
- description: Pass dynamic parameters to filter and customize report content at runtime.
  name: Parameter Prompts
- description: Export reports to PDF, Excel, Word, CSV, XML, and other formats programmatically.
  name: Export Formats
- description: Embed linked sub-reports within parent reports for drill-down capabilities.
  name: Sub-Reports
- description: Generate pivot-table style cross-tabulation reports from data.
  name: Cross-Tab Reports
- description: Create charts and graphs within reports for data visualization.
  name: Charting
- description: Connect to SQL Server, Oracle, SAP HANA, ODBC, JDBC, and other data sources.
  name: Data Source Connectivity
- description: Manage report server instances, folders, users, and security via REST API.
  name: Report Server Management
finops:
- has_sources: true
  method: generated
  name: Crystal Reports Finops
  primary_unit: seat
  service_category: Business Intelligence
  slug: crystal-reports-finops
  template: false
image: /assets/icons/crystal-reports.png
json_schemas:
- name: ConnectionInfo
  property_count: 4
  slug: crystal-reports-connection-info
- name: DataSource
  property_count: 3
  slug: crystal-reports-data-source
- name: Error
  property_count: 2
  slug: crystal-reports-error
- name: FileFormatVersion
  property_count: 2
  slug: crystal-reports-file-format-version
- name: Formula
  property_count: 2
  slug: crystal-reports-formula
- name: GrandTotalCollection
  property_count: 1
  slug: crystal-reports-grand-total-collection
- name: GroupCondition
  property_count: 2
  slug: crystal-reports-group-condition
- name: InfostoreEntryList
  property_count: 1
  slug: crystal-reports-infostore-entry-list
- name: InfostoreEntry
  property_count: 6
  slug: crystal-reports-infostore-entry
- name: InstanceForm
  property_count: 2
  slug: crystal-reports-instance-form
- name: LogonRequest
  property_count: 3
  slug: crystal-reports-logon-request
- name: LogonResponse
  property_count: 1
  slug: crystal-reports-logon-response
- name: ODataFieldValue
  property_count: 2
  slug: crystal-reports-o-data-field-value
- name: ODataRowCollection
  property_count: 3
  slug: crystal-reports-o-data-row-collection
- name: ODataServiceDocument
  property_count: 1
  slug: crystal-reports-o-data-service-document
- name: ReportInstance
  property_count: 3
  slug: crystal-reports-report-instance
- name: ReportParameter
  property_count: 5
  slug: crystal-reports-report-parameter
- name: ReportStructure
  property_count: 8
  slug: crystal-reports-report-structure
- name: ReportSummary
  property_count: 11
  slug: crystal-reports-report-summary
- name: RunningTotal
  property_count: 4
  slug: crystal-reports-running-total
- name: Subreport
  property_count: 2
  slug: crystal-reports-subreport
- name: SummaryField
  property_count: 3
  slug: crystal-reports-summary-field
- name: UsedField
  property_count: 3
  slug: crystal-reports-used-field
json_structures:
- name: Crystal Reports Connection Info Structure
  property_count: 4
  slug: crystal-reports-connection-info-structure
- name: Crystal Reports Data Source Structure
  property_count: 3
  slug: crystal-reports-data-source-structure
- name: Crystal Reports Error Structure
  property_count: 2
  slug: crystal-reports-error-structure
- name: Crystal Reports File Format Version Structure
  property_count: 2
  slug: crystal-reports-file-format-version-structure
- name: Crystal Reports Formula Structure
  property_count: 2
  slug: crystal-reports-formula-structure
- name: Crystal Reports Grand Total Collection Structure
  property_count: 1
  slug: crystal-reports-grand-total-collection-structure
- name: Crystal Reports Group Condition Structure
  property_count: 2
  slug: crystal-reports-group-condition-structure
- name: Crystal Reports Infostore Entry List Structure
  property_count: 1
  slug: crystal-reports-infostore-entry-list-structure
- name: Crystal Reports Infostore Entry Structure
  property_count: 6
  slug: crystal-reports-infostore-entry-structure
- name: Crystal Reports Instance Form Structure
  property_count: 2
  slug: crystal-reports-instance-form-structure
- name: Crystal Reports Logon Request Structure
  property_count: 3
  slug: crystal-reports-logon-request-structure
- name: Crystal Reports Logon Response Structure
  property_count: 1
  slug: crystal-reports-logon-response-structure
- name: Crystal Reports O Data Field Value Structure
  property_count: 2
  slug: crystal-reports-o-data-field-value-structure
- name: Crystal Reports O Data Row Collection Structure
  property_count: 3
  slug: crystal-reports-o-data-row-collection-structure
- name: Crystal Reports O Data Service Document Structure
  property_count: 1
  slug: crystal-reports-o-data-service-document-structure
- name: Crystal Reports Report Instance Structure
  property_count: 3
  slug: crystal-reports-report-instance-structure
- name: Crystal Reports Report Parameter Structure
  property_count: 5
  slug: crystal-reports-report-parameter-structure
- name: Crystal Reports Report Structure Structure
  property_count: 8
  slug: crystal-reports-report-structure-structure
- name: Crystal Reports Report Summary Structure
  property_count: 11
  slug: crystal-reports-report-summary-structure
- name: Crystal Reports Running Total Structure
  property_count: 4
  slug: crystal-reports-running-total-structure
- name: Crystal Reports Subreport Structure
  property_count: 2
  slug: crystal-reports-subreport-structure
- name: Crystal Reports Summary Field Structure
  property_count: 3
  slug: crystal-reports-summary-field-structure
- name: Crystal Reports Used Field Structure
  property_count: 3
  slug: crystal-reports-used-field-structure
jsonld:
- class_count: 22
  name: Crystal Reports Context
  property_count: 54
  slug: crystal-reports-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.sap.com over HTTP.
  name: Crystal Reports MCP Server
  slug: crystal-reports
modified: '2026-09-16'
name: Crystal Reports
nav: Providers
network: true
overview: 'Crystal Reports is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Authentication API, Export API, Instances API, and 6 more. Tagged areas include Business Intelligence, Crystal Reports, Data Analytics, Enterprise Software, and Reporting.


  The Crystal Reports catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Crystal Reports'' developer surface includes authentication, developer portal, engineering blog, support, and 14 more developer resources.'
plans:
- name: Crystal Reports Plans Pricing
  plan_count: 2
  slug: crystal-reports-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Crystal Reports Rate Limits
  slug: crystal-reports-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Crystal Reports — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: crystal-reports-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Crystal Reports API Rules
  rule_count: 21
  severity_counts:
    error: 13
    hint: 0
    info: 2
    warn: 6
  slug: crystal-reports-spectral-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.52
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.5
    catalog_earned_first_party: 0.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 13.6
    contract_quality: 28.1
    developer_ergonomics: 11.6
    discoverability: 65.0
    operational_transparency: 14.3
  previous_composite: 29.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crystal-reports/crystal-reports-2026-06-20T175319.png
security:
- kind: authentication
  name: Crystal Reports Authentication
  slug: crystal-reports-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Crystal Reports Domain Security
  slug: crystal-reports-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Crystal Reports Vulnerability Disclosure
  slug: crystal-reports-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: crystal-reports
solutions:
- description: Desktop report designer for creating and editing report templates.
  name: SAP Crystal Reports
- description: Server platform for scheduling, managing, and distributing reports.
  name: SAP Crystal Reports Server
- description: Enterprise BI platform with Crystal Reports integration.
  name: SAP BusinessObjects BI
tags:
- Business Intelligence
- Crystal Reports
- Data Analytics
- Enterprise Software
- Reporting
- SAP
use_cases:
- description: Generate financial statements, balance sheets, and P&L reports from ERP data.
  name: Financial Reporting
- description: Create operational reports for manufacturing, logistics, and supply chain.
  name: Operational Dashboards
- description: Generate regulatory compliance reports for auditing and governance.
  name: Compliance Reports
- description: Produce formatted invoices and statements from billing data.
  name: Customer Invoicing
- description: Generate employee reports, headcount analytics, and compensation summaries.
  name: HR Analytics
- description: Embed Crystal Reports viewer into custom applications for end-user reporting.
  name: Embedded Reporting
website: https://api.sap.com
---
