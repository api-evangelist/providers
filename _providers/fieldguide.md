---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Fieldguide Agentic Access
  operation_count: 56
  slug: fieldguide-agentic-access
  summary_line: 56 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: Endpoints used to interact with Fieldguide Comments
  name: Fieldguide Comments API
  phrasing_intents:
  - id: list_comments_by_request_v1
    intent: List comments on a request
    question: What comments have been left on a request?
  - id: create_request_comment_v1
    intent: Comment on a request
    question: How do I comment on a Fieldguide request?
  - id: get_comment_v1
    intent: Get a comment
    question: What does a specific comment say?
  - id: create_request_comments_v1
    intent: Comment on several requests at once
    question: Can I post the same comment on many requests in one call?
  - id: get_comment_context_v1
    intent: Get a comment's context
    question: What context surrounds a comment?
  phrasing_ops: 5
  slug: fieldguide-comments-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: Endpoints used to interact with Fieldguide Companies
  name: Fieldguide Companies API
  phrasing_intents:
  - id: list_companies_v1
    intent: List companies
    question: Which companies exist in Fieldguide?
  - id: create_company_v1
    intent: Create a company
    question: How do I create a new company?
  - id: get_company_v1
    intent: Fetch a company
    question: What are the details of one company?
  - id: update_company_v1
    intent: Update a company
    question: How do I rename a company?
  - id: list_engagements_by_company_v1
    intent: List a company's engagements
    question: Which engagements belong to a company?
  - id: list_company_users_v1
    intent: List a company's users
    question: Who are the users in a company?
  phrasing_ops: 6
  slug: fieldguide-companies-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: Endpoints used to interact with Fieldguide Controls
  name: Fieldguide Controls API
  phrasing_intents:
  - id: list_controls_by_request_v1
    intent: List controls on a request
    question: Which controls are attached to a Fieldguide request?
  phrasing_ops: 1
  slug: fieldguide-controls-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: Endpoints used to interact with Fieldguide Engagements
  name: Fieldguide Engagements API
  phrasing_intents:
  - id: list_engagements_by_company_v1
    intent: List engagements for a company
    question: Which engagements are open for a particular client company?
  - id: list_engagements_v1
    intent: List engagements across the firm
    question: What engagements exist across the whole firm?
  - id: get_engagement_v1
    intent: Fetch an engagement
    question: What are the details of one engagement?
  - id: update_engagement_v1
    intent: Update an engagement
    question: How do I change the status of an engagement?
  - id: create_engagement_from_template_v1
    intent: Create an engagement from a template
    question: How do I spin up a new engagement from an existing template?
  - id: export_engagement_v1
    intent: Export an engagement binder
    question: How do I generate a binder zip for an engagement?
  - id: get_engagement_export_v1
    intent: Download an exported engagement binder
    question: Where do I download the binder zip once the export job finishes?
  - id: list_engagement_users_v1
    intent: List the team on an engagement
    question: Who are the team members on an engagement?
  phrasing_ops: 18
  slug: fieldguide-engagements-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: Endpoints used to interact with Fieldguide Files
  name: Fieldguide Files API
  phrasing_intents:
  - id: delete_file_v1
    intent: Delete a file by UUID
    question: How do I delete a file when I know its UUID?
  - id: get_file_v1
    intent: Get a file by UUID
    question: How do I look up a file's details when I only have its UUID?
  - id: get_file_context_v1
    intent: Get context for a file
    question: What context is available for a specific file?
  - id: list_engagement_folders_v1
    intent: List folders in an engagement
    question: Which folders are in a given engagement?
  - id: get_engagement_folder_v1
    intent: Get a folder in an engagement
    question: How do I fetch one folder from an engagement by its UUID?
  - id: get_engagement_file_v1
    intent: Get a file in an engagement
    question: How do I fetch a file that belongs to a specific engagement?
  - id: list_engagement_files_v1
    intent: List files in an engagement
    question: Which files are in a given engagement?
  - id: upload_engagement_file_v1
    intent: Upload a file to an engagement
    question: How do I upload a file into an engagement?
  phrasing_ops: 10
  slug: fieldguide-files-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: Endpoints used to interact with Fieldguide Insights
  name: Fieldguide Insights API
  phrasing_intents:
  - id: get_time_tracking_export_v1
    intent: Download a generated time tracking report
    question: How do I download a time tracking report that was already generated?
  - id: export_time_tracking_report_v1
    intent: Export a time tracking report
    question: How do I export a time tracking report for a date range?
  phrasing_ops: 2
  slug: fieldguide-insights-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: Endpoints used to interact with long-running processes (Jobs) in the Fieldguide API
  name: Fieldguide Jobs API
  phrasing_intents:
  - id: get_job_v1
    intent: Check the status of an asynchronous job
    question: Has my long-running Fieldguide job finished yet?
  phrasing_ops: 1
  slug: fieldguide-jobs-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: Endpoints used to interact with Fieldguide Milestones
  name: Fieldguide Milestones API
  phrasing_intents:
  - id: get_milestone_v1
    intent: Get a milestone
    question: What are the details of one milestone?
  - id: list_milestones_by_engagement_v1
    intent: List milestones on an engagement
    question: Which milestones belong to an engagement?
  phrasing_ops: 2
  slug: fieldguide-milestones-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: Endpoints used to interact with Fieldguide Requests
  name: Fieldguide Requests API
  phrasing_intents:
  - id: list_controls_by_request_v1
    intent: List controls on a request
    question: Which controls are attached to a particular request?
  - id: list_requests_by_engagement_v1
    intent: List requests on an engagement
    question: What requests belong to an engagement?
  - id: list_requests_by_sheet_row_v1
    intent: List requests on a sheet row
    question: Which requests are attached to a sheet row?
  - id: get_request_v1
    intent: Fetch a request
    question: How do I look up one request by its ID?
  - id: update_request_v1
    intent: Change a request's status
    question: How do I mark a request as done or closed?
  - id: list_sheet_rows_by_request_v1
    intent: List sheet rows of a form request
    question: What data rows were returned for a completed form request?
  - id: list_request_files_v1
    intent: List files on a request
    question: What files have been uploaded to a request?
  - id: upload_request_file_v1
    intent: Upload a file to a request
    question: How do I attach a document to a request?
  phrasing_ops: 11
  slug: fieldguide-requests-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: Endpoints used to interact with Fieldguide Sheet Columns
  name: Fieldguide Sheet Columns API
  phrasing_intents:
  - id: list_sheet_columns_v1
    intent: List the columns of a sheet
    question: What columns are in a Fieldguide sheet?
  phrasing_ops: 1
  slug: fieldguide-sheet-columns-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: Endpoints used to interact with Fieldguide Sheet Rows
  name: Fieldguide Sheet Rows API
  phrasing_intents:
  - id: list_requests_by_sheet_row_v1
    intent: List requests attached to a sheet row
    question: Which requests are attached to a particular sheet row?
  - id: list_sheet_rows_by_request_v1
    intent: List sheet rows that belong to a request
    question: What sheet rows are attached to a given request?
  - id: list_sheet_rows_by_sheet_v1
    intent: List rows of a sheet
    question: How do I list all the rows in a sheet?
  - id: list_sheet_row_cells_v1
    intent: Get the cells of a sheet row
    question: What values are in the cells of a sheet row?
  - id: update_sheet_row_cells_v1
    intent: Update the cells of a sheet row
    question: How do I edit the values in a sheet row?
  phrasing_ops: 5
  slug: fieldguide-sheet-rows-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: Endpoints used to interact with Fieldguide Sheets
  name: Fieldguide Sheets API
  phrasing_intents:
  - id: list_sheets_by_engagement_v1
    intent: List sheets in an engagement
    question: What sheets are attached to an engagement?
  - id: export_sheet_v1
    intent: Export a sheet
    question: How do I export a sheet as a file?
  - id: list_sheet_rows_by_sheet_v1
    intent: List rows in a sheet
    question: What rows are in a sheet?
  phrasing_ops: 3
  slug: fieldguide-sheets-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: Endpoints used to interact with Fieldguide Users
  name: Fieldguide Users API
  phrasing_intents:
  - id: list_engagement_users_v1
    intent: List the team on an engagement
    question: Who is on a particular engagement team?
  - id: add_engagement_users_v1
    intent: Add users to an engagement team
    question: How do I add new people to an engagement team?
  - id: remove_engagement_users_v1
    intent: Remove users from an engagement team
    question: How do I take people off an engagement team?
  - id: list_users_v1
    intent: List users in the platform
    question: Which users exist in the Fieldguide platform?
  - id: get_current_user_v1
    intent: Get the signed-in user
    question: Who am I logged in as?
  - id: get_user_v1
    intent: Get a user by UUID
    question: How do I look up one user's profile?
  - id: list_company_users_v1
    intent: List users in a company
    question: Who works at a particular company?
  phrasing_ops: 7
  slug: fieldguide-users-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: Endpoints used to interact with Fieldguide Webhooks
  name: Fieldguide Webhooks API
  phrasing_intents:
  - id: list_webhooks_v1
    intent: List my webhook subscriptions
    question: Which webhooks have I subscribed to?
  - id: create_webhook_v1
    intent: Subscribe a URL to webhooks
    question: How do I get Fieldguide to send notifications to my server?
  - id: delete_webhook_v1
    intent: Delete a webhook subscription
    question: How do I stop a webhook from firing?
  - id: update_webhook_v1
    intent: Change a webhook's description or scopes
    question: How do I rename a webhook that listens for company updates?
  phrasing_ops: 4
  slug: fieldguide-webhooks-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Scopes API from Fieldguide — 1 operation(s) for scopes.
  name: Fieldguide Scopes API
  phrasing_intents:
  - id: list_scopes_v1
    intent: List API scopes
    question: Which API scopes are available for Fieldguide?
  phrasing_ops: 1
  slug: fieldguide-scopes-api
- baseURL: https://api.fieldguide.io
  baseurl_source: declared
  description: The Token API from Fieldguide — 1 operation(s) for token.
  name: Fieldguide Token API
  phrasing_intents:
  - id: get_current_token_v1
    intent: Get metadata about the current token
    question: Which user and scopes does my current token have?
  phrasing_ops: 1
  slug: fieldguide-token-api
artifact_total: 43
asyncapis:
- description: ''
  name: Fieldguide Webhooks
  slug: fieldguide-webhooks
collections:
- collection_type: open
  name: Fieldguide api API
  slug: open-fieldguide-api-api
- collection_type: open
  name: Fieldguide api comments API
  slug: open-fieldguide-comments-api
- collection_type: open
  name: Fieldguide api companies API
  slug: open-fieldguide-companies-api
- collection_type: open
  name: Fieldguide api controls API
  slug: open-fieldguide-controls-api
- collection_type: open
  name: Fieldguide api engagements API
  slug: open-fieldguide-engagements-api
- collection_type: open
  name: Fieldguide api files API
  slug: open-fieldguide-files-api
- collection_type: open
  name: Fieldguide api insights API
  slug: open-fieldguide-insights-api
- collection_type: open
  name: Fieldguide api jobs API
  slug: open-fieldguide-jobs-api
- collection_type: open
  name: Fieldguide api milestones API
  slug: open-fieldguide-milestones-api
- collection_type: open
  name: Fieldguide api requests API
  slug: open-fieldguide-requests-api
- collection_type: open
  name: Fieldguide api sheet-columns API
  slug: open-fieldguide-sheet-columns-api
- collection_type: open
  name: Fieldguide api sheet-rows API
  slug: open-fieldguide-sheet-rows-api
- collection_type: open
  name: Fieldguide api sheets API
  slug: open-fieldguide-sheets-api
- collection_type: open
  name: Fieldguide api users API
  slug: open-fieldguide-users-api
- collection_type: open
  name: Fieldguide api webhooks API
  slug: open-fieldguide-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/fieldguide/plans/fieldguide-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fieldguide-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/fieldguide/capabilities/fieldguide-capability-edges.yml
  title: Fieldguide Business Capability Map
  type: CapabilityMap
  url: capabilities/fieldguide-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/fieldguide/security/fieldguide-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fieldguide-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fieldguide/security/fieldguide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fieldguide-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fieldguide/agentic-access/fieldguide-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fieldguide-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fieldguide/authentication/fieldguide-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fieldguide-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.fieldguide.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fieldguide.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://fieldguide.notion.site/Fieldguide-API-Documentation-650f03765dc0402c96ccb750ecd70eda
- group: docs
  title: ''
  type: APIReference
  url: https://api.fieldguide.io/api
- group: company
  title: ''
  type: Blog
  url: https://www.fieldguide.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.fieldguide.io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fieldguide.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fieldguide.io/demo
- group: start
  title: ''
  type: SignUp
  url: https://app.fieldguide.io
- group: start
  title: ''
  type: Login
  url: https://app.fieldguide.io
- group: operate
  title: ''
  type: Support
  url: mailto:support@fieldguide.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fieldguide.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fieldguide.io/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.fieldguide.io/trust
- group: auth
  href: https://artifacts.apis.io/fieldguide/scopes/fieldguide-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fieldguide-scopes.yml
- group: design
  href: https://artifacts.apis.io/fieldguide/conventions/fieldguide-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fieldguide-conventions.yml
- group: design
  href: https://artifacts.apis.io/fieldguide/errors/fieldguide-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fieldguide-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fieldguide/lifecycle/fieldguide-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fieldguide-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/fieldguide/mcp/fieldguide-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fieldguide-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fieldguide/llms/fieldguide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fieldguide-llms.txt
- group: other
  href: https://artifacts.apis.io/fieldguide/overlays/fieldguide-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fieldguide-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/fieldguide/conformance/fieldguide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fieldguide-conformance.yml
- group: design
  href: https://artifacts.apis.io/fieldguide/asyncapi/fieldguide-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fieldguide-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/fieldguide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fieldguide/data-model/fieldguide-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fieldguide-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/fieldguide/terms/fieldguide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fieldguide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fieldguide/privacy/fieldguide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fieldguide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fieldguide/compliance/fieldguide-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fieldguide-compliance.yml
- group: other
  href: https://artifacts.apis.io/fieldguide/eligibility/fieldguide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fieldguide-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fieldguide/ai-preferences/fieldguide-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fieldguide-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fieldguide/data-license/fieldguide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fieldguide-data-license.yml
created: '2026-07-17'
description: Fieldguide is an AI-native platform for audit and advisory firms, providing professional-grade "Field Agents" that plan, execute, and document engagement work end-to-end across financial audit, SOC audits, IT audit, risk advisory, tax, cybersecurity, and regulatory compliance engagements. The platform pairs engagement management, document management, insights and analytics, and a client hub with an open REST API (api.fieldguide.io) that exposes companies, engagements, requests, sheets, files, comments, milestones, users, insights, and webhook subscriptions. Fieldguide is used by half of the top 100 firms, is SOC 2 Type 2 and ISO/IEC 42001 certified, and is backed by 8VC and Bessemer Venture Partners.
finops:
- has_sources: true
  method: derived
  name: Fieldguide Finops
  primary_unit: ''
  service_category: ''
  slug: fieldguide-finops
  template: true
image: https://app.fieldguide.io/img/logo192.png
layout: provider
modified: '2026-09-16'
name: Fieldguide
nav: Providers
network: true
overview: 'Fieldguide publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Comments API, Companies API, Controls API, and 13 more. Tagged areas include Company, Audit, Advisory, Accounting, and Compliance.


  The Fieldguide catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fieldguide''s developer surface includes authentication, documentation, API reference, engineering blog, changelog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Fieldguide Plans Pricing
  plan_count: 0
  slug: fieldguide-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Fieldguide API Rules
  rule_count: 66
  severity_counts:
    error: 54
    hint: 0
    info: 6
    warn: 6
  slug: fieldguide-rules
scopes:
- name: Fieldguide Scopes
  scope_count: 21
  slug: fieldguide-scopes
  summary_line: 21 scopes
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.4
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 48.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fieldguide/fieldguide-2026-07-25T214434.png
security:
- kind: authentication
  name: Fieldguide Authentication
  slug: fieldguide-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fieldguide Domain Security
  slug: fieldguide-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Fieldguide Trust Center
  slug: fieldguide-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA
skill_count: 3
skills:
- name: Manage Fieldguide engagements
  slug: fieldguide-manage-engagements
  url: https://artifacts.apis.io/fieldguide/skills/fieldguide-manage-engagements.md
- name: Work Fieldguide requests and comments
  slug: fieldguide-requests-and-comments
  url: https://artifacts.apis.io/fieldguide/skills/fieldguide-requests-and-comments.md
- name: Subscribe to Fieldguide webhooks
  slug: fieldguide-webhooks
  url: https://artifacts.apis.io/fieldguide/skills/fieldguide-webhooks.md
slug: fieldguide
tags:
- Company
- Audit
- Advisory
- Accounting
- Compliance
- Risk Management
- Engagement Management
- Artificial Intelligence
- Agents
- Webhook
website: https://www.fieldguide.io
---
