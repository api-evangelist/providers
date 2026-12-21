---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    cli: quarter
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Workday Report Writer Agentic Access
  operation_count: 21
  slug: workday-report-writer-agentic-access
  summary_line: 21 operations · 6 acting
api_count: 4
apis:
- description: SOAP web service API for creating, managing, and executing custom reports in Workday using Report Writer functionality. Provides programmatic access to report definitions, calculated fields, and repor
  name: Workday Report Writer API
  slug: workday-report-writer-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: To view and maintain Agent Definitions with the Agent System of Record.
  name: Workday Report Writer Agent Definition API
  phrasing_intents:
  - id: getAgentDefinition
    intent: Read an agent definition and its skills
    question: What skills and tools are defined on a specific agent?
  - id: postAgentDefinition
    intent: Create or update an agent definition
    question: How do I register an agent with Workday so it can call Workday APIs?
  phrasing_ops: 2
  slug: workday-report-writer-agentdefinition-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Manage file upload buckets for staging compressed data files before executing data change tasks against tables
  name: Workday Report Writer Buckets API
  phrasing_intents:
  - id: listBuckets
    intent: List file upload buckets
    question: Which buckets hold data files waiting to be loaded into Prism Analytics?
  - id: createBucket
    intent: Create a bucket for Prism Analytics data
    question: How do I stage a file for a Prism Analytics table?
  - id: getBucket
    intent: Get a file upload bucket
    question: Has my Prism Analytics file upload bucket finished uploading?
  - id: uploadFileToBucket
    intent: Upload a file to a bucket
    question: How do I upload a compressed data file to a Prism Analytics bucket?
  - id: completeBucket
    intent: Complete a bucket and run its data task
    question: How do I trigger Prism Analytics to apply the data changes after uploading files?
  phrasing_ops: 5
  slug: workday-report-writer-buckets-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Execute custom reports exposed as web service endpoints, returning data in multiple formats including JSON, CSV, and XML
  name: Workday Report Writer Custom Reports API
  phrasing_intents:
  - id: executeCustomReportAsService
    intent: Run a custom report as a web service
    question: How do I run a custom Workday report that was enabled as a web service?
  phrasing_ops: 1
  slug: workday-report-writer-custom-reports-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Execute data change tasks to load, update, or delete data in Prism Analytics tables using files uploaded to buckets
  name: Workday Report Writer Data Change Tasks API
  phrasing_intents:
  - id: listDataChangeTasks
    intent: List Prism Analytics data change tasks
    question: Which Prism Analytics data change tasks have been run?
  - id: getDataChangeTask
    intent: Get a Prism Analytics data change task
    question: What status and row counts does a Prism Analytics data change task show?
  phrasing_ops: 2
  slug: workday-report-writer-data-change-tasks-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Discover available data sources (tables) that can be queried using WQL, including their fields and filter definitions
  name: Workday Report Writer Data Sources API
  phrasing_intents:
  - id: listDataSources
    intent: List data sources available for WQL queries
    question: Which tables can I query with Workday Query Language?
  - id: getDataSource
    intent: Get details of one data source
    question: What fields does a particular data source have?
  - id: listDataSourceFields
    intent: List the fields of a data source
    question: Which columns can I select from a given data source?
  - id: listDataSourceFilters
    intent: List filterable fields for a data source
    question: Which fields can I filter a report data source on?
  phrasing_ops: 4
  slug: workday-report-writer-data-sources-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Manage Prism Analytics datasets, which are read-only data collections used in Prism reports and dashboards
  name: Workday Report Writer Datasets API
  phrasing_intents:
  - id: listDatasets
    intent: List Prism Analytics datasets
    question: Which Prism Analytics datasets exist for my reports?
  - id: getDataset
    intent: Get a Prism Analytics dataset
    question: What schema and row count does a Prism dataset have?
  phrasing_ops: 2
  slug: workday-report-writer-datasets-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Execute WQL queries against Workday data sources and retrieve paginated results
  name: Workday Report Writer Query Execution API
  phrasing_intents:
  - id: executeWqlQuery
    intent: Run a Workday Query Language query
    question: How do I run a SQL-like query against Workday data?
  phrasing_ops: 1
  slug: workday-report-writer-query-execution-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: Create and manage Prism Analytics tables that define the schema for external data loaded into Workday for reporting and analytics
  name: Workday Report Writer Tables API
  phrasing_intents:
  - id: listTables
    intent: List Prism Analytics tables
    question: Which Prism Analytics tables exist in my tenant?
  - id: createTable
    intent: Create a Prism Analytics table
    question: How do I define a new table for external data in Prism Analytics?
  - id: getTable
    intent: Get a Prism Analytics table
    question: What fields and state does a Prism Analytics table have?
  - id: updateTable
    intent: Update a Prism Analytics table's name or description
    question: Can I rename an existing Prism Analytics table?
  phrasing_ops: 4
  slug: workday-report-writer-tables-api
artifact_total: 59
collections:
- collection_type: postman
  name: Workday Report Writer Workday Prism Analytics Buckets agentDefinition API
  slug: postman-workday-report-writer-agentdefinition-api
- collection_type: postman
  name: Workday Report Writer Workday Prism Analytics Buckets API
  slug: postman-workday-report-writer-buckets-api
- collection_type: postman
  name: Workday Report Writer Workday Prism Analytics Buckets Custom Reports API
  slug: postman-workday-report-writer-custom-reports-api
- collection_type: postman
  name: Workday Report Writer Workday Prism Analytics Buckets Data Change Tasks API
  slug: postman-workday-report-writer-data-change-tasks-api
- collection_type: postman
  name: Workday Report Writer Workday Prism Analytics Buckets Data Sources API
  slug: postman-workday-report-writer-data-sources-api
- collection_type: postman
  name: Workday Report Writer Workday Prism Analytics Buckets Datasets API
  slug: postman-workday-report-writer-datasets-api
- collection_type: postman
  name: Workday Report Writer Workday Prism Analytics Buckets Query Execution API
  slug: postman-workday-report-writer-query-execution-api
- collection_type: postman
  name: Workday Report Writer Workday Prism Analytics Buckets Tables API
  slug: postman-workday-report-writer-tables-api
- collection_type: open
  name: Workday Report Writer Workday Prism Analytics Buckets agentDefinition API
  slug: open-workday-report-writer-agentdefinition-api
- collection_type: open
  name: Workday Report Writer Workday Prism Analytics Buckets API
  slug: open-workday-report-writer-buckets-api
- collection_type: open
  name: Workday Report Writer Workday Prism Analytics Buckets Custom Reports API
  slug: open-workday-report-writer-custom-reports-api
- collection_type: open
  name: Workday Report Writer Workday Prism Analytics Buckets Data Change Tasks API
  slug: open-workday-report-writer-data-change-tasks-api
- collection_type: open
  name: Workday Report Writer Workday Prism Analytics Buckets Data Sources API
  slug: open-workday-report-writer-data-sources-api
- collection_type: open
  name: Workday Report Writer Workday Prism Analytics Buckets Datasets API
  slug: open-workday-report-writer-datasets-api
- collection_type: open
  name: Workday Report Writer Workday Prism Analytics API
  slug: open-workday-report-writer-prism-analytics
- collection_type: open
  name: Workday Report Writer Workday Prism Analytics Buckets Query Execution API
  slug: open-workday-report-writer-query-execution-api
- collection_type: open
  name: Workday Report Writer Workday Report-as-a-Service (RaaS) REST API
  slug: open-workday-report-writer-raas
- collection_type: open
  name: Workday Report Writer Workday Prism Analytics Buckets Tables API
  slug: open-workday-report-writer-tables-api
- collection_type: open
  name: Workday Report Writer Workday WQL API
  slug: open-workday-report-writer-wql
common:
- group: commercial
  href: https://artifacts.apis.io/workday-report-writer/plans/workday-report-writer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workday-report-writer-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/workday-report-writer/finops/workday-report-writer-finops.yml
  title: ''
  type: FinOps
  url: finops/workday-report-writer-finops.yml
- group: other
  href: https://artifacts.apis.io/workday-report-writer/capabilities/workday-report-writer-capability-edges.yml
  title: Workday Report Writer Business Capability Map
  type: CapabilityMap
  url: capabilities/workday-report-writer-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.workday.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Workday/raas-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Workday/raas-python/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Workday/raas-python/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/Workday/raas-python/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/workday-report-writer/overview
- group: agent
  href: https://artifacts.apis.io/workday-report-writer/agentic-access/workday-report-writer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workday-report-writer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workday-report-writer/security/workday-report-writer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workday-report-writer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workday-report-writer/security/workday-report-writer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workday-report-writer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workday-report-writer/authentication/workday-report-writer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workday-report-writer-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.workday.com/about
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.workday.com/reader/J1YvI9CYZUWl1U7_PSHyHA/KfHiRHLBJB0O63TxIyZCFA
- group: docs
  title: ''
  type: Documentation
  url: https://community.workday.com/api
- group: auth
  title: ''
  type: Authentication
  url: https://doc.workday.com/admin-guide/en-us/workday-api/authentication/index.html
- group: start
  title: ''
  type: Sandbox
  url: https://community.workday.com/articles/6394
- group: other
  title: ''
  type: Hub
  url: https://community.workday.com/
- group: operate
  title: ''
  type: RateLimits
  url: https://doc.workday.com/reader/J1YvI9CYZUWl1U7_PSHyHA/a3a_TL5Tde61ZFJKLtycjg
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workday.com/en-us/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workday.com/en-us/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://community.workday.com/trust/status
- group: operate
  title: ''
  type: Support
  url: https://www.workday.com/en-us/services/support.html
- group: company
  title: ''
  type: Blog
  url: https://blog.workday.com/en-us/technology.html
- group: start
  title: ''
  type: Signup
  url: https://resourcecenter.workday.com/
- group: start
  title: ''
  type: Console
  url: https://developer.workday.com/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Workday
- group: docs
  title: ''
  type: APIReference
  url: https://community.workday.com/sites/default/files/file-hosting/productionapi/index.html
- group: commercial
  href: https://artifacts.apis.io/workday-report-writer/terms/workday-report-writer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workday-report-writer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workday-report-writer/privacy/workday-report-writer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workday-report-writer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workday-report-writer/compliance/workday-report-writer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workday-report-writer-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/workday-report-writer/data-license/workday-report-writer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/workday-report-writer-data-license.yml
created: '2024-01-01'
description: APIs for Workday Report Writer - a tool for creating custom reports and data extracts from Workday HCM and Financial systems.
features:
- description: Build custom reports using Report Writer with calculated fields, subfilters, and grouping across HCM and Financial Management data.
  name: Custom Report Authoring
- description: Expose any advanced custom report as a REST or SOAP web service returning JSON, CSV, XML, or RSS for programmatic consumption.
  name: Report-as-a-Service Web Endpoints
- description: Query Workday data with SQL-like SELECT/FROM/WHERE/ORDER BY/LIMIT syntax against governed data sources for high-performance retrieval.
  name: SQL-Like Data Access via WQL
- description: Programmatically create tables, upload compressed files via buckets, and run data change tasks (insert, update, upsert, delete) in Prism.
  name: External Data Loading with Prism Analytics
- description: Secure access to REST endpoints using OAuth 2.0 client credentials, refresh tokens, and bearer tokens managed through API client setup.
  name: OAuth 2.0 Authentication
- description: Retrieve report data in JSON, CSV, XML, RSS, and other formats with query parameter control over filtering, prompts, and pagination.
  name: Multi-Format Output
finops:
- has_sources: true
  method: generated
  name: Workday Report Writer Finops
  primary_unit: ''
  service_category: Reporting / Analytics
  slug: workday-report-writer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workday-report-writer.png
integrations:
- description: Land Workday RaaS and WQL extracts into Snowflake stages for use in enterprise data warehouse pipelines.
  name: Snowflake
- description: Ingest Workday report data into Databricks for analytics, ML feature engineering, and lakehouse modeling.
  name: Databricks
- description: Connect Tableau to RaaS endpoints or downstream warehouses to build interactive dashboards on Workday HCM and financial data.
  name: Tableau
- description: Use RaaS JSON or CSV outputs as data sources for Microsoft Power BI reports and semantic models.
  name: Power BI
- description: Orchestrate Workday API calls in iPaaS workflows that move data between Workday and third-party SaaS applications.
  name: Workato
- description: Build integration pipelines using SnapLogic's Workday Snap Pack to read RaaS, WQL, and Prism endpoints.
  name: SnapLogic
- description: Connect Workday APIs to ERP, CRM, and HRIS systems through Boomi AtomSphere integration processes.
  name: Boomi
json_schemas:
- name: Workday Prism Analytics Table Schema
  property_count: 1
  slug: workday-report-writer-prism-table
layout: provider
modified: '2026-05-19'
name: Workday Report Writer
nav: Providers
network: true
overview: 'Workday Report Writer publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agent Definition API, Buckets API, Custom Reports API, and 6 more. Tagged areas include Analytics, Enterprise, ERP, Finance, and HRMS.


  The Workday Report Writer catalog on APIs.io includes 1 Spectral governance ruleset.


  Workday Report Writer''s developer surface includes authentication, developer portal, getting-started guide, documentation, sandbox, support, engineering blog, and 26 more developer resources.'
plans:
- name: Workday Report Writer Plans Pricing
  plan_count: 1
  slug: workday-report-writer-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Workday Report Writer Rate Limits
  slug: workday-report-writer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Workday Report Writer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: workday-report-writer-jsonschema-spectral-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: base
      contribution: 0.02
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.84
  coverage:
    artifact_dirs: 25
    catalog_earned: 47.7
    catalog_earned_first_party: 0.0
    catalog_gap: 67.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.6
  facets:
    access_clarity: 53.2
    contract_governance: 9.8
    contract_quality: 61.6
    developer_ergonomics: 57.0
    discoverability: 62.5
    operational_transparency: 38.1
  open_source:
    applies: true
    score: 50.0
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workday-report-writer/workday-report-writer-2026-06-20T201608.png
security:
- kind: authentication
  name: Workday Report Writer Authentication
  slug: workday-report-writer-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Workday Report Writer Domain Security
  slug: workday-report-writer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Workday Report Writer Trust Center
  slug: workday-report-writer-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
slug: workday-report-writer
solutions:
- description: End-to-end workforce and people analytics built on Report Writer, RaaS, and WQL across the Workday HCM suite.
  name: HCM Reporting
- description: Custom financial reporting and extracts spanning ledgers, projects, procurement, and revenue across Workday Financial Management.
  name: Financial Management Reporting
- description: Bring external data into Workday and combine with native data sets to deliver advanced analytics and self-service reporting.
  name: Prism Analytics
tags:
- Analytics
- Enterprise
- ERP
- Finance
- HRMS
- Reporting
- Software-as-a-Service
use_cases:
- description: Extract headcount, compensation, and turnover metrics from Workday HCM for downstream analytics, dashboards, and board reporting.
  name: HR Analytics and Workforce Reporting
- description: Pull custom financial reports for general ledger, accounts payable, and budget variance analysis in support of period close processes.
  name: Financial Reporting and Close
- description: Schedule RaaS or WQL extracts to feed Snowflake, BigQuery, Redshift, Databricks, or other downstream systems with Workday data.
  name: Data Warehouse and Lake Hydration
- description: Load external CSV or Parquet datasets into Prism Analytics tables to combine with native Workday data for cross-source reporting.
  name: External Data Blending in Prism
- description: Drive payroll vendors, benefits providers, and identity systems with scheduled report extracts derived from Workday source-of-truth data.
  name: Operational Integrations
- description: Generate audit-ready extracts of personnel actions, journal entries, and security configurations for regulatory and SOX compliance.
  name: Compliance and Audit Reporting
website: https://www.workday.com/
---
