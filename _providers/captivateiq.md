---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Attribute Worksheets API from CaptivateIQ — 5 operation(s) for attribute worksheets.
  name: CaptivateIQ Attribute Worksheets API
  phrasing_intents:
  - id: attribute_worksheets_list
    intent: List attribute worksheets
    question: Which attribute worksheets exist for a period group?
  - id: attribute_worksheets_columns_custom_picklist_options_list
    intent: List custom picklist options for a column
    question: What values are in a custom picklist column of an attribute worksheet?
  - id: attribute_worksheets_columns_custom_picklist_options_import_create
    intent: Bulk import custom picklist options
    question: How do I load many picklist values into a worksheet column at once?
  - id: attribute_worksheets_records_list
    intent: List records in an attribute worksheet
    question: What records are in an attribute worksheet?
  - id: attribute_worksheets_records_batch_create
    intent: Create or delete worksheet records in bulk
    question: How do I add many records to an attribute worksheet in one request?
  phrasing_ops: 5
  slug: captivateiq-attribute-worksheets-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Audit Logs API from CaptivateIQ — 1 operation(s) for audit logs.
  name: CaptivateIQ Audit Logs API
  phrasing_intents:
  - id: audit_logs_list
    intent: List audit log entries
    question: Who changed what in CaptivateIQ and when?
  phrasing_ops: 1
  slug: captivateiq-audit-logs-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Commission Plans API from CaptivateIQ — 5 operation(s) for commission plans.
  name: CaptivateIQ Commission Plans API
  phrasing_intents:
  - id: period_groups_list
    intent: List period groups
    question: Which period groups are set up for commission payouts?
  - id: period_groups_retrieve
    intent: Get a period group
    question: What are the details of one period group?
  - id: plans_list
    intent: List commission plans
    question: Which commission plans exist?
  - id: plans_retrieve
    intent: Get a commission plan
    question: What are the details of one commission plan?
  - id: plans_period_groups_employee_assumptions_export_create
    intent: Export employee assumptions for a period group
    question: Can I export employee assumptions for a period group as CSV?
  phrasing_ops: 5
  slug: captivateiq-commission-plans-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Dashboards API from CaptivateIQ — 2 operation(s) for dashboards.
  name: CaptivateIQ Dashboards API
  phrasing_intents:
  - id: dashboards_published_dashboards_list
    intent: List published dashboards
    question: Which dashboards have been published for sharing?
  - id: dashboards_embedded_share_create
    intent: Share a dashboard with users
    question: How do I share a dashboard with specific people?
  - id: dashboards_embedded_share_destroy
    intent: Revoke dashboard access for users
    question: How do I stop certain users from viewing a dashboard?
  - id: dashboards_embedded_share_list
    intent: List users with dashboard access
    question: Who has access to a particular dashboard?
  phrasing_ops: 4
  slug: captivateiq-dashboards-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Data Workbooks API from CaptivateIQ — 2 operation(s) for data workbooks.
  name: CaptivateIQ Data Workbooks API
  phrasing_intents:
  - id: data_workbooks_list
    intent: List data workbooks
    question: Which data workbooks are set up for my data worksheets?
  - id: data_workbooks_retrieve
    intent: Get a data workbook
    question: How do I view the details of one data workbook?
  phrasing_ops: 2
  slug: captivateiq-data-workbooks-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Data Worksheets API from CaptivateIQ — 8 operation(s) for data worksheets.
  name: CaptivateIQ Data Worksheets API
  phrasing_intents:
  - id: data_worksheets_list
    intent: List data worksheets
    question: Which raw and derived worksheets exist in my data workbooks?
  - id: data_worksheets_retrieve
    intent: Get a data worksheet
    question: What are the details of one data worksheet?
  - id: data_worksheets_records_create
    intent: Create a record in a worksheet
    question: How do I add a new row of data to a worksheet?
  - id: data_worksheets_records_list
    intent: List records in a worksheet
    question: What raw data rows are in a worksheet?
  - id: data_worksheets_records_batch_create
    intent: Upsert and delete worksheet records in bulk
    question: Can I update many worksheet rows and delete others in one request?
  - id: data_worksheets_records_export_create
    intent: Export worksheet records as CSV
    question: How do I download all worksheet rows as a CSV file?
  - id: data_worksheets_records_import_create
    intent: Import records into a worksheet
    question: How do I bulk import a CSV file of data into a worksheet?
  - id: data_worksheets_records_import_template_retrieve
    intent: Get a worksheet import template
    question: What does a worksheet import file need to look like?
  phrasing_ops: 11
  slug: captivateiq-data-worksheets-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Employee Assumptions API from CaptivateIQ — 3 operation(s) for employee assumptions.
  name: CaptivateIQ Employee Assumptions API
  phrasing_intents:
  - id: employee_assumptions_create
    intent: Create an employee assumption
    question: How do I set up an assumption for an employee over a period?
  - id: employee_assumptions_list
    intent: List employee assumptions
    question: Which employees have assumptions set up for a given period group?
  - id: employee_assumptions_batch_create
    intent: Create, update or delete employee assumptions in bulk
    question: Can I create or delete many employee assumptions for one period group at once?
  - id: employee_assumptions_destroy
    intent: Delete an employee assumption
    question: How do I remove an employee assumption?
  - id: employee_assumptions_retrieve
    intent: Get an employee assumption
    question: How do I view one employee assumption by ID?
  - id: employee_assumptions_update
    intent: Update an employee assumption
    question: How do I change the end date of an existing employee assumption?
  phrasing_ops: 6
  slug: captivateiq-employee-assumptions-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Employees API from CaptivateIQ — 4 operation(s) for employees.
  name: CaptivateIQ Employees API
  phrasing_intents:
  - id: employee_visibilities_create
    intent: Grant a user visibility into an employee
    question: How do I let a manager see an employee in the hierarchy?
  - id: employee_visibilities_list
    intent: List who can see which employees
    question: Which employees can a given user see in the hierarchy?
  - id: employee_visibilities_destroy
    intent: Revoke an employee visibility
    question: How do I stop a manager from seeing an employee?
  - id: employee_visibilities_retrieve
    intent: Get one employee visibility
    question: What start and end dates does a specific employee visibility have?
  - id: employee_visibilities_update
    intent: Change an employee visibility
    question: Can I extend the end date of an employee visibility?
  - id: employees_create
    intent: Add an employee
    question: How do I add a new employee and link them to an existing user?
  - id: employees_list
    intent: List employees
    question: How do I find an employee by first or last name?
  - id: employees_destroy
    intent: Delete an employee record
    question: How do I remove an employee from my company's record?
  phrasing_ops: 10
  slug: captivateiq-employees-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Hierarchies API from CaptivateIQ — 6 operation(s) for hierarchies.
  name: CaptivateIQ Hierarchies API
  phrasing_intents:
  - id: hierarchy_groups_list
    intent: List hierarchy groups
    question: Which hierarchy groups exist in our organization?
  - id: hierarchy_groups_hierarchies_create
    intent: Add a managing-reporting hierarchy
    question: How do I add a single managing employee to a hierarchy group?
  - id: hierarchy_groups_hierarchies_list
    intent: List hierarchies in a group
    question: What hierarchies are defined in a given hierarchy group?
  - id: hierarchy_groups_hierarchies_batch_create
    intent: Batch create, update and delete hierarchies
    question: Can I create, update and delete several hierarchies in one request?
  - id: hierarchy_groups_hierarchies_import_create
    intent: Import hierarchies from a CSV file
    question: How do I bulk import a hierarchy chart from a CSV?
  - id: hierarchy_groups_hierarchies_destroy
    intent: Delete a hierarchy from its group
    question: Can I remove a hierarchy from its group without deleting the group?
  - id: hierarchy_groups_hierarchies_retrieve
    intent: Get a hierarchy
    question: Who manages a specific employee in a hierarchy group?
  - id: hierarchy_groups_hierarchies_update
    intent: Update a hierarchy
    question: How do I change who manages an employee in a hierarchy?
  phrasing_ops: 9
  slug: captivateiq-hierarchies-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Jobs API from CaptivateIQ — 4 operation(s) for jobs.
  name: CaptivateIQ Jobs API
  phrasing_intents:
  - id: job_aggregations_list
    intent: List job aggregations
    question: Which job aggregations ran in the last 30 days?
  - id: job_aggregations_retrieve
    intent: Get a job aggregation
    question: What happened in a specific job aggregation?
  - id: jobs_list
    intent: List jobs
    question: What jobs have been run on my account?
  - id: jobs_retrieve
    intent: Get a compensation job
    question: What does a given job in my comp plan contain?
  phrasing_ops: 4
  slug: captivateiq-jobs-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Metadata API from CaptivateIQ — 1 operation(s) for metadata.
  name: CaptivateIQ Metadata API
  phrasing_intents:
  - id: me_organizations_list
    intent: List my organizations
    question: Which organizations can I access?
  phrasing_ops: 1
  slug: captivateiq-metadata-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Payouts API from CaptivateIQ — 8 operation(s) for payouts.
  name: CaptivateIQ Payouts API
  phrasing_intents:
  - id: payouts_adjustments_export_create
    intent: Export payout adjustments
    question: How do I export the payout adjustments for a set of payout dates?
  - id: payouts_employee_assumptions_export_create
    intent: Export employee assumptions for payouts
    question: How do I export the employee assumptions behind a payout snapshot?
  - id: payouts_payout_dates_list
    intent: List payout snapshot dates
    question: Which dates have payout snapshots been run?
  - id: payouts_payout_summaries_export_create
    intent: Export payout summaries
    question: How do I export the payout summaries for a payout date?
  - id: payouts_period_groups_list
    intent: List payout period groups
    question: Which payout periods exist for commission plans?
  - id: payouts_plans_list
    intent: List commission plans for payouts
    question: Which commission plans have payout snapshots?
  - id: payouts_worksheets_list
    intent: List worksheets in a payout snapshot
    question: What worksheets make up a payout snapshot?
  - id: payouts_worksheets_export_create
    intent: Export a worksheet from a payout snapshot
    question: How do I export a specific worksheet from a payout snapshot?
  phrasing_ops: 8
  slug: captivateiq-payouts-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Report Models API from CaptivateIQ — 5 operation(s) for report models.
  name: CaptivateIQ Report Models API
  phrasing_intents:
  - id: report_models_list
    intent: List report models
    question: Which report models exist in CaptivateIQ?
  - id: report_models_export_worksheet_create
    intent: Export a report model's worksheet
    question: How do I export the output worksheet for a report model?
  - id: report_models_exports_list
    intent: List report model exports
    question: What report model exports have been run?
  - id: report_models_retrieve
    intent: Get a report model
    question: How do I look up one report model by ID?
  - id: report_models_records_export_create
    intent: Export a report model's worksheet records
    question: How do I export the individual records behind a report model worksheet?
  phrasing_ops: 5
  slug: captivateiq-report-models-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Transformation Worksheets API from CaptivateIQ — 3 operation(s) for transformation worksheets.
  name: CaptivateIQ Transformation Worksheets API
  phrasing_intents:
  - id: transformation_worksheets_list
    intent: List transformation worksheets
    question: Which transformation worksheets exist for my plans?
  - id: transformation_worksheets_retrieve
    intent: Get a transformation worksheet
    question: How do I view the records and settings of one transformation worksheet?
  - id: transformation_worksheets_records_export_create
    intent: Export records from a transformation worksheet
    question: Can I download the records of a transformation worksheet as a file?
  phrasing_ops: 3
  slug: captivateiq-transformation-worksheets-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Uploads API from CaptivateIQ — 3 operation(s) for uploads.
  name: CaptivateIQ Uploads API
  phrasing_intents:
  - id: uploads_list
    intent: List data file uploads
    question: Which data files have been uploaded to CaptivateIQ?
  - id: uploads_retrieve
    intent: Get a data file upload
    question: What is the status of a specific data file upload?
  - id: uploads_process_create
    intent: Process a data file upload
    question: How do I kick off processing for an uploaded data file?
  phrasing_ops: 3
  slug: captivateiq-uploads-api
- baseURL: https://api.captivateiq.com/ciq/v1/
  baseurl_source: declared
  description: The Users API from CaptivateIQ — 2 operation(s) for users.
  name: CaptivateIQ Users API
  phrasing_intents:
  - id: users_create
    intent: Create a user
    question: How do I add a new sales rep to CaptivateIQ?
  - id: users_list
    intent: List users
    question: How do I find the sales reps in my organization?
  - id: users_destroy
    intent: Delete a user
    question: How do I remove a user who left the company?
  - id: users_retrieve
    intent: Get a user
    question: How do I look up one user by ID?
  - id: users_update
    intent: Update a user
    question: How do I deactivate a user?
  phrasing_ops: 5
  slug: captivateiq-users-api
artifact_total: 44
collections:
- collection_type: open
  name: CaptivateIQ Attribute Worksheets API
  slug: open-captivateiq-attribute-worksheets-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Audit Logs API
  slug: open-captivateiq-audit-logs-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Commission Plans API
  slug: open-captivateiq-commission-plans-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Dashboards API
  slug: open-captivateiq-dashboards-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Data Workbooks API
  slug: open-captivateiq-data-workbooks-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Data Worksheets API
  slug: open-captivateiq-data-worksheets-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Employee Assumptions API
  slug: open-captivateiq-employee-assumptions-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Employees API
  slug: open-captivateiq-employees-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Hierarchies API
  slug: open-captivateiq-hierarchies-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Jobs API
  slug: open-captivateiq-jobs-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Metadata API
  slug: open-captivateiq-metadata-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Payouts API
  slug: open-captivateiq-payouts-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Report Models API
  slug: open-captivateiq-report-models-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Transformation Worksheets API
  slug: open-captivateiq-transformation-worksheets-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Uploads API
  slug: open-captivateiq-uploads-api
- collection_type: open
  name: CaptivateIQ Attribute Worksheets Users API
  slug: open-captivateiq-users-api
common:
- group: other
  href: https://artifacts.apis.io/captivateiq/capabilities/captivateiq-capability-edges.yml
  title: CaptivateIQ Business Capability Map
  type: CapabilityMap
  url: capabilities/captivateiq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/captivateiq/mcp/captivateiq-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/captivateiq-mcp.yml
- group: other
  href: https://artifacts.apis.io/captivateiq/overlays/captivateiq-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/captivateiq-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.captivateiq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.captivateiq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.captivateiq.com/docs/getting-started-with-captivateiq
- group: docs
  title: ''
  type: APIReference
  url: https://developers.captivateiq.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.captivateiq.com/docs/getting-started-with-captivateiq
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.captivateiq.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.captivateiq.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.captivateiq.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.captivateiq.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.captivateiq.com/page/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: mailto:support@captivateiq.com
- group: start
  title: ''
  type: Login
  url: https://app.captivateiq.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/captivateiq
- group: operate
  title: ''
  type: StatusPage
  url: https://status.captivateiq.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.captivateiq.com/security-policy
- group: auth
  title: ''
  type: Security
  url: https://www.captivateiq.com/security-policy
- group: agent
  href: https://artifacts.apis.io/captivateiq/llms/captivateiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/captivateiq-llms.txt
- group: build
  href: https://artifacts.apis.io/captivateiq/packages/captivateiq-packages.yml
  title: ''
  type: Packages
  url: packages/captivateiq-packages.yml
- group: agent
  href: https://artifacts.apis.io/captivateiq/well-known/captivateiq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/captivateiq-well-known.yml
- group: design
  href: https://artifacts.apis.io/captivateiq/lifecycle/captivateiq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/captivateiq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/captivateiq/conformance/captivateiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/captivateiq-conformance.yml
- group: auth
  href: https://artifacts.apis.io/captivateiq/security/captivateiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/captivateiq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/captivateiq/security/captivateiq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/captivateiq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/captivateiq/security/captivateiq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/captivateiq-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/captivateiq/changelog/captivateiq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/captivateiq-changelog.yml
- group: operate
  href: https://artifacts.apis.io/captivateiq/rate-limits/captivateiq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/captivateiq-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/captivateiq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/captivateiq/authentication/captivateiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/captivateiq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/captivateiq/scopes/captivateiq-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/captivateiq-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/captivateiq/plans/captivateiq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/captivateiq-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/captivateiq/mcp/captivateiq-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/captivateiq-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/captivateiq/terms/captivateiq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/captivateiq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/captivateiq/privacy/captivateiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/captivateiq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/captivateiq/compliance/captivateiq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/captivateiq-compliance.yml
- group: other
  href: https://artifacts.apis.io/captivateiq/eligibility/captivateiq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/captivateiq-eligibility.yml
created: '2026-07-17'
description: CaptivateIQ is a sales performance and commission management platform that automates the calculation, administration, and reporting of sales commissions and incentive compensation. Its ICM (Incentive Compensation Management) and SPM (Sales Performance Management) products let revenue, finance, and sales-ops teams design complex commission plans, model quotas and territories, and pay reps accurately and on time. CaptivateIQ exposes a public REST API (ciq/v1) for managing employees, users, hierarchies, data workbooks and worksheets, employee assumptions, commission plans, period groups, payouts, report models, transformation worksheets, uploads, dashboards, and audit logs. The API uses token-based authentication (Authorization header with a "Token" prefix), limit/offset pagination, and per-tier rate limiting, and is documented on a public developer portal with guides, recipes, a changelog, and an llms.txt index. CaptivateIQ also serves a live remote MCP endpoint on its developer-docs
  host and an RFC 8414 OAuth authorization-server metadata document on its app host, and publicly announced a customer-facing CaptivateIQ MCP Server (limited beta, May 2026) for connecting live compensation and planning data to AI tools.
finops:
- has_sources: true
  method: derived
  name: CaptivateIQ Finops
  primary_unit: ''
  service_category: ''
  slug: captivateiq-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/captivateiq.png
layout: provider
modified: '2026-08-13'
name: CaptivateIQ
nav: Providers
network: true
overview: 'CaptivateIQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Attribute Worksheets API, Audit Logs API, Commission Plans API, and 13 more. Tagged areas include Company, Cloud Saas, Sales Commissions, Incentive Compensation Management, and Sales Performance Management.


  The CaptivateIQ catalog on APIs.io includes 1 Spectral governance ruleset.


  CaptivateIQ''s developer surface includes documentation, API reference, getting-started guide, changelog, engineering blog, pricing, support, and 31 more developer resources.'
plans:
- name: CaptivateIQ Plans Pricing
  plan_count: 1
  slug: captivateiq-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: CaptivateIQ Rate Limits
  slug: captivateiq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: CaptivateIQ API Rules
  rule_count: 57
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 10
  slug: captivateiq-rules
scopes:
- name: CaptivateIQ Scopes
  scope_count: 1
  slug: captivateiq-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.62
  coverage:
    artifact_dirs: 37
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 57.5
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 61.9
  previous_composite: 63.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: sox
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/captivateiq/captivateiq-2026-07-25T204452.png
security:
- kind: authentication
  name: CaptivateIQ Authentication
  slug: captivateiq-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: CaptivateIQ Domain Security
  slug: captivateiq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CaptivateIQ Vulnerability Disclosure
  slug: captivateiq-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: CaptivateIQ Trust Center
  slug: captivateiq-trust-center
  summary_line: ISO 27001, SOC 1, SOC 2, SOX, GDPR
skill_count: 3
skills:
- name: Bulk import data worksheet records
  slug: captivateiq-bulk-import-data-records
  url: https://artifacts.apis.io/captivateiq/skills/captivateiq-bulk-import-data-records.md
- name: Export a payout summary for a period
  slug: captivateiq-export-payout-summary
  url: https://artifacts.apis.io/captivateiq/skills/captivateiq-export-payout-summary.md
- name: Onboard an employee into CaptivateIQ
  slug: captivateiq-onboard-employee
  url: https://artifacts.apis.io/captivateiq/skills/captivateiq-onboard-employee.md
slug: captivateiq
tags:
- Company
- Cloud Saas
- Sales Commissions
- Incentive Compensation Management
- Sales Performance Management
- Revenue Operations
- Finance
- Payouts
- Commission Plans
- Sales Compensation
website: https://www.captivateiq.com/
---
