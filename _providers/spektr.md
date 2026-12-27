---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Spektr Agentic Access
  operation_count: 35
  slug: spektr-agentic-access
  summary_line: 35 operations · 24 acting
api_count: 1
apis:
- baseURL: https://ingest.spektr.com
  baseurl_source: declared
  description: The Action API API from Spektr — 1 operation(s) for action api.
  name: Spektr Action API
  phrasing_intents:
  - id: ActionTicketController_createOnboarding_v1
    intent: Start a client onboarding session
    question: How do I start an onboarding session for a new client?
  phrasing_ops: 1
  slug: spektr-action-api-api
- baseURL: https://ingest.spektr.com
  baseurl_source: declared
  description: The Events API API from Spektr — 1 operation(s) for events api.
  name: Spektr Events API
  phrasing_intents:
  - id: EventsController_list_v1
    intent: List events
    question: What events have been processed in my workspace?
  - id: EventsController_import_v1
    intent: Import events
    question: How do I bulk import events into a workspace?
  phrasing_ops: 2
  slug: spektr-events-api-api
- baseURL: https://ingest.spektr.com
  baseurl_source: declared
  description: The Execution API API from Spektr — 3 operation(s) for execution api.
  name: Spektr Execution API
  phrasing_intents:
  - id: ExecutionController_triggerProcess_v1
    intent: Run a process on IDs (v1)
    question: How do I kick off a process for a batch of Spektr IDs using the v1 endpoint?
  - id: ExecutionController_executionV2_v2
    intent: Run a process on IDs or references (v2)
    question: Can I run a process on reference IDs instead of Spektr IDs with the v2 endpoint?
  - id: ExecutionController_executionV3_v3
    intent: Run a process on IDs or references (v3)
    question: What's the v3 way to run a process on reference IDs and send an email input?
  phrasing_ops: 3
  slug: spektr-execution-api-api
- baseURL: https://ingest.spektr.com
  baseurl_source: declared
  description: The Import API API from Spektr — 2 operation(s) for import api.
  name: Spektr Import API
  phrasing_intents:
  - id: DataImportController_create_v1
    intent: Create a dataset with a schema
    question: How do I create a dataset so I can import customer records into spektr?
  - id: DataImportController_update_v1
    intent: Import records into a dataset
    question: How do I upload customer records into a dataset?
  - id: DataImportController_delete_v1
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  phrasing_ops: 3
  slug: spektr-import-api-api
- baseURL: https://ingest.spektr.com
  baseurl_source: declared
  description: The Orchestration API API from Spektr — 6 operation(s) for orchestration api.
  name: Spektr Orchestration API
  phrasing_intents:
  - id: OrchestrationController_createOnboarding_v2
    intent: Start a client onboarding session
    question: How do I start a new onboarding session for a client?
  - id: OrchestrationController_get_v2
    intent: Get the current onboarding step
    question: What step is the client on in the onboarding flow?
  - id: OrchestrationController_submit_v2
    intent: Submit onboarding data (deprecated v2)
    question: How do I submit company search results to an onboarding session with the deprecated v2 endpoint?
  - id: OrchestrationController_goBack_v2
    intent: Go back one step in onboarding
    question: Can the client go back to the previous step in onboarding?
  - id: OrchestrationController_submitFiles_v2
    intent: Generate presigned URLs for files (deprecated v2)
    question: How do I get presigned URLs to upload files for an onboarding session with the deprecated v2 endpoint?
  - id: OrchestrationController_submitV3_v3
    intent: Submit onboarding form data with file names
    question: How do I submit form data for an onboarding session that includes file names?
  - id: OrchestrationController_confirmSubmission_v3
    intent: Confirm file uploads and resume onboarding
    question: How do I confirm that all files uploaded for onboarding are complete?
  phrasing_ops: 7
  slug: spektr-orchestration-api-api
- baseURL: https://ingest.spektr.com
  baseurl_source: declared
  description: The Records API API from Spektr — 9 operation(s) for records api.
  name: Spektr Records API
  phrasing_intents:
  - id: RecordController_listOpenLoops_v1
    intent: List pending process runs
    question: Which onboarding processes are still running for my customers?
  - id: RecordController_fetchRecord_v1
    intent: Fetch a customer record
    question: How do I look up a customer record by its spektr ID?
  - id: RecordController_updateRecord_v1
    intent: Update a customer record (v1)
    question: How do I update a customer record's fields with the v1 endpoint?
  - id: RecordController_updateRecordV2_v2
    intent: Update a customer record (v2)
    question: Can I update a customer record by reference ID instead of spektr ID?
  - id: RecordController_fetchRecordByReference_v1
    intent: Fetch a customer record by reference
    question: How do I find a customer record using my own reference?
  - id: RecordController_getClientRecordFormSubmits_v1
    intent: List a customer's form submits
    question: Which KYC forms has a customer submitted?
  - id: RecordController_fetchRecordsApi_v1
    intent: Fetch records in bulk via API
    question: Can I pull a batch of customer records directly into my app?
  - id: RecordController_fetchRecordsS3_v1
    intent: Download records in bulk from S3
    question: How do I download a large batch of customer records as files?
  phrasing_ops: 11
  slug: spektr-records-api-api
- baseURL: https://ingest.spektr.com
  baseurl_source: declared
  description: The Transaction Definitions API from Spektr — 2 operation(s) for transaction definitions.
  name: Spektr Transaction Definitions API
  phrasing_intents:
  - id: TransactionDefinitionController_create_v1
    intent: Create a transaction definition
    question: How do I define a new transaction type for monitoring?
  - id: TransactionDefinitionController_delete_v1
    intent: Delete a transaction definition
    question: How do I remove a transaction definition I no longer monitor?
  phrasing_ops: 2
  slug: spektr-transaction-definitions-api
- baseURL: https://ingest.spektr.com
  baseurl_source: declared
  description: The Transactions API from Spektr — 1 operation(s) for transactions.
  name: Spektr Transactions API
  phrasing_intents:
  - id: TransactionsController_ingestBatch_v1
    intent: Ingest a batch of transactions
    question: How do I import up to 1,000 transactions in one call?
  phrasing_ops: 1
  slug: spektr-transactions-api
- baseURL: https://ingest.spektr.com
  baseurl_source: declared
  description: The Workspace Fields API API from Spektr — 2 operation(s) for workspace fields api.
  name: Spektr Workspace Fields API
  phrasing_intents:
  - id: WorkspaceFieldsController_create_v1
    intent: Create a workspace field
    question: How do I add a new field to my workspace?
  - id: WorkspaceFieldsController_getAll_v1
    intent: List workspace fields
    question: What fields are defined in my workspace?
  - id: WorkspaceFieldsController_getById_v1
    intent: Get a workspace field
    question: How do I look up one workspace field by ID?
  - id: WorkspaceFieldsController_update_v1
    intent: Update a workspace field
    question: How do I change an existing workspace field?
  - id: WorkspaceFieldsController_delete_v1
    intent: Delete a workspace field
    question: How do I delete a workspace field?
  phrasing_ops: 5
  slug: spektr-workspace-fields-api-api
artifact_total: 26
asyncapis:
- description: ''
  name: Spektr Webhooks
  slug: spektr-webhooks
collections:
- collection_type: open
  name: Spektr Action API API
  slug: open-spektr-action-api-api
- collection_type: open
  name: Spektr Action API Events API API
  slug: open-spektr-events-api-api
- collection_type: open
  name: Spektr Action API Execution API API
  slug: open-spektr-execution-api-api
- collection_type: open
  name: Spektr Action API Import API API
  slug: open-spektr-import-api-api
- collection_type: open
  name: Spektr Action API Orchestration API API
  slug: open-spektr-orchestration-api-api
- collection_type: open
  name: Spektr Action API Records API API
  slug: open-spektr-records-api-api
- collection_type: open
  name: Spektr Action API Transaction Definitions API
  slug: open-spektr-transaction-definitions-api
- collection_type: open
  name: Spektr Action API Transactions API
  slug: open-spektr-transactions-api
- collection_type: open
  name: Spektr Action API Workspace Fields API API
  slug: open-spektr-workspace-fields-api-api
common:
- group: other
  href: https://artifacts.apis.io/spektr/capabilities/spektr-capability-edges.yml
  title: Spektr Business Capability Map
  type: CapabilityMap
  url: capabilities/spektr-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://spektr.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://spektr.readme.io/reference/welcome-to-spektr-api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://spektr.readme.io/reference/welcome-to-spektr-api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://spektr.readme.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.spektr.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.spektr.com/talk-to-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spektr.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spektr.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.spektr.com/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://spektr.statuspage.io
- group: operate
  href: https://artifacts.apis.io/spektr/lifecycle/spektr-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/spektr-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/spektr/changelog/spektr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spektr-changelog.yml
- group: auth
  href: https://artifacts.apis.io/spektr/authentication/spektr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spektr-authentication.yml
- group: design
  href: https://artifacts.apis.io/spektr/conventions/spektr-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spektr-conventions.yml
- group: design
  href: https://artifacts.apis.io/spektr/conventions/spektr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spektr-conventions.yml
- group: design
  href: https://artifacts.apis.io/spektr/errors/spektr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spektr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spektr/lifecycle/spektr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spektr-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/spektr/sandbox/spektr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/spektr-sandbox.yml
- group: design
  href: https://artifacts.apis.io/spektr/conformance/spektr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spektr-conformance.yml
- group: design
  href: https://artifacts.apis.io/spektr/data-model/spektr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spektr-data-model.yml
- group: design
  href: https://artifacts.apis.io/spektr/asyncapi/spektr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spektr-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/spektr/mcp/spektr-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/spektr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spektr/llms/spektr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spektr-llms.txt
- group: other
  href: https://artifacts.apis.io/spektr/overlays/spektr-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spektr-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/spektr/packages/spektr-packages.yml
  title: ''
  type: Packages
  url: packages/spektr-packages.yml
- group: build
  href: https://artifacts.apis.io/spektr/packages/spektr-packages.yml
  title: ''
  type: SDKs
  url: packages/spektr-packages.yml
- group: agent
  href: https://artifacts.apis.io/spektr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/spektr/agentic-access/spektr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spektr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spektr/security/spektr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spektr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spektr/security/spektr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spektr-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://spektr.com
- group: commercial
  href: https://artifacts.apis.io/spektr/terms/spektr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spektr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spektr/privacy/spektr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spektr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spektr/compliance/spektr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spektr-compliance.yml
- group: other
  href: https://artifacts.apis.io/spektr/eligibility/spektr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spektr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spektr/ai-preferences/spektr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spektr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spektr/data-license/spektr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spektr-data-license.yml
created: '2026-07-17'
description: Spektr is an AI-powered compliance automation platform for banks and fintechs, backed by Northzone and Seedcamp. It automates KYB and KYC onboarding, continuous customer monitoring, risk scoring, remediation, and transaction monitoring using configurable processes and a library of AI agents (KYB, document review, network/ownership discovery, address and license verification, source-of-funds, and false-positive reduction). The REST API (documented on ReadMe at spektr.readme.io, served from ingest.spektr.com) covers dataset and customer-record import, process execution and onboarding orchestration, event and transaction ingestion, workspace field definitions, and HMAC-signed webhooks. Authentication is via an x-api-key header, with idempotency-key support and Live/Sandbox/Test environments.
image: https://cdn.prod.website-files.com/687e48ff717957204d88189a/69de85d328817d3ae0691be5_spektr-com.png
layout: provider
modified: '2026-09-16'
name: Spektr
nav: Providers
network: true
overview: 'Spektr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Action API, Events API, Execution API, and 6 more. Tagged areas include Company, Compliance, RegTech, KYB, and KYC.


  The Spektr catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Spektr''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, authentication, and 31 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Spektr API Rules
  rule_count: 57
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 7
  slug: spektr-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 55.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.18
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 59.3
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/spektr/spektr-2026-08-17T082229.png
security:
- kind: authentication
  name: Spektr Authentication
  slug: spektr-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Spektr Domain Security
  slug: spektr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Spektr Trust Center
  slug: spektr-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 2
skills:
- name: Execute a process and monitor via webhooks
  slug: spektr-execute-and-monitor
  url: https://artifacts.apis.io/spektr/skills/spektr-execute-and-monitor.md
- name: Import a customer and start onboarding
  slug: spektr-import-and-onboard
  url: https://artifacts.apis.io/spektr/skills/spektr-import-and-onboard.md
slug: spektr
tags:
- Company
- Compliance
- RegTech
- KYB
- KYC
- Onboarding
- Transaction Monitoring
- Financial Services
- Artificial Intelligence
- Enterprise
website: https://spektr.com
---
