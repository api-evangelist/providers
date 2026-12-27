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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: na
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
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 2
  name: SnapLogic Agentic Access
  operation_count: 16
  slug: snaplogic-agentic-access
  summary_line: 16 operations · 9 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: SnapLogic API Management enables organizations to create, manage, secure, and monitor APIs throughout their lifecycle. It supports exposing SnapLogic pipelines as APIs or creating APIs from an OpenAPI
  name: SnapLogic API Management
  slug: snaplogic-api-management
- description: The SnapLogic Snap Development SDK provides a Java-based framework for building custom Snaps for the SnapLogic Intelligent Integration Platform. Snaps are streaming data processors that consume and pr
  name: SnapLogic Snap Development SDK
  slug: snaplogic-snap-development
- description: SnapLogic provides an AI-powered, all-in-one generative integration platform that unifies data across on-premises, hybrid, and cloud environments. It streamlines complex workflows, enabling rapid deve
  name: SnapLogic
  slug: snaplogic
- baseURL_template: https://{org}.snaplogic.com/api/1
  baseurl_source: spec_template
  description: Control project access, permissions, and asset management including project creation, renaming, deletion, and ACL management.
  name: SnapLogic Asset Management API
  phrasing_intents:
  - id: getAssetPrivileges
    intent: Check my privileges on a project path
    question: What permissions do I have on a particular project or space?
  - id: grantAssetAccess
    intent: Grant users or groups access to a path
    question: How do I give a user or group access to a project space?
  - id: revokeAssetAccess
    intent: Revoke all access from a user or group
    question: How do I remove a user's access to a project path?
  - id: createProject
    intent: Create a project or project space
    question: How do I create a new project at a path?
  - id: renameProject
    intent: Rename a project or project space
    question: How do I rename a project or project space?
  - id: deleteProject
    intent: Delete a project or project space
    question: How do I delete a project at a path?
  phrasing_ops: 6
  slug: snaplogic-asset-management-api
- baseURL_template: https://{org}.snaplogic.com/api/1
  baseurl_source: spec_template
  description: Monitor and control pipeline execution state, performance metrics, and concurrent execution statistics.
  name: SnapLogic Runtime API
  phrasing_intents:
  - id: listPipelineExecutions
    intent: List pipeline executions in an org
    question: Which pipelines ran in my organization last week?
  - id: getPipelineExecution
    intent: Get a pipeline execution
    question: What happened in a specific pipeline run?
  - id: resumePipelineExecution
    intent: Resume a paused pipeline execution
    question: How do I restart a pipeline that was paused?
  - id: stopPipelineExecution
    intent: Stop a running pipeline execution
    question: How do I stop a pipeline that is still running?
  - id: getExecutionMetrics
    intent: Get concurrent and daily execution metrics
    question: How many pipelines run concurrently in my org?
  - id: getDailyExecutionMetrics
    intent: Get daily pipeline execution metrics
    question: How many pipelines ran each day in my org?
  - id: getConcurrentExecutionMetrics
    intent: Get concurrent pipeline executions
    question: How many pipelines were running at the same time in my org?
  phrasing_ops: 7
  slug: snaplogic-runtime-api
- baseURL_template: https://{org}.snaplogic.com/api/1
  baseurl_source: spec_template
  description: Enable, disable, and manage task configuration for triggered and scheduled pipeline tasks.
  name: SnapLogic Tasks API
  phrasing_intents:
  - id: updateTaskOwner
    intent: Change who owns a task
    question: How do I reassign a task to another user?
  phrasing_ops: 1
  slug: snaplogic-tasks-api
- baseURL_template: https://{org}.snaplogic.com/api/1
  baseurl_source: spec_template
  description: Manage user accounts, groups, and membership for SnapLogic organizations.
  name: SnapLogic Users and Groups API
  phrasing_intents:
  - id: getUserSettings
    intent: Get my app access settings
    question: Which apps am I currently allowed to access?
  - id: updateUserAppAccess
    intent: Grant or revoke app access for a user
    question: How do I revoke a user's access to an app?
  phrasing_ops: 2
  slug: snaplogic-users-and-groups-api
artifact_total: 136
collections:
- collection_type: postman
  name: SnapLogic Public APIs Asset Management API
  slug: postman-snaplogic-asset-management-api
- collection_type: postman
  name: SnapLogic Public APIs Asset Management Runtime API
  slug: postman-snaplogic-runtime-api
- collection_type: postman
  name: SnapLogic Public APIs Asset Management Tasks API
  slug: postman-snaplogic-tasks-api
- collection_type: postman
  name: SnapLogic Public APIs Asset Management Users and Groups API
  slug: postman-snaplogic-users-and-groups-api
- collection_type: open
  name: SnapLogic Public APIs Asset Management API
  slug: open-snaplogic-asset-management-api
- collection_type: open
  name: SnapLogic Public APIs
  slug: open-snaplogic-public-apis
- collection_type: open
  name: SnapLogic Public APIs Asset Management Runtime API
  slug: open-snaplogic-runtime-api
- collection_type: open
  name: SnapLogic Public APIs Asset Management Tasks API
  slug: open-snaplogic-tasks-api
- collection_type: open
  name: SnapLogic Public APIs Asset Management Users and Groups API
  slug: open-snaplogic-users-and-groups-api
common:
- group: auth
  href: https://artifacts.apis.io/snaplogic/well-known/snaplogic-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snaplogic-trust-security.txt
- group: commercial
  href: https://artifacts.apis.io/snaplogic/finops/snaplogic-finops.yml
  title: ''
  type: FinOps
  url: finops/snaplogic-finops.yml
- group: operate
  href: https://artifacts.apis.io/snaplogic/rate-limits/snaplogic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/snaplogic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/snaplogic/plans/snaplogic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snaplogic-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snaplogic/rules/snaplogic-rules.yml
  title: ''
  type: Spectral
  url: rules/snaplogic-rules.yml
- group: design
  href: https://artifacts.apis.io/snaplogic/rules/snaplogic-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/snaplogic-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/snaplogic/json-ld/snaplogic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snaplogic-context.jsonld
- group: design
  href: https://artifacts.apis.io/snaplogic/vocabulary/snaplogic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snaplogic-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/snaplogic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/snaplogic/data-model/snaplogic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snaplogic-data-model.yml
- group: design
  href: https://artifacts.apis.io/snaplogic/errors/snaplogic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/snaplogic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/snaplogic/conformance/snaplogic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snaplogic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snaplogic/llms/snaplogic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snaplogic-llms.txt
- group: auth
  href: https://artifacts.apis.io/snaplogic/well-known/snaplogic-docs-snaplogic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snaplogic-docs-snaplogic-security.txt
- group: auth
  href: https://artifacts.apis.io/snaplogic/well-known/snaplogic-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snaplogic-community-security.txt
- group: agent
  href: https://artifacts.apis.io/snaplogic/well-known/snaplogic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snaplogic-well-known.yml
- group: other
  href: https://artifacts.apis.io/snaplogic/hosts/snaplogic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snaplogic-hosts.yml
- group: other
  href: https://artifacts.apis.io/snaplogic/vendors/snaplogic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snaplogic-vendors.yml
- group: build
  href: https://artifacts.apis.io/snaplogic/packages/snaplogic-packages.yml
  title: ''
  type: Packages
  url: packages/snaplogic-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.snaplogic.com/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/SnapLogicDev/sdk/packages/358891?version=45.0.35817
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.snaplogic.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/snaplogic/overview
- group: agent
  href: https://artifacts.apis.io/snaplogic/agentic-access/snaplogic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snaplogic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/snaplogic/security/snaplogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snaplogic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/snaplogic/authentication/snaplogic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snaplogic-authentication.yml
- group: docs
  title: Documentation
  type: Documentation
  url: https://docs-snaplogic.atlassian.net/wiki/spaces/SD/overview
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/snaplogic/
- group: company
  title: iPaaS Solution for the Enterprise | SnapLogic
  type: Website
  url: https://www.snaplogic.com/
- group: build
  title: SnapLogic Snaps | Pre-built Intelligent Connectors
  type: Integrations
  url: https://www.snaplogic.com/products/snaps
- group: start
  title: Request a Customized Demo of SnapLogic
  type: RequestDemo
  url: https://www.snaplogic.com/request-demo
- group: company
  title: Partner Ecosystem | SnapLogic
  type: Partners
  url: https://www.snaplogic.com/partners
- group: other
  title: SnapLogic Customer Success Stories and Case Studies
  type: Customers
  url: https://www.snaplogic.com/customers
- group: company
  title: The Generative Integration Blog by SnapLogic
  type: Blog
  url: https://www.snaplogic.com/blog
- group: other
  title: SnapLogic Resource Library
  type: eBooks
  url: https://www.snaplogic.com/resources?_resource_type=ebook
- group: other
  title: Evolving the Enterprise Podcast | Hosted by SnapLogic
  type: Podcast
  url: https://www.snaplogic.com/resources/podcasts
- group: learn
  title: SnapLogic Upcoming Events & Webinars
  type: Webinars
  url: https://www.snaplogic.com/resources/events
- group: learn
  title: SnapLogic 101 Training Workshops | SnapLogic
  type: Training
  url: https://www.snaplogic.com/resources/events/customer-workshops
- group: start
  title: SnapLogic User Login
  type: Login
  url: https://cdn.elastic.snaplogic.com/sl/login.html?referrer=https://www.snaplogic.com/
- group: start
  title: Request a Customized Demo of SnapLogic
  type: RequestDemo
  url: https://www.snaplogic.com/request-demo
- group: commercial
  title: SnapLogic Pricing Model for iPaaS, ETL, AI Agents
  type: Pricing
  url: https://www.snaplogic.com/pricing
- group: auth
  title: Security Standards | SnapLogic
  type: Security
  url: https://www.snaplogic.com/security-standards
- group: other
  title: SnapLogic Glossary
  type: Glossary
  url: https://www.snaplogic.com/glossary
- group: operate
  title: Get Help with the SnapLogic Platform for Generative Integration
  type: Support
  url: https://www.snaplogic.com/getting-help
- group: commercial
  title: Privacy and Cookie Policy | SnapLogic
  type: PrivacyPolicy
  url: https://www.snaplogic.com/privacy-policy
- group: commercial
  title: Terms of Use | SnapLogic
  type: TermsOfService
  url: https://www.snaplogic.com/terms-of-use
- group: docs
  title: SnapLogic Public APIs Documentation
  type: Documentation
  url: https://docs.snaplogic.com/public-apis/public-apis-about.html
- group: docs
  title: SnapLogic Documentation Portal
  type: Documentation
  url: https://docs.snaplogic.com/
- group: operate
  title: SnapLogic Community
  type: Forums
  url: https://community.snaplogic.com
- group: start
  title: SnapLogic Getting Started
  type: GettingStarted
  url: https://community.snaplogic.com/t5/getting-started/bd-p/getting_started
- group: operate
  title: SnapLogic Release Notes
  type: ChangeLog
  url: https://docs.snaplogic.com/introduction/release-process.html
- group: learn
  title: SnapLogic Academy
  type: Training
  url: https://learn.snaplogic.com/
- group: auth
  title: SnapLogic Certification
  type: Certification
  url: https://www.snaplogic.com/resources/snaplogic-academy
- group: docs
  title: SnapLogic Developer Documentation
  type: Documentation
  url: https://developer.snaplogic.com/
- group: build
  title: SnapLogic GitHub Organization
  type: GitHubOrganization
  url: https://github.com/SnapLogic
- group: company
  title: About SnapLogic
  type: About
  url: https://www.snaplogic.com/company
- group: company
  title: SnapLogic Careers
  type: Careers
  url: https://www.snaplogic.com/company/careers
- group: company
  title: SnapLogic Newsroom
  type: News
  url: https://www.snaplogic.com/company/newsroom
- group: operate
  title: SnapLogic Press Releases
  type: PressReleases
  url: https://www.snaplogic.com/company/newsroom/press-releases
- group: operate
  title: Contact SnapLogic
  type: Contact
  url: https://www.snaplogic.com/contact-us
- group: other
  title: SnapLogic on X
  type: X
  url: https://x.com/SnapLogic
- group: other
  title: SnapLogic API Management
  type: APIManagement
  url: https://www.snaplogic.com/products/api-management-development
- group: docs
  title: SnapLogic Pipeline APIs in Swagger
  type: Documentation
  url: https://docs.snaplogic.com/manager/view-pipeline-apis.html
- group: docs
  title: SnapLogic Git Integration
  type: Documentation
  url: https://docs.snaplogic.com/cicd/git-integration/git-integration-about.html
- group: docs
  title: SnapLogic API Metrics
  type: Documentation
  url: https://docs.snaplogic.com/monitor/observe-api-metrics.html
- group: commercial
  href: https://artifacts.apis.io/snaplogic/terms/snaplogic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/snaplogic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/snaplogic/privacy/snaplogic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/snaplogic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/snaplogic/eligibility/snaplogic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/snaplogic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/snaplogic/ai-preferences/snaplogic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/snaplogic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/snaplogic/data-license/snaplogic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/snaplogic-data-license.yml
created: '2025-06-06T00:00:00.000Z'
description: SnapLogic provides an Agentic Integration and Applied AI Platform that securely connects applications, data, APIs and AI agents across cloud, on‑premise and hybrid environments for enterprises. The platform offers visual ETL/ELT, no‑code iPaaS, API management, legacy modernization tools, and governed AI agent execution.
examples:
- key_count: 4
  name: SnapLogic List Pipeline Executions Example
  slug: snaplogic-list-pipeline-executions-example
finops:
- has_sources: true
  method: derived
  name: SnapLogic Finops
  primary_unit: ''
  service_category: ''
  slug: snaplogic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/snaplogic.png
json_schemas:
- name: AclRequest
  property_count: 2
  slug: snaplogic-acl-request
- name: AclResponse
  property_count: 2
  slug: snaplogic-acl-response
- name: ConcurrentMetrics
  property_count: 3
  slug: snaplogic-concurrent-metrics
- name: DailyMetrics
  property_count: 5
  slug: snaplogic-daily-metrics
- name: ExecutionMetrics
  property_count: 2
  slug: snaplogic-execution-metrics
- name: SnapLogic Pipeline Execution
  property_count: 11
  slug: snaplogic-pipeline-execution
- name: ProjectRenameRequest
  property_count: 1
  slug: snaplogic-project-rename-request
- name: ProjectRequest
  property_count: 2
  slug: snaplogic-project-request
- name: RuntimeExecution
  property_count: 8
  slug: snaplogic-runtime-execution
- name: RuntimeListResponse
  property_count: 4
  slug: snaplogic-runtime-list-response
- name: SuccessResponse
  property_count: 2
  slug: snaplogic-success-response
- name: UpdateOwnerRequest
  property_count: 2
  slug: snaplogic-update-owner-request
- name: UserAppAccessRequest
  property_count: 2
  slug: snaplogic-user-app-access-request
- name: UserSettings
  property_count: 3
  slug: snaplogic-user-settings
json_structures:
- name: SnapLogic Platform Structure
  property_count: 0
  slug: snaplogic-platform-structure
jsonld:
- class_count: 6
  name: Snaplogic Context
  property_count: 27
  slug: snaplogic-context
layout: provider
modified: '2026-05-19'
name: SnapLogic
nav: Providers
network: true
overview: 'SnapLogic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Asset Management API, Runtime API, Tasks API, and 4 more. Tagged areas include Artificial Intelligence, API Management, Automation, Data Integration, and Integration.


  The SnapLogic catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SnapLogic''s developer surface includes authentication, documentation, engineering blog, training material, pricing, support, getting-started guide, and 63 more developer resources.'
plans:
- name: SnapLogic Plans Pricing
  plan_count: 3
  slug: snaplogic-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: SnapLogic Rate Limits
  slug: snaplogic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SnapLogic — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: snaplogic-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: SnapLogic API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 4
  slug: snaplogic-rules
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.77
  coverage:
    artifact_dirs: 43
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 45.5
    contract_quality: 73.8
    developer_ergonomics: 58.7
    discoverability: 76.8
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/snaplogic/snaplogic-2026-06-20T194106.png
security:
- kind: authentication
  name: SnapLogic Authentication
  slug: snaplogic-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: SnapLogic Domain Security
  slug: snaplogic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: snaplogic-asset-management-grant-revoke
  slug: snaplogic-asset-management-grant-revoke
  url: https://artifacts.apis.io/snaplogic/skills/snaplogic-asset-management-grant-revoke.md
- name: snaplogic-users-and-groups-update-access
  slug: snaplogic-users-and-groups-update-access
  url: https://artifacts.apis.io/snaplogic/skills/snaplogic-users-and-groups-update-access.md
slug: snaplogic
tags:
- Artificial Intelligence
- API Management
- Automation
- Data Integration
- Integration
- iPaaS
- Management
use_cases:
- name: Active Directory
- name: AlloyDB
- name: Amazon Athena
- name: Amazon DynamoDB
- name: Amazon Redshift
- name: Amazon S3
- name: Amazon SNS
- name: Amazon SQS
- name: Anaplan
- name: Apache Kafka
- name: API Suite
- name: Azure Active Directory
- name: Azure Service Bus
- name: Azure SQL
- name: Azure Synapse SQL
- name: Binary
- name: Box
- name: Cassandra
- name: Coupa
- name: Data Catalog
- name: Databricks
- name: Email
- name: Exact Online
- name: Expensify
- name: Flow
- name: Google Analytics 4
- name: Google BigQuery Snaps
- name: Google Cloud Pub/Sub
- name: Google Directory Snaps
- name: Google Sheets
- name: Hadoop
- name: Hive
- name: HubSpot
- name: Infor Birst
- name: JDBC
- name: JIRA Snap
- name: JMS
- name: JSON Web Token
- name: LDAP
- name: Marketo
- name: Metadata
- name: Microsoft Dynamics 365 Business Central
- name: Microsoft Dynamics 365 Finance and SCM
- name: Microsoft Dynamics 365 for Sales
- name: Microsoft Dynamics AX
- name: Microsoft Exchange Online
- name: Microsoft OneDrive
- name: Microsoft Power BI
- name: Microsoft SharePoint
- name: Microsoft Teams
- name: ML Analytics
- name: ML Data Preparation
- name: MongoDB
- name: MQTT
- name: MySQL Snap
- name: Natural Language Processing
- name: NetSuite OpenAir
- name: NetSuite
- name: OPC UA
- name: OpenAPI
- name: Oracle CDC
- name: Oracle Eloqua
- name: Oracle HCM
- name: Oracle
- name: PDF
- name: PLM TC
- name: PostgreSQL
- name: RabbitMQ
- name: Reltio
- name: REST
- name: Salesforce
- name: SAP S/4HANA Cloud
- name: SAP S/4HANA
- name: SAP Snap
- name: SAP SuccessFactors
- name: Script
- name: ServiceNow Snap
- name: Shopify
- name: Snowflake
- name: SOAP
- name: Splunk
- name: SQL Server
- name: Sumo Logic
- name: Syndigo
- name: Tableau
- name: Teradata
- name: Transform
- name: Twilio
- name: Vertica
- name: Workday Prism Snap
- name: Workday
- name: Xactly
- name: Zuora Snap
website: https://www.snaplogic.com/
---
