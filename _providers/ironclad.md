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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 44.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: Ironclad Agentic Access
  operation_count: 98
  slug: ironclad-agentic-access
  summary_line: 98 operations · 53 acting
api_count: 3
apis:
- description: The Ironclad Clickwrap (formerly PactSafe) API delivers programmatic clickwrap and browsewrap acceptance tracking for online agreements — terms of service, privacy policies, EULAs, and checkout-flow a
  name: Ironclad Clickwrap API
  slug: ironclad-clickwrap-api
- baseURL: https://na1.ironcladapp.com/oauth
  baseurl_source: contract
  description: OAuth 2.0 authorization endpoints for token management and user authentication.
  name: Ironclad Authorization API
  phrasing_intents:
  - id: oauth-authorize
    intent: Start an OAuth authorization flow
    question: How do I get a user's consent to access their Ironclad data?
  - id: oauth-token
    intent: Exchange an authorization code for a token
    question: How do I get an access token after the user grants consent?
  phrasing_ops: 2
  slug: ironclad-authorization-api
- baseURL: https://na1.ironcladapp.com/public/api/v1
  baseurl_source: declared
  description: Documentation on Ironclad Entities.
  name: Ironclad Entities API
  phrasing_intents:
  - id: get-all-entity-relationship-types
    intent: List entity relationship types
    question: What relationship types can I attach to entities?
  - id: list-all-entities
    intent: List all entities
    question: How do I see every entity in the company?
  - id: create-an-entity
    intent: Create an entity
    question: How do I add a new entity?
  - id: retrieve-an-entity
    intent: Get an entity
    question: How do I view one entity and its data?
  - id: update-an-entity
    intent: Update an entity
    question: How do I rename an existing entity?
  - id: delete-an-entity
    intent: Delete an entity
    question: How do I delete an entity?
  phrasing_ops: 6
  slug: ironclad-entities-api
- baseURL: https://na1.ironcladapp.com/public/api/v1
  baseurl_source: declared
  description: Documentation on Ironclad Data Exports.
  name: Ironclad Exports API
  phrasing_intents:
  - id: export
    intent: Request a data export
    question: How do I export workflow activities or other record types from Ironclad?
  - id: export-job
    intent: Check a data export job
    question: Has my data export finished yet?
  - id: export-job-download
    intent: Download a data export file
    question: How do I download the file from a finished data export?
  phrasing_ops: 3
  slug: ironclad-exports-api
- baseURL: https://na1.ironcladapp.com/scim/v2
  baseurl_source: contract
  description: Documentation on SCIM Groups.
  name: Ironclad Groups API
  phrasing_intents:
  - id: retrieve-all-groups
    intent: List SCIM groups
    question: Which groups exist in Ironclad for SCIM provisioning?
  - id: create-a-group
    intent: Create a SCIM group
    question: How do I create a group for SCIM provisioning?
  - id: retrieve-a-group
    intent: Get a SCIM group
    question: What members are in a particular group?
  - id: update-group-membership
    intent: Add or remove members of a group
    question: How do I add a user to a group?
  - id: replace-a-group
    intent: Replace a SCIM group
    question: How do I overwrite a group's name and members?
  - id: delete-a-group
    intent: Delete a SCIM group
    question: How do I delete a group?
  phrasing_ops: 6
  slug: ironclad-groups-api
- baseURL: https://na1.ironcladapp.com/public/api/v1
  baseurl_source: declared
  description: Documentation on Ironclad Obligations.
  name: Ironclad Obligations API
  phrasing_intents:
  - id: list-all-obligations
    intent: List obligations
    question: What obligations exist in our company?
  - id: create-an-obligation
    intent: Create an obligation
    question: How do I add a new obligation to a contract?
  - id: retrieve-an-obligation
    intent: Get an obligation
    question: What is the name and type of a specific obligation?
  - id: update-an-obligation
    intent: Update an obligation
    question: How do I rename an existing obligation?
  phrasing_ops: 4
  slug: ironclad-obligations-api
- baseURL: https://na1.ironcladapp.com/public/api/v1
  baseurl_source: declared
  description: Documentation on Ironclad Records.
  name: Ironclad Records API
  phrasing_intents:
  - id: list-all-records
    intent: List all contract records
    question: Which contracts are in my Ironclad company?
  - id: create-a-record
    intent: Create a contract record
    question: How do I create a new contract record with metadata?
  - id: create-attachment-download-urls
    intent: Request signed URLs for record attachments
    question: How do I get download links for a batch of record attachments?
  - id: get-attachment-download-urls-status
    intent: Check a batch attachment download URL job
    question: Has my request for signed attachment URLs finished?
  - id: retrieve-import-predictions
    intent: Check smart import predictions
    question: What did the smart import predict for a record I uploaded?
  - id: create-a-smart-import-record
    intent: Upload a file for smart import
    question: How do I upload a contract file and have it imported with predictions?
  - id: create-a-smart-import-record-to-import
    intent: Upload a file to an existing import
    question: Can I add a file to an import that already exists?
  - id: retrieve-a-record
    intent: Get a contract record
    question: What metadata is on a specific contract record?
  phrasing_ops: 17
  slug: ironclad-records-api
- baseURL: https://na1.ironcladapp.com/oauth
  baseurl_source: contract
  description: Resource access endpoints for retrieving user information and token details.
  name: Ironclad Resources API
  phrasing_intents:
  - id: oauth-company-info
    intent: Get the company and entitlements for a token
    question: Which company does this access token belong to?
  - id: oauth-userinfo
    intent: Get the user behind a token
    question: Who is the user behind this access token?
  phrasing_ops: 2
  slug: ironclad-resources-api
- baseURL: https://na1.ironcladapp.com/scim/v2
  baseurl_source: contract
  description: Documentation on SCIM Schemas.
  name: Ironclad Schemas API
  phrasing_intents:
  - id: list-all-schemas
    intent: List all SCIM schemas
    question: Which SCIM schemas are available for provisioning users?
  - id: retrieve-a-schema
    intent: Get one SCIM schema
    question: How do I fetch a single SCIM schema by its id?
  phrasing_ops: 2
  slug: ironclad-schemas-api
- baseURL: https://na1.ironcladapp.com/public/api/v1
  baseurl_source: declared
  description: Documentation on Ironclad Search.
  name: Ironclad Search API
  phrasing_intents:
  - id: run-conversational-search
    intent: Ask a natural-language question over contracts
    question: Can I ask a plain-English question about my contracts and get an AI answer?
  phrasing_ops: 1
  slug: ironclad-search-api
- baseURL: https://na1.ironcladapp.com/scim/v2
  baseurl_source: contract
  description: Documentation on SCIM Users.
  name: Ironclad Users API
  phrasing_intents:
  - id: retrieve-all-users
    intent: List users via SCIM
    question: How do I sync all users from my identity provider into Ironclad?
  - id: create-a-user
    intent: Create a user via SCIM
    question: How do I provision a new user from my identity provider?
  - id: retrieve-a-user
    intent: Get a user via SCIM
    question: How do I look up one user's details from SCIM?
  - id: update-user-data
    intent: Update a user via SCIM
    question: How do I change a user's title or password with SCIM?
  - id: replace-a-user
    intent: Replace a user via SCIM
    question: How do I fully replace a user's profile in SCIM?
  - id: delete-a-user
    intent: Delete a user via SCIM
    question: How do I deprovision a user from Ironclad?
  phrasing_ops: 6
  slug: ironclad-users-api
- baseURL: https://na1.ironcladapp.com/public/api/v1
  baseurl_source: declared
  description: Documentation on Ironclad Webhooks.
  name: Ironclad Webhooks API
  phrasing_intents:
  - id: create-a-webhook
    intent: Create a webhook
    question: How do I send contract events to a target URL?
  - id: list-all-webhooks
    intent: List company webhooks
    question: Which webhooks are configured for my company?
  - id: retrieve-a-webhook
    intent: Get a webhook's details
    question: What events and target URL does a specific webhook use?
  - id: update-a-webhook
    intent: Update a webhook
    question: Can I change the target URL of an existing webhook?
  - id: delete-a-webhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  - id: retrieve-webhook-verification-key
    intent: Get the webhook verification key
    question: Where do I get the key to verify webhook signatures?
  phrasing_ops: 6
  slug: ironclad-webhooks-api
- baseURL: https://na1.ironcladapp.com/public/api/v1
  baseurl_source: declared
  description: Documentation on Ironclad Workflows.
  name: Ironclad Workflows API
  phrasing_intents:
  - id: launch-a-new-workflow
    intent: Launch a workflow synchronously
    question: How do I kick off a new workflow and wait for it to finish?
  - id: list-all-workflows
    intent: List workflows in the account
    question: Which workflows exist in my Ironclad account?
  - id: create-a-new-workflow-async
    intent: Launch a workflow asynchronously
    question: Can I start a workflow without waiting for it to finish?
  - id: retrieve-asynchronous-workflow-status
    intent: Check an async workflow launch job
    question: Has my asynchronous workflow launch finished yet?
  - id: retrieve-a-workflow
    intent: View a workflow's data
    question: What data is stored on a specific workflow?
  - id: list-all-workflow-approvals
    intent: List a workflow's approval groups
    question: Which approval groups are on a workflow?
  - id: approval-requests
    intent: List a workflow's approval requests
    question: Who requested each approval on a workflow?
  - id: update-workflow-approval
    intent: Approve or reject an approval on a workflow
    question: How do I approve a workflow as a specific approver?
  phrasing_ops: 43
  slug: ironclad-workflows-api
arazzos:
- description: Retrieve a workflow, then pull its turn history and comment thread for audit.
  name: Ironclad Audit a Workflow's Activity
  slug: ironclad-audit-workflow-activity
- description: Retrieve a workflow, add an explanatory comment, then cancel the workflow.
  name: Ironclad Cancel a Workflow with an Audit Comment
  slug: ironclad-cancel-workflow-with-comment
- description: Resolve the records schema, create a contract record, then read it back.
  name: Ironclad Create and Retrieve a Contract Record
  slug: ironclad-create-and-retrieve-record
- description: List workflow documents, reorder the signature packet, then re-check sign status.
  name: Ironclad Curate a Signature Packet
  slug: ironclad-curate-signature-packet
- description: List workflow launch schemas, then launch a workflow against a chosen template.
  name: Ironclad Discover a Template and Launch a Workflow
  slug: ironclad-discover-and-launch-from-schema
- description: Launch a contract workflow synchronously, then read back its data and documents.
  name: Ironclad Launch and Track a Workflow
  slug: ironclad-launch-and-track-workflow
- description: Launch a workflow async, poll the create job to completion, then retrieve the workflow.
  name: Ironclad Launch a Workflow Asynchronously and Poll
  slug: ironclad-launch-workflow-async-poll
- description: Retrieve a workflow, pause it with a comment, then resume it with a comment.
  name: Ironclad Pause and Resume a Workflow
  slug: ironclad-pause-and-resume-workflow
- description: Create a webhook, retrieve it to confirm, then list all webhooks.
  name: Ironclad Register and Verify a Webhook
  slug: ironclad-register-and-verify-webhook
- description: Inspect a workflow's approvals and approval requests, then approve the active role.
  name: Ironclad Review and Approve a Workflow
  slug: ironclad-review-and-approve-workflow
- description: Read sign status, schedule the signature request for a future time, then re-read the workflow.
  name: Ironclad Schedule a Signature Send
  slug: ironclad-schedule-signature-send
- description: Read sign-step status, send the signature request, then confirm the packet documents.
  name: Ironclad Send a Workflow for Signature
  slug: ironclad-send-workflow-for-signature
- description: Find an existing webhook by target URL, retrieve it, then update its events.
  name: Ironclad Update a Webhook Subscription
  slug: ironclad-update-webhook-subscription
- description: Find a contract record by a filter and update it if found, otherwise create it.
  name: Ironclad Upsert a Contract Record
  slug: ironclad-upsert-contract-record
artifact_total: 103
collections:
- collection_type: postman
  name: Ironclad OAuth 2.0 API
  slug: postman-ironclad-oauth-20-api
- collection_type: postman
  name: Ironclad Public API
  slug: postman-ironclad-public-api
- collection_type: postman
  name: Ironclad SCIM API
  slug: postman-ironclad-scim-api
- collection_type: open
  name: Ironclad OAuth 2.0 Authorization API
  slug: open-ironclad-authorization-api
- collection_type: open
  name: Ironclad OAuth 2.0 Authorization Entities API
  slug: open-ironclad-entities-api
- collection_type: open
  name: Ironclad OAuth 2.0 Authorization Exports API
  slug: open-ironclad-exports-api
- collection_type: open
  name: Ironclad OAuth 2.0 Authorization Groups API
  slug: open-ironclad-groups-api
- collection_type: open
  name: Ironclad OAuth 2.0 API
  slug: open-ironclad-oauth-20-api
- collection_type: open
  name: Ironclad OAuth 2.0 Authorization Obligations API
  slug: open-ironclad-obligations-api
- collection_type: open
  name: Ironclad Public API
  slug: open-ironclad-public-api
- collection_type: open
  name: Ironclad OAuth 2.0 Authorization Records API
  slug: open-ironclad-records-api
- collection_type: open
  name: Ironclad OAuth 2.0 Authorization Resources API
  slug: open-ironclad-resources-api
- collection_type: open
  name: Ironclad OAuth 2.0 Authorization Schemas API
  slug: open-ironclad-schemas-api
- collection_type: open
  name: Ironclad SCIM API
  slug: open-ironclad-scim-api
- collection_type: open
  name: Ironclad OAuth 2.0 Authorization Search API
  slug: open-ironclad-search-api
- collection_type: open
  name: Ironclad OAuth 2.0 Authorization Users API
  slug: open-ironclad-users-api
- collection_type: open
  name: Ironclad OAuth 2.0 Authorization Webhooks API
  slug: open-ironclad-webhooks-api
- collection_type: open
  name: Ironclad OAuth 2.0 Authorization Workflows API
  slug: open-ironclad-workflows-api
common:
- group: other
  href: https://artifacts.apis.io/ironclad/capabilities/ironclad-capability-edges.yml
  title: Ironclad Business Capability Map
  type: CapabilityMap
  url: capabilities/ironclad-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.ironcladapp.com/
- group: agent
  href: https://artifacts.apis.io/ironclad/agentic-access/ironclad-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ironclad-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ironclad/security/ironclad-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ironclad-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ironclad/security/ironclad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironclad-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ironclad/authentication/ironclad-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ironclad-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ironclad/scopes/ironclad-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ironclad-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ironclad/overview
- group: design
  href: https://artifacts.apis.io/ironclad/arazzo/ironclad-audit-workflow-activity.yml
  title: Ironclad Audit a Workflow's Activity
  type: Arazzo
  url: arazzo/ironclad-audit-workflow-activity.yml
- group: design
  href: https://artifacts.apis.io/ironclad/arazzo/ironclad-cancel-workflow-with-comment.yml
  title: Ironclad Cancel a Workflow with an Audit Comment
  type: Arazzo
  url: arazzo/ironclad-cancel-workflow-with-comment.yml
- group: design
  href: https://artifacts.apis.io/ironclad/arazzo/ironclad-create-and-retrieve-record.yml
  title: Ironclad Create and Retrieve a Contract Record
  type: Arazzo
  url: arazzo/ironclad-create-and-retrieve-record.yml
- group: design
  href: https://artifacts.apis.io/ironclad/arazzo/ironclad-curate-signature-packet.yml
  title: Ironclad Curate a Signature Packet
  type: Arazzo
  url: arazzo/ironclad-curate-signature-packet.yml
- group: design
  href: https://artifacts.apis.io/ironclad/arazzo/ironclad-discover-and-launch-from-schema.yml
  title: Ironclad Discover a Template and Launch a Workflow
  type: Arazzo
  url: arazzo/ironclad-discover-and-launch-from-schema.yml
- group: design
  href: https://artifacts.apis.io/ironclad/arazzo/ironclad-launch-and-track-workflow.yml
  title: Ironclad Launch and Track a Workflow
  type: Arazzo
  url: arazzo/ironclad-launch-and-track-workflow.yml
- group: design
  href: https://artifacts.apis.io/ironclad/arazzo/ironclad-launch-workflow-async-poll.yml
  title: Ironclad Launch a Workflow Asynchronously and Poll
  type: Arazzo
  url: arazzo/ironclad-launch-workflow-async-poll.yml
- group: design
  href: https://artifacts.apis.io/ironclad/arazzo/ironclad-pause-and-resume-workflow.yml
  title: Ironclad Pause and Resume a Workflow
  type: Arazzo
  url: arazzo/ironclad-pause-and-resume-workflow.yml
- group: design
  href: https://artifacts.apis.io/ironclad/arazzo/ironclad-register-and-verify-webhook.yml
  title: Ironclad Register and Verify a Webhook
  type: Arazzo
  url: arazzo/ironclad-register-and-verify-webhook.yml
- group: design
  href: https://artifacts.apis.io/ironclad/arazzo/ironclad-review-and-approve-workflow.yml
  title: Ironclad Review and Approve a Workflow
  type: Arazzo
  url: arazzo/ironclad-review-and-approve-workflow.yml
- group: design
  href: https://artifacts.apis.io/ironclad/arazzo/ironclad-schedule-signature-send.yml
  title: Ironclad Schedule a Signature Send
  type: Arazzo
  url: arazzo/ironclad-schedule-signature-send.yml
- group: design
  href: https://artifacts.apis.io/ironclad/arazzo/ironclad-send-workflow-for-signature.yml
  title: Ironclad Send a Workflow for Signature
  type: Arazzo
  url: arazzo/ironclad-send-workflow-for-signature.yml
- group: design
  href: https://artifacts.apis.io/ironclad/arazzo/ironclad-update-webhook-subscription.yml
  title: Ironclad Update a Webhook Subscription
  type: Arazzo
  url: arazzo/ironclad-update-webhook-subscription.yml
- group: design
  href: https://artifacts.apis.io/ironclad/arazzo/ironclad-upsert-contract-record.yml
  title: Ironclad Upsert a Contract Record
  type: Arazzo
  url: arazzo/ironclad-upsert-contract-record.yml
- group: start
  title: Ironclad Developer Portal
  type: Portal
  url: https://developer.ironcladapp.com/
- group: docs
  title: Public API Getting Started
  type: Documentation
  url: https://developer.ironcladapp.com/reference/getting-started-api
- group: docs
  title: Getting Started Guides
  type: Documentation
  url: https://developer.ironcladapp.com/docs/getting-started
- group: docs
  title: API Reference
  type: APIReference
  url: https://developer.ironcladapp.com/reference
- group: auth
  title: Authentication Overview
  type: Authentication
  url: https://developer.ironcladapp.com/reference/authentication-api
- group: operate
  title: CLM API Rate Limits
  type: RateLimits
  url: https://developer.ironcladapp.com/reference/clm-api-rate-limits
- group: operate
  title: Release Notes
  type: ChangeLog
  url: https://developer.ironcladapp.com/changelog/release-notes
- group: operate
  title: Ironclad Status
  type: StatusPage
  url: https://status.ironcladapp.com/
- group: build
  title: Ironclad on GitHub
  type: GitHubOrganization
  url: https://github.com/ironclad
- group: build
  title: Rivet (open-source visual AI programming environment, TypeScript)
  type: SDKs
  url: https://github.com/ironclad/rivet
- group: company
  title: Ironclad on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/ironclad-inc-
- group: commercial
  title: Ironclad Pricing
  type: Pricing
  url: https://ironcladapp.com/pricing
- group: commercial
  title: Master Subscription Agreement
  type: TermsOfService
  url: https://ironcladapp.com/master-subscription-agreement/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://ironcladapp.com/privacy/
- group: operate
  title: Ironclad Support
  type: Support
  url: https://support.ironcladapp.com/
- group: company
  title: Ironclad Journal
  type: Blog
  url: https://ironcladapp.com/journal/
- group: commercial
  href: https://artifacts.apis.io/ironclad/plans/ironclad-plans-pricing.yml
  title: Ironclad Plans (API Commons Plans 0.1)
  type: Plans
  url: plans/ironclad-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ironclad/rate-limits/ironclad-rate-limits.yml
  title: Ironclad Rate Limits (API Commons 0.1)
  type: RateLimits
  url: rate-limits/ironclad-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ironclad/finops/ironclad-finops.yml
  title: Ironclad FinOps (FOCUS-aligned)
  type: FinOps
  url: finops/ironclad-finops.yml
- group: design
  href: https://artifacts.apis.io/ironclad/rules/ironclad-rules.yml
  title: Ironclad Spectral Ruleset
  type: SpectralRules
  url: rules/ironclad-rules.yml
- group: design
  href: https://artifacts.apis.io/ironclad/vocabulary/ironclad-vocabulary.yml
  title: Ironclad Vocabulary
  type: Vocabulary
  url: vocabulary/ironclad-vocabulary.yml
created: '2026-05-25'
description: Ironclad is the enterprise contract lifecycle management (CLM) platform used by legal, sales, procurement, and finance teams to draft, negotiate, approve, sign, store, and analyze contracts at scale. The platform combines a no-code Workflow Designer, AI-powered Jurist agentic assistant (contract review, redlining, drafting, repository search), a Records repository with smart import and metadata extraction, Clickwrap for online acceptance, and deep integrations with Salesforce, Microsoft 365, Slack, Workday, ServiceNow, Jira, HubSpot, NetSuite, Dynamics 365, and Power Automate. Ironclad publishes three first-party OpenAPI 3.1 specifications (Public API, OAuth 2.0, SCIM 2.0) plus the Clickwrap REST/JS surface, supports regional NA1/EU1 hosting, OAuth 2.0 with scoped tokens, SCIM-based provisioning, and event-driven webhooks. Ironclad reported surpassing $200M in ARR in February 2026.
examples:
- key_count: 2
  name: Ironclad Conversational Search Example
  slug: ironclad-conversational-search-example
- key_count: 2
  name: Ironclad Create Record Example
  slug: ironclad-create-record-example
- key_count: 2
  name: Ironclad Create Webhook Example
  slug: ironclad-create-webhook-example
- key_count: 2
  name: Ironclad Launch Workflow Example
  slug: ironclad-launch-workflow-example
features:
- description: Jurist agentic AI assistant reviews redlines, drafts clauses, summarizes contracts, and answers natural-language questions across the executed-contract repository.
  name: AI-Powered Contract Review
- description: Business users design contract workflows — conditional approvals, signature packets, counterparty negotiation, and CRM/ERP fanout — without engineering.
  name: No-Code Workflow Designer
- description: ML-driven metadata extraction that ingests legacy contract PDFs and predicts record metadata (counterparty, effective date, term length, renewal, obligations).
  name: Smart Import
- description: Centralized contract repository with versioned attachments, structured metadata, configurable schemas, and full-text + conversational search.
  name: Repository and Records
- description: Subscribe to workflow, record, and entity events for event-driven integration with downstream systems (CRM, ERP, ITSM, data warehouse).
  name: Webhooks
- description: Asynchronous bulk-export jobs deliver contract metadata and content to a data lake or warehouse — Snowflake, BigQuery, Databricks, Redshift.
  name: Data Exports
- description: Embed enforceable online acceptance flows (terms, EULAs, policies) into web, mobile, and checkout experiences with court-ready acceptance records.
  name: Clickwrap and Browsewrap
- description: First-class counterparty and entity records linked to workflows, records, and obligations, with reference-type modeling.
  name: Entity Management
- description: Extract and track post-signature commitments — renewal dates, SLAs, payment terms, regulatory deadlines.
  name: Obligation Tracking
- description: Standards-based authentication (Authorization Code + Client Credentials) and provisioning from any SCIM-compliant identity provider.
  name: OAuth 2.0 and SCIM 2.0
- description: North America (na1) and EU (eu1) hosting for data-residency compliance, plus a demo region for testing.
  name: Regional Hosting
- description: Optional Hold-Your-Own-Key (HYOK) encryption via Antimatter and GCP for the Security & Data Pro add-on.
  name: Per-Tenant Encryption
finops:
- has_sources: true
  method: derived
  name: Ironclad Finops
  primary_unit: ''
  service_category: ''
  slug: ironclad-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ironclad.png
integrations:
- description: Bi-directional CRM integration — launch workflows from opportunities, sync record fields, update opportunity stage on contract execution.
  name: Salesforce
- description: Native Word add-in for in-editor AI drafting, redlining, and clause comparison powered by Jurist.
  name: Microsoft Word
- description: Power Automate connector for low-code Microsoft 365 workflow orchestration.
  name: Microsoft 365 / Power Automate
- description: Bi-directional contract status and document sync with Dynamics 365.
  name: Microsoft Dynamics 365
- description: Procurement-process integration — request intake, approval routing, and contract record back-fill.
  name: ServiceNow
- description: Approval notifications, signature reminders, and contract-status messages in Slack.
  name: Slack
- description: Launch contract workflows from HubSpot deals via Tray.io connector.
  name: HubSpot
- description: Launch Ironclad workflows from Jira tickets and update Jira on contract progression (Zapier + Jira Automation patterns).
  name: Jira
- description: Sync vendor contracts and obligations with NetSuite via Tray.io.
  name: NetSuite
- description: 5,000+ app connector library via Zapier for low-code automation.
  name: Zapier
- description: Anypoint-Exchange connector for enterprise iPaaS integration.
  name: MuleSoft
- description: Smart-import contracts from Box folders into the Ironclad Records repository.
  name: Box
- description: Event-driven and bulk data-warehouse loads via the Data Exports surface.
  name: Snowflake / BigQuery / Databricks / Redshift
json_schemas:
- name: Ironclad Entity
  property_count: 8
  slug: ironclad-entity
- name: Ironclad Record
  property_count: 14
  slug: ironclad-record
- name: Ironclad SCIM User
  property_count: 9
  slug: ironclad-user
- name: Ironclad Webhook
  property_count: 0
  slug: ironclad-webhook
- name: Ironclad Workflow
  property_count: 17
  slug: ironclad-workflow
jsonld:
- class_count: 0
  name: Ironclad Context
  property_count: 6
  slug: ironclad-context
layout: provider
modified: '2026-05-25'
name: Ironclad
nav: Providers
network: true
overview: 'Ironclad publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Authorization API, Entities API, Exports API, and 10 more. Tagged areas include Contract Lifecycle Management, Contracts, Legal Tech, Legal Ops, and Enterprise.


  The Ironclad catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Ironclad''s developer surface includes authentication, developer portal, documentation, API reference, changelog, pricing, support, and 36 more developer resources.'
plans:
- name: Ironclad Plans Pricing
  plan_count: 1
  slug: ironclad-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Ironclad Rate Limits
  slug: ironclad-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Ironclad — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: ironclad-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 76
  extends:
  - spectral:oas
  - spectral:asyncapi
  name: Ironclad API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: ironclad-rules
scopes:
- name: Ironclad Scopes
  scope_count: 60
  slug: ironclad-scopes
  summary_line: 60 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.25
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.0
    catalog_earned_first_party: 8.0
    catalog_gap: 41.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 27.3
    contract_quality: 79.7
    developer_ergonomics: 52.3
    discoverability: 78.6
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 25.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ironclad/ironclad-2026-06-20T183610.png
security:
- kind: authentication
  name: Ironclad Authentication
  slug: ironclad-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Ironclad Domain Security
  slug: ironclad-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Ironclad Trust Center
  slug: ironclad-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR, CSA STAR
slug: ironclad
solutions:
- description: Core contract lifecycle management — workflows, records, repository, AI assistant.
  name: Ironclad CLM Platform
- description: Agentic AI for contract review, redlining, drafting, summarization, and conversational repository search.
  name: Jurist AI Assistant
- description: Online-agreement acceptance and acceptance-record management for terms, EULAs, and checkout flows.
  name: Ironclad Clickwrap
- description: Per-tenant encryption (HYOK via Antimatter or GCP) and elevated data-protection controls for regulated industries.
  name: Security & Data Pro
- description: Reporting, dashboards, and BI over contract metadata.
  name: Ironclad Insights
tags:
- Contract Lifecycle Management
- Contracts
- Legal Tech
- Legal Ops
- Enterprise
- Workflows
- E-Signature
- Clickwrap
- Artificial Intelligence
- OAuth
- SCIM
- Webhook
- Contract Management
- Authentication
use_cases:
- description: Salesforce-triggered NDA, MSA, and order-form workflows that fan out for legal approval, counterparty signature, and CRM record update.
  name: Sales Contract Automation
- description: Sync vendor onboarding, intake forms, and approval gating with procurement systems (Workday, NetSuite, Coupa, ServiceNow).
  name: Procurement Lifecycle
- description: Centralize matter-management, contract review queues, and clause libraries; offload first-pass review to Jurist AI.
  name: Legal Operations
- description: Offer letters, NDAs, separation agreements, and contractor agreements with conditional-routing approvals and esignature.
  name: HR and Employment Agreements
- description: Smart-import legacy PDF contracts into the structured Records repository with ML-extracted metadata.
  name: Repository Migration
- description: Embed clickwrap acceptance into SaaS sign-up, checkout, and policy-acknowledgement flows with court-ready evidence.
  name: Online Agreement Acceptance
- description: Surface renewal dates, payment milestones, SLAs, and regulatory commitments from executed contracts.
  name: Compliance and Obligation Management
- description: Run conversational queries ("show every MSA expiring in Q3 with auto-renew") across the contract repository using Jurist.
  name: AI-Augmented Repository Search
website: https://www.ironcladapp.com/
---
