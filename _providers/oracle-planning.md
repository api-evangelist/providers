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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 0
  name: Oracle Planning Agentic Access
  operation_count: 96
  slug: oracle-planning-agentic-access
  summary_line: 96 operations · 47 acting
api_count: 3
apis:
- description: RESTful API for Oracle Planning and Budgeting Cloud Service providing access to planning applications, data, and metadata. Use the Planning REST APIs to manage and execute jobs, work with members, app
  name: Oracle Planning REST API
  slug: oracle-planning-rest-api
- description: Command-line utility for automating Oracle EPM Cloud administration tasks. EPM Automate enables service administrators to remotely perform tasks including importing and exporting metadata, data, artif
  name: Oracle EPM Automate
  slug: oracle-epm-automate
- description: API for integrating Oracle Smart View for Office with Oracle Planning applications. Smart View provides a common Microsoft Office interface for EPM products, allowing users to view, import, manipulate
  name: Oracle Planning Smart View API
  slug: oracle-planning-smart-view-api
- description: 'REST API for data integration and management in Oracle Planning applications. Provides endpoints for running data rules, integrations, and pipelines, as well as importing and exporting data snapshots '
  name: Oracle Planning Data Management API
  slug: oracle-planning-data-management-api
- description: REST API for lifecycle management and migration operations in Oracle EPM Cloud. Provides endpoints for managing application snapshots, importing and exporting artifacts, managing files and object stor
  name: Oracle EPM Migration REST API
  slug: oracle-epm-migration-rest-api
- description: REST API for managing users, groups, and roles in Oracle EPM Cloud environments. Provides endpoints for user and group administration, role assignment, restricted data access control, encryption key m
  name: Oracle EPM Security REST API
  slug: oracle-epm-security-rest-api
- description: REST API for Oracle Financial Consolidation and Close Cloud Service (FCCS). Provides endpoints for retrieving and managing journals, submitting, approving, posting, and rejecting journals, updating jo
  name: Oracle Financial Consolidation and Close REST API
  slug: oracle-financial-consolidation-and-close-rest-api
- description: REST API for Oracle Account Reconciliation Cloud Service (ARCS). Provides endpoints for creating reconciliations, changing period status, importing pre-mapped transactions, importing profiles, importi
  name: Oracle Account Reconciliation REST API
  slug: oracle-account-reconciliation-rest-api
- description: REST API for Oracle Tax Reporting Cloud Service. Provides endpoints for retrieving the REST API version, importing supplementation data, copying data, clearing data, and deploying form templates for t
  name: Oracle Tax Reporting REST API
  slug: oracle-tax-reporting-rest-api
- description: REST API for Oracle Enterprise Profitability and Cost Management Cloud Service. Provides endpoints for model calculation, data operations, and managing profitability models used to compute cost and re
  name: Oracle Enterprise Profitability and Cost Management REST API
  slug: oracle-enterprise-profitability-and-cost-management-rest-api
- description: REST API for the classic Oracle Profitability and Cost Management Cloud Service. Provides endpoints for managing data grants, point-of-view operations, query exports, and file-based application manage
  name: Oracle Profitability and Cost Management REST API
  slug: oracle-profitability-and-cost-management-rest-api
- description: REST API for Oracle FreeForm Cloud Service. FreeForm provides a flexible EPM application building environment using the same Planning REST APIs for job management, member operations, planning units, s
  name: Oracle FreeForm REST API
  slug: oracle-freeform-rest-api
- description: REST API for Oracle EPM Task Manager. Provides endpoints for managing task status, deploying templates, and managing Oracle Integration Cloud connections within the financial close process and other E
  name: Oracle EPM Task Manager REST API
  slug: oracle-epm-task-manager-rest-api
- description: REST API for Oracle EPM Enterprise Journals. Provides endpoints for executing journal jobs and retrieving and managing enterprise journal entries across EPM Cloud services for cross-application journa
  name: Oracle EPM Enterprise Journals REST API
  slug: oracle-epm-enterprise-journals-rest-api
- description: Java-based scripting API for Oracle EPM Cloud that enables Groovy scripts to perform operations against the EPM object model. Allows dynamic generation of calculation scripts at runtime, validation ch
  name: Oracle EPM Groovy Scripting API
  slug: oracle-epm-groovy-scripting-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Applications API from Oracle Planning — 2 operation(s) for applications.
  name: Oracle Planning Applications API
  slug: oracle-planning-applications-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Applications/Connections API from Oracle Planning — 3 operation(s) for applications/connections.
  name: Oracle Planning Applications/Connections API
  slug: oracle-planning-applications-connections-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Applications/Dimensions API from Oracle Planning — 9 operation(s) for applications/dimensions.
  name: Oracle Planning Applications/Dimensions API
  slug: oracle-planning-applications-dimensions-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Applications/Dimensions/Mappings API from Oracle Planning — 4 operation(s) for applications/dimensions/mappings.
  name: Oracle Planning Applications/Dimensions/Mappings API
  slug: oracle-planning-applications-dimensions-mappings-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: View and manage the Narrative Reporting Library artifacts.
  name: Oracle Planning Artifacts API
  slug: oracle-planning-artifacts-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Audit API from Oracle Planning — 2 operation(s) for audit.
  name: Oracle Planning Audit API
  slug: oracle-planning-audit-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: View and manage the Narrative Reporting Books and their content.
  name: Oracle Planning Books API
  slug: oracle-planning-books-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: View and manage the Narrative Reporting Bursting Definitions and their content.
  name: Oracle Planning Bursting Definitions API
  slug: oracle-planning-bursting-definitions-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Extracts API from Oracle Planning — 2 operation(s) for extracts.
  name: Oracle Planning Extracts API
  slug: oracle-planning-extracts-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Global Connections API from Oracle Planning — 3 operation(s) for global connections.
  name: Oracle Planning Global Connections API
  slug: oracle-planning-global-connections-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The OIC Integrations API from Oracle Planning — 5 operation(s) for oic integrations.
  name: Oracle Planning OIC Integrations API
  slug: oracle-planning-oic-integrations-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Policies API from Oracle Planning — 2 operation(s) for policies.
  name: Oracle Planning Policies API
  slug: oracle-planning-policies-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: View and manage the Narrative Reporting Report Packages and their content.
  name: Oracle Planning Report Packages API
  slug: oracle-planning-report-packages-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: View and manage the Narrative Reporting Report Snapshots and their content.
  name: Oracle Planning Report Snapshots API
  slug: oracle-planning-report-snapshots-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: View and manage the Narrative Reporting Reports and their content.
  name: Oracle Planning Reports API
  slug: oracle-planning-reports-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Requests API from Oracle Planning — 9 operation(s) for requests.
  name: Oracle Planning Requests API
  slug: oracle-planning-requests-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The System Settings API from Oracle Planning — 1 operation(s) for system settings.
  name: Oracle Planning System Settings API
  slug: oracle-planning-system-settings-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Templates API from Oracle Planning — 2 operation(s) for templates.
  name: Oracle Planning Templates API
  slug: oracle-planning-templates-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Views API from Oracle Planning — 2 operation(s) for views.
  name: Oracle Planning Views API
  slug: oracle-planning-views-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Views/Viewpoints API from Oracle Planning — 5 operation(s) for views/viewpoints.
  name: Oracle Planning Views/Viewpoints API
  slug: oracle-planning-views-viewpoints-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Views/Viewpoints/Nodes API from Oracle Planning — 4 operation(s) for views/viewpoints/nodes.
  name: Oracle Planning Views/Viewpoints/Nodes API
  slug: oracle-planning-views-viewpoints-nodes-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Files API from Oracle Planning — 6 operation(s) for files.
  name: Oracle Planning Files API
  slug: oracle-planning-files-api
- baseURL: https://{serviceHost}/HyperionPlanning/rest
  baseurl_source: declared
  description: The Jobs API from Oracle Planning — 4 operation(s) for jobs.
  name: Oracle Planning Jobs API
  slug: oracle-planning-jobs-api
artifact_total: 52
common:
- group: other
  href: https://artifacts.apis.io/oracle-planning/capabilities/oracle-planning-capability-edges.yml
  title: Oracle Planning Business Capability Map
  type: CapabilityMap
  url: capabilities/oracle-planning-capability-edges.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://www.oracle.com/mysql/roadmap/
- group: agent
  href: https://artifacts.apis.io/oracle-planning/agentic-access/oracle-planning-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-planning-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/oracle-planning/rules/oracle-planning-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-planning-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-planning/json-ld/oracle-planning-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-planning-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-planning/vocabulary/oracle-planning-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-planning-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oracle-planning/data-model/oracle-planning-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oracle-planning-data-model.yml
- group: design
  href: https://artifacts.apis.io/oracle-planning/conventions/oracle-planning-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oracle-planning-conventions.yml
- group: design
  href: https://artifacts.apis.io/oracle-planning/lifecycle/oracle-planning-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oracle-planning-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oracle-planning/errors/oracle-planning-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oracle-planning-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oracle-planning/conformance/oracle-planning-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oracle-planning-conformance.yml
- group: other
  href: https://artifacts.apis.io/oracle-planning/hosts/oracle-planning-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oracle-planning-hosts.yml
- group: other
  href: https://artifacts.apis.io/oracle-planning/vendors/oracle-planning-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oracle-planning-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.oracle.com/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/cloud/pricing/
- group: auth
  href: https://artifacts.apis.io/oracle-planning/authentication/oracle-planning-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-planning-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-planning/plans/oracle-planning-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-planning-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oracle-planning/rate-limits/oracle-planning-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-planning-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-planning/finops/oracle-planning-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-planning-finops.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: auth
  href: https://artifacts.apis.io/oracle-planning/security/oracle-planning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-planning-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://cloud.oracle.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/cloud/saas/enterprise-performance-management-common/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oracle.com/en/cloud/saas/epm-cloud/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.oracle.com/en/cloud/saas/enterprise-performance-management-common/prest/about_the_rest_api_for_cloud_plan_budget_guide.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.oracle.com/en/cloud/saas/readiness/epm.html
- group: learn
  title: ''
  type: Training
  url: https://docs.oracle.com/en/cloud/saas/epm-cloud/training.html
- group: learn
  title: ''
  type: Tutorials
  url: https://docs.oracle.com/en/cloud/saas/planning-budgeting-cloud/tutorials.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
- group: company
  title: ''
  type: Blog
  url: https://blogs.oracle.com/proactivesupportepm/
- group: operate
  title: ''
  type: Community
  url: https://community.oracle.com/customerconnect/categories/epm-epm-platform
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/performance-management/
- group: start
  title: ''
  type: Login
  url: https://cloud.oracle.com
- group: start
  title: ''
  type: Signup
  url: https://www.oracle.com/cloud/free/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: commercial
  href: https://artifacts.apis.io/oracle-planning/terms/oracle-planning-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oracle-planning-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oracle-planning/privacy/oracle-planning-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oracle-planning-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oracle-planning/eligibility/oracle-planning-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oracle-planning-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oracle-planning/ai-preferences/oracle-planning-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oracle-planning-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-planning/data-license/oracle-planning-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oracle-planning-data-license.yml
created: '2024-01-01'
description: A collection of APIs for Oracle Planning and Budgeting Cloud Service (PBCS) and Enterprise Performance Management (EPM) Planning. Oracle EPM Cloud provides REST APIs across planning, budgeting, forecasting, financial consolidation, account reconciliation, tax reporting, narrative reporting, profitability and cost management, and enterprise data management services.
finops:
- has_sources: false
  method: generated
  name: Oracle Planning Finops
  primary_unit: request
  service_category: API
  slug: oracle-planning-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oracle-planning.png
json_schemas:
- name: ArtifactForCreate
  property_count: 6
  slug: oracle-planning-artifact-for-create
- name: Artifact
  property_count: 19
  slug: oracle-planning-artifact
- name: Book
  property_count: 15
  slug: oracle-planning-book
- name: Job
  property_count: 2
  slug: oracle-planning-job
- name: Report
  property_count: 15
  slug: oracle-planning-report
- name: ReportSnapshot
  property_count: 15
  slug: oracle-planning-report-snapshot
jsonld:
- class_count: 33
  name: Oracle Planning Context
  property_count: 94
  slug: oracle-planning-context
layout: provider
modified: '2026-08-21'
name: Oracle Planning
nav: Providers
network: true
overview: 'Oracle Planning publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Applications API, Applications/Connections API, Applications/Dimensions API, and 35 more. Tagged areas include Budgeting, Cloud, Consolidation, Enterprise, and EPM.


  The Oracle Planning catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Oracle Planning''s developer surface includes pricing, authentication, developer portal, documentation, getting-started guide, changelog, training material, and 36 more developer resources.'
plans:
- name: Oracle Planning Plans Pricing
  plan_count: 3
  slug: oracle-planning-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Oracle Planning Rate Limits
  slug: oracle-planning-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Oracle Planning API Rules
  rule_count: 50
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 12
  slug: oracle-planning-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.14
  coverage:
    artifact_dirs: 33
    catalog_earned: 71.8
    catalog_earned_first_party: 0.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 58.4
    developer_ergonomics: 55.8
    discoverability: 71.4
    operational_transparency: 54.8
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/oracle-planning/oracle-planning-2026-06-20T191139.png
security:
- kind: authentication
  name: Oracle Planning Authentication
  slug: oracle-planning-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Oracle Planning Domain Security
  slug: oracle-planning-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oracle-planning
tags:
- Budgeting
- Cloud
- Consolidation
- Enterprise
- EPM
- Financial Close
- Financial Planning
- Forecasting
- Oracle
- Planning
website: https://www.oracle.com/performance-management/
---
