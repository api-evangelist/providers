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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: Xceptor Agentic Access
  operation_count: 30
  slug: xceptor-agentic-access
  summary_line: 30 operations · 14 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: API for creating, managing, and executing data processing workflows within the Xceptor platform. Enables programmatic orchestration of automated data processing pipelines including event-driven trigge
  name: Xceptor Workflow API
  slug: xceptor-workflow-api
- description: API for uploading and processing documents through Xceptor's data extraction engine. Supports intelligent document processing using NLP, OCR, and generative AI to transform unstructured documents incl
  name: Xceptor Document Upload API
  slug: xceptor-document-upload-api
- description: API for exporting processed data in various formats. Supports output to multiple downstream systems and data formats including XML, JSON, CSV, and Excel for integration with trading platforms, data wa
  name: Xceptor Data Export API
  slug: xceptor-data-export-api
- description: API and connector framework for integrating Xceptor with external systems and data sources. Provides pre-built connectors for cloud storage (AWS S3, Azure Blob, Google Cloud Storage), messaging system
  name: Xceptor Connector API
  slug: xceptor-connector-api
- baseURL: https://api.xceptor.com/v1
  baseurl_source: declared
  description: Operations for authenticating with the Xceptor platform and managing access tokens.
  name: Xceptor Authentication API
  slug: xceptor-authentication-api
- baseURL: https://api.xceptor.com/v1
  baseurl_source: declared
  description: Operations for configuring and managing connections to external data sources used by the Xceptor platform.
  name: Xceptor Data Sources API
  slug: xceptor-data-sources-api
- baseURL: https://api.xceptor.com/v1
  baseurl_source: declared
  description: Operations for uploading, listing, and managing documents in the Xceptor platform.
  name: Xceptor Documents API
  slug: xceptor-documents-api
- baseURL: https://api.xceptor.com/v1
  baseurl_source: declared
  description: Operations for triggering and monitoring document data extraction using Xceptor's AI-powered processing engine.
  name: Xceptor Extraction API
  slug: xceptor-extraction-api
- baseURL: https://api.xceptor.com/v1
  baseurl_source: declared
  description: Operations for checking the health and status of the Xceptor API services.
  name: Xceptor Health API
  slug: xceptor-health-api
- baseURL: https://api.xceptor.com/v1
  baseurl_source: declared
  description: Operations for creating, monitoring, and managing data processing jobs that execute within the Xceptor platform.
  name: Xceptor Jobs API
  slug: xceptor-jobs-api
- baseURL: https://api.xceptor.com/v1
  baseurl_source: declared
  description: Operations for managing extraction templates that define the fields and tables to extract from specific document types.
  name: Xceptor Templates API
  slug: xceptor-templates-api
- baseURL: https://api.xceptor.com/v1
  baseurl_source: declared
  description: Operations for executing workflows, monitoring run status, and retrieving run history and output.
  name: Xceptor Workflow Runs API
  slug: xceptor-workflow-runs-api
- baseURL: https://api.xceptor.com/v1
  baseurl_source: declared
  description: Operations for managing the individual processing steps that compose a workflow, including step ordering and configuration.
  name: Xceptor Workflow Steps API
  slug: xceptor-workflow-steps-api
- baseURL: https://api.xceptor.com/v1
  baseurl_source: declared
  description: Operations for creating, updating, listing, and deleting workflow definitions.
  name: Xceptor Workflows API
  slug: xceptor-workflows-api
artifact_total: 66
collections:
- collection_type: open
  name: Xceptor Document Upload Authentication API
  slug: open-xceptor-authentication-api
- collection_type: open
  name: Xceptor Document Upload Authentication Data Sources API
  slug: open-xceptor-data-sources-api
- collection_type: open
  name: Xceptor Document Upload API
  slug: open-xceptor-document-upload-api
- collection_type: open
  name: Xceptor Document Upload Authentication Documents API
  slug: open-xceptor-documents-api
- collection_type: open
  name: Xceptor Document Upload Authentication Extraction API
  slug: open-xceptor-extraction-api
- collection_type: open
  name: Xceptor Document Upload Authentication Health API
  slug: open-xceptor-health-api
- collection_type: open
  name: Xceptor Document Upload Authentication Jobs API
  slug: open-xceptor-jobs-api
- collection_type: open
  name: Xceptor REST API
  slug: open-xceptor-rest-api
- collection_type: open
  name: Xceptor Document Upload Authentication Templates API
  slug: open-xceptor-templates-api
- collection_type: open
  name: Xceptor Workflow API
  slug: open-xceptor-workflow-api
- collection_type: open
  name: Xceptor Document Upload Authentication Workflow Runs API
  slug: open-xceptor-workflow-runs-api
- collection_type: open
  name: Xceptor Document Upload Authentication Workflow Steps API
  slug: open-xceptor-workflow-steps-api
- collection_type: open
  name: Xceptor Document Upload Authentication Workflows API
  slug: open-xceptor-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/xceptor/plans/xceptor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xceptor-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/xceptor/finops/xceptor-finops.yml
  title: ''
  type: FinOps
  url: finops/xceptor-finops.yml
- group: agent
  href: https://artifacts.apis.io/xceptor/agentic-access/xceptor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xceptor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xceptor/security/xceptor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xceptor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xceptor/authentication/xceptor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xceptor-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.xceptor.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.xceptor.com/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://docs.xceptor.com/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.xceptor.com/rate-limits
- group: operate
  title: ''
  type: StatusPage
  url: https://status.xceptor.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xceptor.com/legal-tcs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xceptor.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.xceptor.com/contact-us
- group: company
  title: ''
  type: Website
  url: https://www.xceptor.com
- group: other
  title: ''
  type: Platform
  url: https://www.xceptor.com/platform
- group: other
  title: ''
  type: Solutions
  url: https://www.xceptor.com/solutions
- group: company
  title: ''
  type: Blog
  url: https://www.xceptor.com/blogs
- group: company
  title: ''
  type: Newsroom
  url: https://www.xceptor.com/company/newsroom
- group: operate
  title: ''
  type: Support
  url: https://xceptor.zendesk.com/hc/en-gb
- group: learn
  title: ''
  type: Training
  url: https://www.xceptor.com/support/training
- group: operate
  title: ''
  type: Community
  url: https://connect.xceptor.com
- group: learn
  title: ''
  type: Academy
  url: https://academy.xceptor.com/learn
- group: other
  title: ''
  type: Resources
  url: https://www.xceptor.com/resources
- group: other
  title: ''
  type: Glossary
  url: https://www.xceptor.com/resources/glossary
- group: learn
  title: ''
  type: Webinars
  url: https://www.xceptor.com/resources/webinars
- group: learn
  title: ''
  type: Videos
  url: https://www.xceptor.com/resources/videos
- group: company
  title: ''
  type: About
  url: https://www.xceptor.com/about
- group: company
  title: ''
  type: Partners
  url: https://www.xceptor.com/find-a-partner
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xceptor
- group: other
  title: ''
  type: X
  url: https://x.com/xceptor
- group: other
  title: ''
  type: Connector Marketplace
  url: https://app.xceptor.cloud/xsllibrary/mx/home/
- group: other
  title: ''
  type: Azure Marketplace
  url: https://azuremarketplace.microsoft.com/en-us/marketplace/apps/xceptor.xceptor
- group: build
  title: ''
  type: Integrations
  url: https://www.xceptor.com/partners
- group: commercial
  href: https://artifacts.apis.io/xceptor/terms/xceptor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xceptor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xceptor/privacy/xceptor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xceptor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xceptor/eligibility/xceptor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xceptor-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/xceptor/data-license/xceptor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xceptor-data-license.yml
created: '2024-01-01'
description: Xceptor is a data automation platform that helps organizations extract, transform, and integrate data from various sources, particularly focused on document processing and financial data automation.
finops:
- has_sources: true
  method: generated
  name: Xceptor Finops
  primary_unit: ''
  service_category: Data Automation Platform
  slug: xceptor-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xceptor.png
json_schemas:
- name: AccessToken
  property_count: 4
  slug: xceptor-accesstoken
- name: BatchFileError
  property_count: 2
  slug: xceptor-batchfileerror
- name: BatchUploadResult
  property_count: 6
  slug: xceptor-batchuploadresult
- name: BoundingBox
  property_count: 4
  slug: xceptor-boundingbox
- name: DataSource
  property_count: 7
  slug: xceptor-datasource
- name: DataSourceList
  property_count: 2
  slug: xceptor-datasourcelist
- name: Document
  property_count: 12
  slug: xceptor-document
- name: DocumentList
  property_count: 2
  slug: xceptor-documentlist
- name: Error
  property_count: 3
  slug: xceptor-error
- name: ExtractedField
  property_count: 7
  slug: xceptor-extractedfield
- name: ExtractedTable
  property_count: 5
  slug: xceptor-extractedtable
- name: ExtractionResult
  property_count: 9
  slug: xceptor-extractionresult
- name: FieldDefinition
  property_count: 4
  slug: xceptor-fielddefinition
- name: HealthStatus
  property_count: 4
  slug: xceptor-healthstatus
- name: Job
  property_count: 9
  slug: xceptor-job
- name: JobCreate
  property_count: 5
  slug: xceptor-jobcreate
- name: JobList
  property_count: 2
  slug: xceptor-joblist
- name: Pagination
  property_count: 4
  slug: xceptor-pagination
- name: StepResult
  property_count: 8
  slug: xceptor-stepresult
- name: TableDefinition
  property_count: 2
  slug: xceptor-tabledefinition
- name: Template
  property_count: 9
  slug: xceptor-template
- name: TemplateList
  property_count: 2
  slug: xceptor-templatelist
- name: Workflow
  property_count: 11
  slug: xceptor-workflow
- name: WorkflowCreate
  property_count: 5
  slug: xceptor-workflowcreate
- name: WorkflowList
  property_count: 2
  slug: xceptor-workflowlist
- name: WorkflowRun
  property_count: 10
  slug: xceptor-workflowrun
- name: WorkflowRunCreate
  property_count: 1
  slug: xceptor-workflowruncreate
- name: WorkflowRunList
  property_count: 2
  slug: xceptor-workflowrunlist
- name: WorkflowStep
  property_count: 6
  slug: xceptor-workflowstep
- name: WorkflowStepCreate
  property_count: 5
  slug: xceptor-workflowstepcreate
- name: WorkflowUpdate
  property_count: 6
  slug: xceptor-workflowupdate
json_structures:
- name: Xceptor Structure
  property_count: 0
  slug: xceptor-structure
layout: provider
modified: '2026-05-19'
name: Xceptor
nav: Providers
network: true
overview: 'Xceptor publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Workflow API, Authentication API, Data Sources API, and 11 more. Tagged areas include API Integration, Data Automation, Data Extraction, Document Processing, and ETL.


  The Xceptor catalog on APIs.io includes 1 Spectral governance ruleset.


  Xceptor''s developer surface includes authentication, developer portal, getting-started guide, engineering blog, support, training material, academy / training, and 30 more developer resources.'
plans:
- name: Xceptor Plans Pricing
  plan_count: 1
  slug: xceptor-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Xceptor Rate Limits
  slug: xceptor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Xceptor — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: xceptor-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.66
  coverage:
    artifact_dirs: 24
    catalog_earned: 42.3
    catalog_earned_first_party: 0.0
    catalog_gap: 72.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 9.8
    contract_quality: 61.1
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 35.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xceptor/xceptor-2026-06-20T201656.png
security:
- kind: authentication
  name: Xceptor Authentication
  slug: xceptor-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Xceptor Domain Security
  slug: xceptor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xceptor
tags:
- API Integration
- Data Automation
- Data Extraction
- Document Processing
- ETL
- Financial Data
- Financial Services
- Intelligent Document Processing
- Reconciliation
- Trade Operations
website: https://www.xceptor.com
---
