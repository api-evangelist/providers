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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 153
  human_in_the_loop: 7
  name: robosystems-ai Agentic Access
  operation_count: 231
  slug: robosystems-ai-agentic-access
  summary_line: 231 operations · 153 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🔐 Authentication - Register, sign in, manage the session, verify email, and reset passwords
  name: robosystems-ai Auth API
  slug: robosystems-ai-auth-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🛡️ Multi-factor auth - Assertion options, verification, status, and recovery codes
  name: 'robosystems-ai Auth: MFA API'
  slug: robosystems-ai-auth-mfa-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🔑 Passkeys - WebAuthn registration, passwordless login, and re-authentication
  name: 'robosystems-ai Auth: Passkeys API'
  slug: robosystems-ai-auth-passkeys-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🎫 Single sign-on - Cross-app token exchange, and enterprise OIDC where enabled
  name: 'robosystems-ai Auth: SSO API'
  slug: robosystems-ai-auth-sso-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 💾 Backup - List, download, and inspect graph backups
  name: robosystems-ai Backup API
  slug: robosystems-ai-backup-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🛒 Billing - Create and manage billing checkout sessions
  name: robosystems-ai Billing API
  slug: robosystems-ai-billing-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🔗 Connection management — Manage external data source integrations
  name: robosystems-ai Connections API
  slug: robosystems-ai-connections-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: ✍️ Content operations - Write content across memory, documents, and files
  name: robosystems-ai Content Operations API
  slug: robosystems-ai-content-operations-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🪙 Credits - Manage credit-based usage and allocation
  name: robosystems-ai Credits API
  slug: robosystems-ai-credits-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📑 Documents - List documents for search and analysis
  name: robosystems-ai Documents API
  slug: robosystems-ai-documents-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📄 File management - List stored data files for generic graphs
  name: robosystems-ai Files API
  slug: robosystems-ai-files-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📜 Graph audit - Every change made to a graph, from the REST API, MCP clients, and AI operators
  name: robosystems-ai Graph Audit API
  slug: robosystems-ai-graph-audit-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🩺 Graph health - Database health and performance metrics
  name: robosystems-ai Graph Health API
  slug: robosystems-ai-graph-health-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: ℹ️ Graph info - Database metadata and statistics
  name: robosystems-ai Graph Info API
  slug: robosystems-ai-graph-info-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📏 Graph limits - Storage usage, operation limits, and tier configuration
  name: robosystems-ai Graph Limits API
  slug: robosystems-ai-graph-limits-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🧑‍🤝‍🧑 Graph members - Manage per-graph member access and roles
  name: robosystems-ai Graph Members API
  slug: robosystems-ai-graph-members-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: ⚙️ Graph lifecycle — Subgraphs, backups, tier changes, and materialization
  name: robosystems-ai Graph Operations API
  slug: robosystems-ai-graph-operations-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🏗️ Graphs - Create and manage knowledge graph tenants
  name: robosystems-ai Graphs API
  slug: robosystems-ai-graphs-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🧠 Memory - Recall, list, and inspect the graph's per-graph semantic memory store
  name: robosystems-ai Memory API
  slug: robosystems-ai-memory-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: ⏱️ Operation monitoring - Track SSE stream status and progress
  name: robosystems-ai Operations API
  slug: robosystems-ai-operations-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🤖 AI Operators - AI agent orchestration and execution
  name: robosystems-ai Operator API
  slug: robosystems-ai-operator-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🏢 Organizations - Manage organizations and team collaboration
  name: robosystems-ai Org API
  slug: robosystems-ai-org-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 👥 Organization members - Manage team members, roles, and permissions
  name: robosystems-ai Org Members API
  slug: robosystems-ai-org-members-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📈 Organization usage - Track organization-wide usage, limits, and analytics
  name: robosystems-ai Org Usage API
  slug: robosystems-ai-org-usage-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🕸️ Graph queries - Execute Cypher queries on the knowledge graph
  name: robosystems-ai Query API
  slug: robosystems-ai-query-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📈 RoboInvestor operations - Named commands for portfolio management writes and analytical views
  name: robosystems-ai Robo Investor API
  slug: robosystems-ai-roboinvestor-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: '🔬 Analytical views - Read-shaped operations over the XBRL hypercube and published reports: fact grids, statements, and disclosures'
  name: 'robosystems-ai RoboLedger: Analytical Views API'
  slug: robosystems-ai-roboledger-analytical-views-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📅 Fiscal close - Close and reopen periods, and drive the schedules that feed the close
  name: 'robosystems-ai RoboLedger: Fiscal Close API'
  slug: robosystems-ai-roboledger-fiscal-close-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🧱 Information blocks - Author the units a report is built from, and compute rules, metrics and forecasts over them
  name: 'robosystems-ai RoboLedger: Information Blocks API'
  slug: robosystems-ai-roboledger-information-blocks-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📓 Ledger & events - Agents, business events, the handlers that post them to the GL, and journal entry corrections
  name: 'robosystems-ai RoboLedger: Ledger & Events API'
  slug: robosystems-ai-roboledger-ledger-events-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📬 Report distribution - Share reports, manage publish lists, and block unwanted senders
  name: 'robosystems-ai RoboLedger: Report Distribution API'
  slug: robosystems-ai-roboledger-report-distribution-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📄 Reports - Build, rebuild, and file a financial report
  name: 'robosystems-ai RoboLedger: Reports API'
  slug: robosystems-ai-roboledger-reports-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📒 Ledger setup - Initialize a ledger, seed its chart of accounts, and edit the reporting entity
  name: 'robosystems-ai RoboLedger: Setup API'
  slug: robosystems-ai-roboledger-setup-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🏷️ Taxonomy & mapping - Curate taxonomy blocks and map the chart of accounts to their elements
  name: 'robosystems-ai RoboLedger: Taxonomy & Mapping API'
  slug: robosystems-ai-roboledger-taxonomy-mapping-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📐 Schema - Inspect and export a graph's deployed schema
  name: robosystems-ai Schema API
  slug: robosystems-ai-schema-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🔎 Search - Full-text and semantic search on documents, narratives and disclosures
  name: robosystems-ai Search API
  slug: robosystems-ai-search-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🛍️ Service offerings - View available offers and pricing
  name: robosystems-ai Service Offerings API
  slug: robosystems-ai-service-offerings-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: ❤️ Service status - API status and monitoring
  name: robosystems-ai Status API
  slug: robosystems-ai-status-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🌳 Subgraphs - List and inspect subgraph databases
  name: robosystems-ai Subgraphs API
  slug: robosystems-ai-subgraphs-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 💳 Subscriptions - Shared repository subscription management
  name: robosystems-ai Subscriptions API
  slug: robosystems-ai-subscriptions-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🗃️ Staging tables - Table metadata for the staging layer
  name: robosystems-ai Tables API
  slug: robosystems-ai-tables-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📊 Usage - Monitor usage, metrics, and system performance
  name: robosystems-ai Usage API
  slug: robosystems-ai-usage-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 👤 User management - Profile, settings, and account information
  name: robosystems-ai User API
  slug: robosystems-ai-user-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🧩 GraphQL endpoint - Unified GraphQL endpoint for extensions read queries
  name: robosystems-ai Graph QL API
  slug: robosystems-ai-graph-ql-api
artifact_total: 121
common:
- group: agent
  href: https://artifacts.apis.io/robosystems-ai/mcp/robosystems-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/robosystems-ai-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/robosystems-ai/agentic-access/robosystems-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/robosystems-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/robosystems-ai/rules/robosystems-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/robosystems-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/robosystems-ai/json-ld/robosystems-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/robosystems-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/robosystems-ai/vocabulary/robosystems-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/robosystems-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/robosystems-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/robosystems-ai/data-model/robosystems-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/robosystems-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/robosystems-ai/conventions/robosystems-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/robosystems-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/robosystems-ai/conventions/robosystems-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/robosystems-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/RoboFinSystems/robosystems/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/robosystems-ai/errors/robosystems-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/robosystems-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/robosystems-ai/conformance/robosystems-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/robosystems-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/robosystems-ai/llms/robosystems-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/robosystems-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/robosystems-ai/well-known/robosystems-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/robosystems-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/robosystems-ai/well-known/robosystems-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/robosystems-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/robosystems-ai/well-known/robosystems-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/robosystems-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/robosystems-ai/hosts/robosystems-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/robosystems-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/robosystems-ai/vendors/robosystems-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/robosystems-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/robosystems-ai/packages/robosystems-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/robosystems-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/robosystems-ai/packages/robosystems-ai-packages.yml
  title: ''
  type: Packages
  url: packages/robosystems-ai-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.robosystems.ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.robosystems.ai
- group: start
  title: ''
  type: Login
  url: https://robosystems.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RoboFinSystems
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.robosystems.ai</code
- group: auth
  href: https://artifacts.apis.io/robosystems-ai/authentication/robosystems-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/robosystems-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/robosystems-ai/security/robosystems-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/robosystems-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/robosystems-ai/security/robosystems-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robosystems-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://robosystems.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://robosystems.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://robosystems.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://robosystems.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://robosystems.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://robosystems.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://robosystems.ai/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robosystems.ai/pages/privacy
- group: commercial
  href: https://artifacts.apis.io/robosystems-ai/terms/robosystems-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/robosystems-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/robosystems-ai/privacy/robosystems-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/robosystems-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/robosystems-ai/compliance/robosystems-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/robosystems-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/robosystems-ai/eligibility/robosystems-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/robosystems-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/robosystems-ai/ai-preferences/robosystems-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/robosystems-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/robosystems-ai/data-license/robosystems-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/robosystems-ai-data-license.yml
created: '2026-10-30'
description: RoboSystems is an open-source financial intelligence platform that provides a knowledge graph of company data, SEC XBRL filings, and AI-powered tools for document search, semantic analysis, and MCP integration. It enables users to build custom integrations, access a REST API, and leverage AI agents for financial analysis across public and private companies.
finops:
- has_sources: true
  method: derived
  name: robosystems-ai Finops
  primary_unit: seat
  service_category: ''
  slug: robosystems-ai-finops
  template: false
image: https://robosystems.ai/images/logos/robosystems-icon.png
json_schemas:
- name: AddGraphMemberRequest
  property_count: 2
  slug: robosystems-ai-add-graph-member-request
- name: AuthProvidersResponse
  property_count: 4
  slug: robosystems-ai-auth-providers-response
- name: AuthResponse
  property_count: 8
  slug: robosystems-ai-auth-response
- name: BackupDownloadUrlResponse
  property_count: 5
  slug: robosystems-ai-backup-download-url-response
- name: BackupListResponse
  property_count: 5
  slug: robosystems-ai-backup-list-response
- name: BackupStatsResponse
  property_count: 11
  slug: robosystems-ai-backup-stats-response
- name: BillingCustomer
  property_count: 6
  slug: robosystems-ai-billing-customer
- name: CancelSubscriptionRequest
  property_count: 3
  slug: robosystems-ai-cancel-subscription-request
- name: CeremonyOptionsResponse
  property_count: 1
  slug: robosystems-ai-ceremony-options-response
- name: CheckoutResponse
  property_count: 5
  slug: robosystems-ai-checkout-response
- name: CheckoutStatusResponse
  property_count: 5
  slug: robosystems-ai-checkout-status-response
- name: ConnectionResponse
  property_count: 10
  slug: robosystems-ai-connection-response
- name: CreateConnectionRequest
  property_count: 6
  slug: robosystems-ai-create-connection-request
- name: CreateDocumentUploadOp
  property_count: 3
  slug: robosystems-ai-create-document-upload-op
- name: CreateEntityRequest
  property_count: 27
  slug: robosystems-ai-create-entity-request
- name: CreateEventBlockRequest
  property_count: 24
  slug: robosystems-ai-create-event-block-request
- name: CreateEventHandlerRequest
  property_count: 13
  slug: robosystems-ai-create-event-handler-request
- name: CreateGraphRequest
  property_count: 6
  slug: robosystems-ai-create-graph-request
- name: CreateSubgraphRequest
  property_count: 7
  slug: robosystems-ai-create-subgraph-request
- name: CreditSummaryResponse
  property_count: 8
  slug: robosystems-ai-credit-summary-response
- name: DatabaseHealthResponse
  property_count: 19
  slug: robosystems-ai-database-health-response
- name: DatabaseInfoResponse
  property_count: 14
  slug: robosystems-ai-database-info-response
- name: DetailedTransactionsResponse
  property_count: 5
  slug: robosystems-ai-detailed-transactions-response
- name: DocumentDetailResponse
  property_count: 15
  slug: robosystems-ai-document-detail-response
- name: DocumentFileDownloadResponse
  property_count: 4
  slug: robosystems-ai-document-file-download-response
- name: DocumentListResponse
  property_count: 3
  slug: robosystems-ai-document-list-response
- name: FileUploadRequest
  property_count: 4
  slug: robosystems-ai-file-upload-request
- name: GetFileInfoResponse
  property_count: 14
  slug: robosystems-ai-get-file-info-response
- name: GraphLimitsResponse
  property_count: 14
  slug: robosystems-ai-graph-limits-response
- name: GraphMemberListResponse
  property_count: 3
  slug: robosystems-ai-graph-member-list-response
- name: GraphMemberResponse
  property_count: 6
  slug: robosystems-ai-graph-member-response
- name: GraphSubscriptionResponse
  property_count: 16
  slug: robosystems-ai-graph-subscription-response
- name: IndexDocumentOp
  property_count: 6
  slug: robosystems-ai-index-document-op
- name: InvitationPreviewResponse
  property_count: 4
  slug: robosystems-ai-invitation-preview-response
- name: ListTableFilesResponse
  property_count: 5
  slug: robosystems-ai-list-table-files-response
- name: MfaStatusResponse
  property_count: 3
  slug: robosystems-ai-mfa-status-response
- name: MfaVerifyRequest
  property_count: 3
  slug: robosystems-ai-mfa-verify-request
- name: MutationAuditListResponse
  property_count: 3
  slug: robosystems-ai-mutation-audit-list-response
- name: OAuthInitResponse
  property_count: 4
  slug: robosystems-ai-oauth-init-response
- name: OperationEnvelope
  property_count: 7
  slug: robosystems-ai-operation-envelope
- name: OperatorRunDetail
  property_count: 19
  slug: robosystems-ai-operator-run-detail
- name: OperatorRunListResponse
  property_count: 3
  slug: robosystems-ai-operator-run-list-response
- name: OperatorThreadListResponse
  property_count: 3
  slug: robosystems-ai-operator-thread-list-response
- name: PasskeyDeleteRequest
  property_count: 2
  slug: robosystems-ai-passkey-delete-request
- name: PasskeyRegisterOptionsRequest
  property_count: 3
  slug: robosystems-ai-passkey-register-options-request
- name: PasskeyRegisterVerifyRequest
  property_count: 3
  slug: robosystems-ai-passkey-register-verify-request
- name: PasskeyRegisterVerifyResponse
  property_count: 3
  slug: robosystems-ai-passkey-register-verify-response
- name: PasswordCheckResponse
  property_count: 6
  slug: robosystems-ai-password-check-response
- name: RecoveryCodesRequest
  property_count: 2
  slug: robosystems-ai-recovery-codes-request
- name: RecoveryCodesResponse
  property_count: 1
  slug: robosystems-ai-recovery-codes-response
- name: RegisterRequest
  property_count: 5
  slug: robosystems-ai-register-request
- name: RememberOp
  property_count: 6
  slug: robosystems-ai-remember-op
- name: ResetPasswordRequest
  property_count: 2
  slug: robosystems-ai-reset-password-request
- name: SetWritePolicyRequest
  property_count: 1
  slug: robosystems-ai-set-write-policy-request
- name: SSOCompleteRequest
  property_count: 2
  slug: robosystems-ai-ssocomplete-request
- name: SSOExchangeRequest
  property_count: 4
  slug: robosystems-ai-ssoexchange-request
- name: SSOExchangeResponse
  property_count: 3
  slug: robosystems-ai-ssoexchange-response
- name: SSOTokenResponse
  property_count: 3
  slug: robosystems-ai-ssotoken-response
- name: SuccessResponse
  property_count: 3
  slug: robosystems-ai-success-response
- name: SyncConnectionRequest
  property_count: 3
  slug: robosystems-ai-sync-connection-request
- name: UpcomingInvoice
  property_count: 6
  slug: robosystems-ai-upcoming-invoice
- name: UpdateEntityRequest
  property_count: 28
  slug: robosystems-ai-update-entity-request
- name: UpdateEventBlockRequest
  property_count: 12
  slug: robosystems-ai-update-event-block-request
- name: UpdateGraphMemberRoleRequest
  property_count: 1
  slug: robosystems-ai-update-graph-member-role-request
- name: UpdateGraphMetadataOp
  property_count: 3
  slug: robosystems-ai-update-graph-metadata-op
- name: UpdateMemoryOp
  property_count: 6
  slug: robosystems-ai-update-memory-op
jsonld:
- class_count: 120
  name: Robosystems Ai Context
  property_count: 458
  slug: robosystems-ai-context
layout: provider
modified: '2026-10-30'
name: robosystems-ai
nav: Providers
network: true
overview: 'robosystems-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Auth API, Auth: MFA API, Auth: Passkeys API, and 41 more. Tagged areas include Finance, Artificial Intelligence, Knowledge Graph, and Open Source.


  The robosystems-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  robosystems-ai''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: robosystems-ai Plans Pricing
  plan_count: 6
  slug: robosystems-ai-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: robosystems-ai API Rules
  rule_count: 17
  severity_counts:
    error: 9
    hint: 0
    info: 3
    warn: 5
  slug: robosystems-ai-rules
score:
  band: exemplar
  composite: 68.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 15.1
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 62.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.75
  coverage:
    artifact_dirs: 37
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 93.6
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 66.0
    discoverability: 76.7
    operational_transparency: 28.6
  previous_composite: 67.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 44
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/robosystems-ai/robosystems-ai-2026-11-03T142350.png
security:
- kind: authentication
  name: robosystems-ai Authentication
  slug: robosystems-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: robosystems-ai Domain Security
  slug: robosystems-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: robosystems-ai Vulnerability Disclosure
  slug: robosystems-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: authentication
  slug: robosystems-ai-authentication
- name: passkey-management
  slug: robosystems-ai-passkey-management
- name: password-reset
  slug: robosystems-ai-password-reset
slug: robosystems-ai
tags:
- Finance
- Artificial Intelligence
- Knowledge Graph
- Open Source
website: https://robosystems.ai/
---
