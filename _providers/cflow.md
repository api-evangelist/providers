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
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Cflow Agentic Access
  operation_count: 12
  slug: cflow-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- baseURL: https://us.cflowapps.com
  baseurl_source: declared
  description: Operations for managing workflow requests.
  name: Cflow Requests API
  phrasing_intents:
  - id: listRequests
    intent: List requests in a workflow
    question: What requests are waiting in a workflow?
  - id: createRequest
    intent: Submit a new request to a workflow
    question: How do I submit a new request to a workflow?
  - id: getRequest
    intent: Get a request's details and history
    question: What stage is a specific request in and what are its field values?
  - id: updateRequest
    intent: Update an existing request's fields
    question: Can I change the field values of a request that's already in progress?
  - id: deleteRequest
    intent: Delete a request from a workflow
    question: Can I delete a request from a workflow?
  - id: approveRequest
    intent: Approve a workflow request
    question: How do I approve a request at its current stage?
  - id: rejectRequest
    intent: Reject a workflow request
    question: How do I reject a request at its current stage?
  - id: createDraftRequest
    intent: Save a request as a draft
    question: Can I save a new request as a draft without submitting it?
  phrasing_ops: 8
  slug: cflow-requests-api
- baseURL: https://us.cflowapps.com
  baseurl_source: declared
  description: Operations for managing users and roles.
  name: Cflow Users API
  phrasing_intents:
  - id: listUsers
    intent: List users and their roles
    question: Which users exist in my Cflow account and what roles do they hold?
  - id: listRoles
    intent: List roles and their permissions
    question: What roles are defined in Cflow and what permissions do they grant?
  phrasing_ops: 2
  slug: cflow-users-api
- baseURL: https://us.cflowapps.com
  baseurl_source: declared
  description: Operations for managing workflows.
  name: Cflow Workflows API
  phrasing_intents:
  - id: getWorkflows
    intent: List workflows in the account
    question: Which workflows are available in my Cflow account?
  - id: getWorkflow
    intent: Get a workflow's stages and fields
    question: What stages and fields does a specific workflow have?
  phrasing_ops: 2
  slug: cflow-workflows-api
artifact_total: 68
collections:
- collection_type: postman
  name: Cflow Requests API
  slug: postman-cflow-requests-api
- collection_type: postman
  name: Cflow Requests Users API
  slug: postman-cflow-users-api
- collection_type: postman
  name: Cflow Requests Workflows API
  slug: postman-cflow-workflows-api
- collection_type: open
  name: Cflow Requests API
  slug: open-cflow-requests-api
- collection_type: open
  name: Cflow Requests Users API
  slug: open-cflow-users-api
- collection_type: open
  name: Cflow Requests Workflows API
  slug: open-cflow-workflows-api
- collection_type: open
  name: Cflow API
  slug: open-cflow
common:
- group: commercial
  href: https://artifacts.apis.io/cflow/plans/cflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cflow/rate-limits/cflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cflow/finops/cflow-finops.yml
  title: ''
  type: FinOps
  url: finops/cflow-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cflow/overview
- group: agent
  href: https://artifacts.apis.io/cflow/agentic-access/cflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cflow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cflow/security/cflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cflow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cflow/authentication/cflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cflow-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cflowapps
- group: company
  title: ''
  type: Website
  url: https://www.cflowapps.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.cflowapps.com/workflow/workflow-api/
- group: start
  title: ''
  type: Signup
  url: https://www.cflowapps.com/sign-up/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cflowapps.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.cflowapps.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.cflowapps.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cflowapps.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cflowapps.com/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://www.cflowapps.com/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://cflowapps.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cflow/terms/cflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cflow/privacy/cflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cflow/eligibility/cflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cflow-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cflow/data-license/cflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cflow-data-license.yml
created: '2025-01-08'
description: Cflow is a cloud-based workflow automation platform that helps organizations streamline and optimize business processes. It offers a drag-and-drop workflow builder, customizable forms, rule-based routing, approval flows, integrations with popular business applications, and real-time analytics. Cflow exposes a REST API allowing developers to list workflows, submit and manage requests, approve or reject tasks, and manage users and roles programmatically.
features:
- name: Drag-and-Drop Workflow Builder
- name: Custom Forms
- name: Conditional Rules
- name: Multi-Level Approvals
- name: Role-Based Access Control
- name: Real-Time Analytics
- name: Dashboards
- name: Email Notifications
- name: Mobile Access
- name: Audit Trails
- name: REST API
- name: Webhooks
- name: Integrations
- name: No-Code
- name: Low-Code
- name: Parallel Approvals
- name: Sequential Approvals
- name: Escalations
- name: Reminders
- name: Reports
finops:
- has_sources: true
  method: derived
  name: Cflow Finops
  primary_unit: user
  service_category: ''
  slug: cflow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cflow.png
integrations:
- name: Zapier
- name: Microsoft Teams
- name: Slack
- name: Google Workspace
- name: Office 365
- name: Dropbox
- name: OneDrive
- name: SharePoint
- name: DocuSign
- name: Salesforce
- name: QuickBooks
- name: Webhooks
json_schemas:
- name: Cflow Request
  property_count: 8
  slug: request
- name: Cflow Role
  property_count: 3
  slug: role
- name: Cflow Stage
  property_count: 4
  slug: stage
- name: Cflow User
  property_count: 5
  slug: user
- name: Cflow Workflow
  property_count: 7
  slug: workflow
jsonld:
- class_count: 3
  name: Cflow Context
  property_count: 15
  slug: cflow-context
layout: provider
modified: '2026-05-19'
name: Cflow
nav: Providers
network: true
overview: 'Cflow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Requests API, Users API, and Workflows API. Tagged areas include Automation, Business Process Automation, Integration, No-Code, and Platform.


  The Cflow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cflow''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: Cflow Plans Pricing
  plan_count: 17
  slug: cflow-plans-pricing
- name: Cflow Price Estimates
  plan_count: 0
  slug: cflow-price-estimates
random_paper: 19
rate_limits:
- limit_count: 5
  name: Cflow Rate Limits
  slug: cflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cflow — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cflow-jsonschema-spectral-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.07
  coverage:
    artifact_dirs: 26
    catalog_earned: 75.3
    catalog_earned_first_party: 12.0
    catalog_gap: 39.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 9.8
    contract_quality: 70.6
    developer_ergonomics: 29.1
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cflow/cflow-2026-06-20T174158.png
security:
- kind: authentication
  name: Cflow Authentication
  slug: cflow-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Cflow Domain Security
  slug: cflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cflow
tags:
- Automation
- Business Process Automation
- Integration
- No-Code
- Platform
- Protocol
- Rules
- Workflows
use_cases:
- name: Purchase Request Approval
- name: Employee Onboarding
- name: Leave Requests
- name: Expense Approval
- name: Travel Requests
- name: Vendor Onboarding
- name: Invoice Approval
- name: Capital Expenditure Requests
- name: Document Approval
- name: Change Management
- name: Compliance Workflows
- name: Help Desk Ticketing
website: https://www.cflowapps.com
---
