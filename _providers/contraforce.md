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
    agent_skills: partial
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
    pagination_ratio: na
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
  score: 32.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 2
  name: Contraforce Agentic Access
  operation_count: 81
  slug: contraforce-agentic-access
  summary_line: 81 operations · 40 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: API for ContraForce security platform
  name: ContraForce API
  slug: contraforce-api
- description: The agent-tools API from Contraforce — 10 operation(s) for agent-tools.
  name: Contraforce Agent Tools API
  phrasing_intents:
  - id: v2-agent-tool-submit-gamebook
    intent: Submit a gamebook for an incident
    question: How does an agent queue a gamebook to investigate an incident?
  - id: v2-agent-tool-submit-investigation
    intent: Submit an investigation conclusion
    question: How does an agent close an incident with a classification?
  - id: v2-agent-tool-get-user-details
    intent: Get a user's details
    question: What details are stored for a user in ContraForce?
  - id: v2-agent-tool-list-kql-tables
    intent: List Log Analytics tables
    question: Which Kusto tables can I query in my Log Analytics workspace?
  - id: v2-agent-tool-get-kql-table-columns
    intent: Get column metadata for Kusto tables
    question: What columns does a Log Analytics table have?
  - id: v2-agent-tool-execute-kql
    intent: Run a Kusto query
    question: How do I run a Kusto query against Log Analytics?
  - id: v2-agent-tool-list-signin-logs
    intent: List a user's sign-in logs
    question: What sign-ins has a user had recently?
  - id: v2-agent-tool-list-directory-logs
    intent: List a user's directory logs
    question: What directory activity has a user had?
  phrasing_ops: 10
  slug: contraforce-agent-tools-api
- description: The Azure resources API from Contraforce — 8 operation(s) for azure resources.
  name: Contraforce Azure resources API
  phrasing_intents:
  - id: v2-list-azure-subscriptions
    intent: List Azure subscriptions
    question: Which Azure subscriptions does my ContraForce tenant have access to?
  - id: v2-list-azure-nsgs
    intent: List network security groups in a subscription
    question: What network security groups exist in my Azure subscription?
  - id: v2-check-azure-subscription-owner
    intent: Check who owns an Azure subscription
    question: Is this Azure subscription mine to manage?
  - id: v2-list-azure-resource-groups
    intent: List resource groups in a subscription
    question: Which resource groups are in my Azure subscription?
  - id: v2-list-azure-workspaces
    intent: List workspaces in a resource group
    question: What Log Analytics workspaces are in my resource group?
  - id: v2-list-azure-sentinels
    intent: List Sentinel instances in a resource group
    question: Which Azure Sentinel instances are deployed in a resource group?
  - id: v2-validate-azure-workspace
    intent: Validate a Log Analytics workspace
    question: Is my Log Analytics workspace configured correctly?
  - id: v2-update-analytical-rule
    intent: Enable or disable an analytical rule
    question: Can I turn an analytical rule on or off?
  phrasing_ops: 8
  slug: contraforce-azure-resources-api
- description: The Cross-workspace data sources API from Contraforce — 2 operation(s) for cross-workspace data sources.
  name: Contraforce Cross-workspace data sources API
  phrasing_intents:
  - id: v2-list-datasource-anomalies-across-workspaces
    intent: List data source anomalies across workspaces
    question: Which data sources have anomalies across my workspaces?
  - id: v2-get-datasource-workspaces-across-workspaces
    intent: List data sources across workspaces
    question: What data sources exist across my workspaces?
  phrasing_ops: 2
  slug: contraforce-cross-workspace-data-sources-api
- description: The Cross-workspace gamebooks API from Contraforce — 1 operation(s) for cross-workspace gamebooks.
  name: Contraforce Cross-workspace gamebooks API
  phrasing_intents:
  - id: v2-list-gamebooks-history-across-workspaces
    intent: List gamebook history across workspaces
    question: Can I see the history of gamebooks across all my workspaces?
  phrasing_ops: 1
  slug: contraforce-cross-workspace-gamebooks-api
- description: The Cross-workspace incidents API from Contraforce — 2 operation(s) for cross-workspace incidents.
  name: Contraforce Cross-workspace incidents API
  phrasing_intents:
  - id: v2-list-incidents-across-workspaces
    intent: List incidents across workspaces
    question: How do I see all incidents across every workspace?
  - id: v2-bulk-update-incidents-across-workspaces
    intent: Update incidents across workspaces in bulk
    question: How do I update many incidents across workspaces at once?
  phrasing_ops: 2
  slug: contraforce-cross-workspace-incidents-api
- description: The Data sources API from Contraforce — 1 operation(s) for data sources.
  name: Contraforce Data sources API
  phrasing_intents:
  - id: v2-get-connected-datasources
    intent: List data sources connected to a workspace
    question: Which data sources are connected to my workspace?
  phrasing_ops: 1
  slug: contraforce-data-sources-api
- description: The Export API from Contraforce — 1 operation(s) for export.
  name: Contraforce Export API
  phrasing_intents:
  - id: v2-export-audit-events
    intent: Export audit events for a workspace
    question: How do I pull the audit trail for a workspace?
  phrasing_ops: 1
  slug: contraforce-export-api
- description: The Gamebooks API from Contraforce — 5 operation(s) for gamebooks.
  name: Contraforce Gamebooks API
  phrasing_intents:
  - id: v2-get-playbooks-by-incident-title
    intent: Get the playbooks for an incident title
    question: Which playbooks are defined for a given incident title?
  - id: v2-list-gamebooks-history
    intent: List a workspace's gamebook history
    question: What gamebooks have been run in my workspace?
  - id: v2-get-playbooks-by-gamebook-id
    intent: Get the playbooks in a gamebook history entry
    question: Which playbooks were run in a specific gamebook history entry?
  - id: v2-list-incident-gamebooks
    intent: List gamebooks for an incident
    question: Which gamebooks have been run for a particular incident?
  - id: v2-run-gamebook
    intent: Run a gamebook for an incident
    question: How do I run a playbook sequence against an incident?
  phrasing_ops: 5
  slug: contraforce-gamebooks-api
- description: The Incidents API from Contraforce — 9 operation(s) for incidents.
  name: Contraforce Incidents API
  phrasing_intents:
  - id: v2-get-incident-by-id
    intent: Get an incident by id
    question: How do I look up an incident by its id in ContraForce?
  - id: v2-get-incident-evidence
    intent: Get an incident's evidence
    question: Where can I see the evidence collected for an incident?
  - id: v2-get-incident-last-gamebook
    intent: Get an incident's last gamebook
    question: What was the last gamebook run for an incident?
  - id: v2-get-incidents-by-entity
    intent: List incidents for an entity
    question: Which incidents are tied to a particular user or asset?
  - id: v2-update-incident-status
    intent: Update an incident's status
    question: How do I close an incident and record a classification?
  - id: v2-assign-incident
    intent: Assign an incident to a user
    question: How do I assign an incident to a teammate?
  - id: v2-get-incident-comments
    intent: List comments on an incident
    question: What comments have been left on an incident?
  - id: v2-create-incident-comment
    intent: Add a comment to an incident
    question: How do I add a comment to an incident?
  phrasing_ops: 11
  slug: contraforce-incidents-api
- description: The Investigation API from Contraforce — 2 operation(s) for investigation.
  name: Contraforce Investigation API
  phrasing_intents:
  - id: v2-list-signin-logs
    intent: List sign-in logs for a user
    question: Who signed in to a resource in my workspace and when?
  - id: v2-list-directory-logs
    intent: List directory sync logs
    question: What directory sync events happened in my workspace?
  phrasing_ops: 2
  slug: contraforce-investigation-api
- description: The Service accounts API from Contraforce — 7 operation(s) for service accounts.
  name: Contraforce Service accounts API
  phrasing_intents:
  - id: v2-list-service-accounts
    intent: List service accounts
    question: Which service accounts exist in my workspace?
  - id: v2-create-service-account
    intent: Create a service account
    question: How do I create a service account with a limited set of scopes?
  - id: v2-get-service-account
    intent: Get a service account
    question: What scopes and roles does a given service account have?
  - id: v2-update-service-account
    intent: Update a service account
    question: Can I change the organizational role of an existing service account?
  - id: v2-delete-service-account
    intent: Delete a service account
    question: How do I permanently delete a service account?
  - id: v2-disable-service-account
    intent: Disable a service account
    question: Can I temporarily disable a service account without deleting it?
  - id: v2-enable-service-account
    intent: Enable a disabled service account
    question: How do I reactivate a service account I disabled?
  - id: v2-create-service-account-credential
    intent: Create a credential for a service account
    question: How do I generate a new credential for a service account?
  phrasing_ops: 10
  slug: contraforce-service-accounts-api
- description: The Service tickets API from Contraforce — 4 operation(s) for service tickets.
  name: Contraforce Service tickets API
  phrasing_intents:
  - id: v2-search-tickets
    intent: Search tickets in a workspace
    question: How do I find a ticket by number in a workspace?
  - id: v2-link-ticket
    intent: Link an incident to a ticket
    question: How do I link an incident to a ticket in my connected ticketing system?
  - id: v2-unlink-ticket
    intent: Unlink a ticket from an incident
    question: How do I disconnect a ticket from an incident?
  - id: v2-update-ticket-priority
    intent: Update a ticket's priority
    question: How do I raise or lower a ticket's priority?
  phrasing_ops: 4
  slug: contraforce-service-tickets-api
- description: The Users API from Contraforce — 7 operation(s) for users.
  name: Contraforce Users API
  phrasing_intents:
  - id: v2-list-users
    intent: List users in the system
    question: Who are all the users in my ContraForce account?
  - id: v2-add-user
    intent: Add a user to the system
    question: How do I invite a new user to my account?
  - id: v2-update-user
    intent: Update a user's details
    question: How do I change a user's display name or email?
  - id: v2-get-user
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: v2-get-user-profile
    intent: Get the current user's profile
    question: What is my own user profile?
  - id: v2-update-user-profile
    intent: Update the current user's profile
    question: How do I change my own display name or email?
  - id: v2-get-workspace-users
    intent: List users in an account
    question: Who are the users in a particular account?
  - id: v2-remove-user
    intent: Remove a user from the system
    question: How do I delete a user from my account?
  phrasing_ops: 10
  slug: contraforce-users-api
- description: The Webhooks API from Contraforce — 11 operation(s) for webhooks.
  name: Contraforce Webhooks API
  phrasing_intents:
  - id: v2-list-webhooks
    intent: List webhooks
    question: Which webhooks are configured for my workspace?
  - id: v2-create-webhook
    intent: Create a webhook
    question: How do I send security events to my own endpoint with a webhook?
  - id: v2-get-webhook
    intent: Get a webhook
    question: What URL and event types does a specific webhook use?
  - id: v2-update-webhook
    intent: Update a webhook
    question: How do I change the URL of an existing webhook?
  - id: v2-delete-webhook
    intent: Delete a webhook
    question: How do I stop a webhook from sending events permanently?
  - id: v2-list-webhook-delivery-logs
    intent: List a webhook's delivery logs
    question: Did my webhook successfully deliver events to my endpoint?
  - id: v2-get-webhook-delivery-log
    intent: Get one webhook delivery log
    question: What was the payload and response of a single webhook delivery?
  - id: v2-pause-webhook
    intent: Pause a webhook
    question: How do I temporarily stop a webhook from firing?
  phrasing_ops: 14
  slug: contraforce-webhooks-api
artifact_total: 82
asyncapis:
- description: ''
  name: Contraforce Webhooks
  slug: contraforce-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/contraforce/finops/contraforce-finops.yml
  title: ''
  type: FinOps
  url: finops/contraforce-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.contraforce.com
- group: other
  href: https://artifacts.apis.io/contraforce/capabilities/contraforce-capability-edges.yml
  title: Contraforce Business Capability Map
  type: CapabilityMap
  url: capabilities/contraforce-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/contraforce/agentic-access/contraforce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contraforce-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/contraforce/plans/contraforce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contraforce-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/contraforce/rules/contraforce-rules.yml
  title: ''
  type: Spectral
  url: rules/contraforce-rules.yml
- group: design
  href: https://artifacts.apis.io/contraforce/json-ld/contraforce-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/contraforce-context.jsonld
- group: design
  href: https://artifacts.apis.io/contraforce/vocabulary/contraforce-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/contraforce-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/contraforce/asyncapi/contraforce-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/contraforce-webhooks.yml
- group: design
  href: https://artifacts.apis.io/contraforce/data-model/contraforce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/contraforce-data-model.yml
- group: operate
  href: https://artifacts.apis.io/contraforce/changelog/contraforce-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/contraforce-changelog.yml
- group: auth
  href: https://artifacts.apis.io/contraforce/authentication/contraforce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contraforce-authentication.yml
- group: design
  href: https://artifacts.apis.io/contraforce/errors/contraforce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/contraforce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/contraforce/conformance/contraforce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contraforce-conformance.yml
- group: agent
  href: https://artifacts.apis.io/contraforce/llms/contraforce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contraforce-llms.txt
- group: other
  href: https://artifacts.apis.io/contraforce/a2a/contraforce-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/contraforce-a2a.yml
- group: auth
  href: https://artifacts.apis.io/contraforce/well-known/contraforce-tickets-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/contraforce-tickets-security.txt
- group: auth
  href: https://artifacts.apis.io/contraforce/well-known/contraforce-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/contraforce-security.txt
- group: agent
  href: https://artifacts.apis.io/contraforce/well-known/contraforce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contraforce-well-known.yml
- group: other
  href: https://artifacts.apis.io/contraforce/hosts/contraforce-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contraforce-hosts.yml
- group: other
  href: https://artifacts.apis.io/contraforce/vendors/contraforce-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contraforce-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.contraforce.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.contraforce.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://www.contraforce.com/signup
- group: auth
  title: ''
  type: Security
  url: https://www.contraforce.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.contraforce.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.contraforce.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.contraforce.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.contraforce.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.contraforce.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.contraforce.com/guides/getting-started/command-dashboard
- group: docs
  title: ''
  type: Documentation
  url: https://docs.contraforce.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.contraforce.com/api-reference/endpoints
- group: auth
  href: https://artifacts.apis.io/contraforce/security/contraforce-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/contraforce-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/contraforce/security/contraforce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contraforce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.contraforce.com/
- group: commercial
  href: https://artifacts.apis.io/contraforce/terms/contraforce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contraforce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/contraforce/privacy/contraforce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contraforce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contraforce/compliance/contraforce-compliance.yml
  title: ''
  type: Attestations
  url: compliance/contraforce-compliance.yml
- group: other
  href: https://artifacts.apis.io/contraforce/eligibility/contraforce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/contraforce-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/contraforce/ai-preferences/contraforce-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/contraforce-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/contraforce/data-license/contraforce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/contraforce-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.contraforce.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.contraforce.com/.well-known/skills/index.json
coverage:
  checked: '2026-10-11'
  detail: API reference page is a JavaScript‑rendered Mintlify site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.contraforce.com/api-reference/endpoints
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-10'
description: ContraForce is the Agentic Security Delivery Platform for Microsoft security teams, MSPs, MSSPs, and security operations teams. It provides AI‑powered triage, investigation, response, tuning, ticketing, and reporting on Microsoft Defender XDR and Sentinel. The platform offers a free 30‑day trial with no credit card required, enabling service providers to scale SOC delivery without hiring additional analysts.
finops:
- has_sources: true
  method: derived
  name: Contraforce Finops
  primary_unit: subscription
  service_category: ''
  slug: contraforce-finops
  template: false
image: https://www.contraforce.com/og-image.png
json_schemas:
- name: AgentToolGamebookSubmissionRequest
  property_count: 4
  slug: contraforce-agent-tool-gamebook-submission-request
- name: AgentToolInvestigationSubmissionRequest
  property_count: 9
  slug: contraforce-agent-tool-investigation-submission-request
- name: AgentToolKqlQueryRequest
  property_count: 2
  slug: contraforce-agent-tool-kql-query-request
- name: AgentToolKqlTableColumnsRequest
  property_count: 1
  slug: contraforce-agent-tool-kql-table-columns-request
- name: ApiResponseOfAgentToolKqlQueryResult
  property_count: 2
  slug: contraforce-api-response-of-agent-tool-kql-query-result
- name: ApiResponseOfAgentToolUserDetailsResult
  property_count: 2
  slug: contraforce-api-response-of-agent-tool-user-details-result
- name: ApiResponseOfAuditLogsResultDto
  property_count: 2
  slug: contraforce-api-response-of-audit-logs-result-dto
- name: ApiResponseOfBulkUpdateIncidentResultDto
  property_count: 2
  slug: contraforce-api-response-of-bulk-update-incident-result-dto
- name: ApiResponseOfContraForceIncident
  property_count: 2
  slug: contraforce-api-response-of-contra-force-incident
- name: ApiResponseOfDataConnectorAnomaliesDto
  property_count: 2
  slug: contraforce-api-response-of-data-connector-anomalies-dto
- name: ApiResponseOfDataConnectorWorkspacesDto
  property_count: 2
  slug: contraforce-api-response-of-data-connector-workspaces-dto
- name: ApiResponseOfIEnumerableOfAzureResourceDto
  property_count: 2
  slug: contraforce-api-response-of-ienumerable-of-azure-resource-dto
- name: ApiResponseOfIEnumerableOfAzureSubscriptionDto
  property_count: 2
  slug: contraforce-api-response-of-ienumerable-of-azure-subscription-dto
- name: ApiResponseOfIEnumerableOfDataSource
  property_count: 2
  slug: contraforce-api-response-of-ienumerable-of-data-source
- name: ApiResponseOfIEnumerableOfGamebookDto
  property_count: 2
  slug: contraforce-api-response-of-ienumerable-of-gamebook-dto
- name: ApiResponseOfIEnumerableOfNetworkSecurityGroupDto
  property_count: 2
  slug: contraforce-api-response-of-ienumerable-of-network-security-group-dto
- name: ApiResponseOfIEnumerableOfPlaybookGameplanDto
  property_count: 2
  slug: contraforce-api-response-of-ienumerable-of-playbook-gameplan-dto
- name: ApiResponseOfIEnumerableOfPlaybookMetadataDto
  property_count: 2
  slug: contraforce-api-response-of-ienumerable-of-playbook-metadata-dto
- name: ApiResponseOfIEnumerableOfUser
  property_count: 2
  slug: contraforce-api-response-of-ienumerable-of-user
- name: ApiResponseOfIEnumerableOfWorkspaceUserDto
  property_count: 2
  slug: contraforce-api-response-of-ienumerable-of-workspace-user-dto
- name: ApiResponseOfListGamebooksResultDto
  property_count: 2
  slug: contraforce-api-response-of-list-gamebooks-result-dto
- name: ApiResponseOfListIncidentsForWorkspacesResultDto
  property_count: 2
  slug: contraforce-api-response-of-list-incidents-for-workspaces-result-dto
- name: ApiResponseOfPageListOfGamebookDto
  property_count: 2
  slug: contraforce-api-response-of-page-list-of-gamebook-dto
- name: ApiResponseOfPagedResultOfWebhookDeliveryLogDto
  property_count: 2
  slug: contraforce-api-response-of-paged-result-of-webhook-delivery-log-dto
- name: ApiResponseOfRunGamebookResponse
  property_count: 2
  slug: contraforce-api-response-of-run-gamebook-response
- name: ApiResponseOfSendTestWebhookResult
  property_count: 2
  slug: contraforce-api-response-of-send-test-webhook-result
- name: ApiResponseOfSentinelIngestDeploymentCardDto
  property_count: 2
  slug: contraforce-api-response-of-sentinel-ingest-deployment-card-dto
- name: ApiResponseOfServiceAccountCreatedDto
  property_count: 2
  slug: contraforce-api-response-of-service-account-created-dto
- name: ApiResponseOfServiceAccountCredentialCreatedDto
  property_count: 2
  slug: contraforce-api-response-of-service-account-credential-created-dto
- name: ApiResponseOfServiceTicketResponse
  property_count: 2
  slug: contraforce-api-response-of-service-ticket-response
- name: ApiResponseOfSignInLogsResultDto
  property_count: 2
  slug: contraforce-api-response-of-sign-in-logs-result-dto
- name: ApiResponseOfUser
  property_count: 2
  slug: contraforce-api-response-of-user
- name: ApiResponseOfWebhookSecretRegeneratedDto
  property_count: 2
  slug: contraforce-api-response-of-webhook-secret-regenerated-dto
- name: ApiResponseOfboolean
  property_count: 2
  slug: contraforce-api-response-ofboolean
- name: AssignIncidentRequest
  property_count: 2
  slug: contraforce-assign-incident-request
- name: BulkUpdateIncidentsRequest
  property_count: 1
  slug: contraforce-bulk-update-incidents-request
- name: CreateIncidentCommentRequest
  property_count: 2
  slug: contraforce-create-incident-comment-request
- name: CreateServiceAccountRequest
  property_count: 6
  slug: contraforce-create-service-account-request
- name: CreateWebhookConfigurationRequest
  property_count: 10
  slug: contraforce-create-webhook-configuration-request
- name: ExportAuditResponse
  property_count: 2
  slug: contraforce-export-audit-response
- name: GetWorkspaceUsersRequest
  property_count: 3
  slug: contraforce-get-workspace-users-request
- name: IngestIncidentRequest
  property_count: 4
  slug: contraforce-ingest-incident-request
- name: LinkServiceTicketRequest
  property_count: 2
  slug: contraforce-link-service-ticket-request
- name: ListIncidentsAcrossWorkspacesRequest
  property_count: 11
  slug: contraforce-list-incidents-across-workspaces-request
- name: ListMultipleWorkspacesGeneralRequestDto
  property_count: 2
  slug: contraforce-list-multiple-workspaces-general-request-dto
- name: PaginatedApiResponseOfServiceTicketResponse
  property_count: 3
  slug: contraforce-paginated-api-response-of-service-ticket-response
- name: ProvisionSentinelIngestRequest
  property_count: 1
  slug: contraforce-provision-sentinel-ingest-request
- name: RunGamebookRequest
  property_count: 6
  slug: contraforce-run-gamebook-request
- name: ServiceTicketUpdatePriorityRequest
  property_count: 6
  slug: contraforce-service-ticket-update-priority-request
- name: SubmitAddUsersRequest
  property_count: 2
  slug: contraforce-submit-add-users-request
- name: SubmitUserManagementRequest
  property_count: 6
  slug: contraforce-submit-user-management-request
- name: UnlinkServiceTicketRequest
  property_count: 1
  slug: contraforce-unlink-service-ticket-request
- name: UpdateIncidentCommentRequest
  property_count: 2
  slug: contraforce-update-incident-comment-request
- name: UpdateIncidentStatusRequest
  property_count: 6
  slug: contraforce-update-incident-status-request
- name: UpdateServiceAccountRequest
  property_count: 4
  slug: contraforce-update-service-account-request
- name: UpdateWebhookConfigurationRequest
  property_count: 4
  slug: contraforce-update-webhook-configuration-request
- name: UpdateWebhookCredentialsRequest
  property_count: 5
  slug: contraforce-update-webhook-credentials-request
jsonld:
- class_count: 120
  name: Contraforce Context
  property_count: 238
  slug: contraforce-context
layout: provider
modified: '2026-10-10'
name: Contraforce
nav: Providers
network: true
overview: 'Contraforce publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agent Tools API, Azure resources API, Cross-workspace data sources API, and 12 more. Tagged areas include Security, Software-as-a-Service, Cybersecurity, Microsoft, and MSP.


  The Contraforce catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Contraforce''s developer surface includes changelog, authentication, signup flow, pricing, engineering blog, getting-started guide, documentation, and 37 more developer resources.'
plans:
- name: Contraforce Plans Pricing
  plan_count: 3
  slug: contraforce-plans-pricing
- name: Contraforce Price Estimates
  plan_count: 0
  slug: contraforce-price-estimates
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Contraforce API Rules
  rule_count: 38
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 4
  slug: contraforce-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.16
  coverage:
    artifact_dirs: 41
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 65.2
    developer_ergonomics: 48.1
    discoverability: 76.8
    operational_transparency: 31.0
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/contraforce/contraforce-2026-11-03T125220.png
security:
- kind: authentication
  name: Contraforce Authentication
  slug: contraforce-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Contraforce Domain Security
  slug: contraforce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Contraforce Vulnerability Disclosure
  slug: contraforce-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: contraforce
tags:
- Security
- Software-as-a-Service
- Cybersecurity
- Microsoft
- MSP
website: https://www.contraforce.com/
---
