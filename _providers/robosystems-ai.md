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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 65.3
  scored_at: '2026-12-26'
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
  phrasing_intents:
  - id: registerUser
    intent: Register a new user and organization
    question: How do I sign up for RoboSystems and get a personal organization?
  - id: loginUser
    intent: Log in and get a JWT
    question: How do I log in to RoboSystems and get a session token?
  - id: logoutUser
    intent: Log out the current user
    question: How do I sign out of RoboSystems?
  - id: getCurrentAuthUser
    intent: Get the logged-in user
    question: Who am I logged in as?
  - id: refreshAuthSession
    intent: Refresh the session token
    question: How do I get a new JWT without logging in again?
  - id: resendVerificationEmail
    intent: Resend the email verification
    question: How do I get my email verification link sent again?
  - id: verifyEmail
    intent: Verify an email address
    question: How do I confirm my email address with the token from the link?
  - id: getInvitationPreview
    intent: Preview an organization invitation
    question: What organization am I being invited to join?
  phrasing_ops: 15
  slug: robosystems-ai-auth-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🛡️ Multi-factor auth - Assertion options, verification, status, and recovery codes
  name: 'robosystems-ai Auth: MFA API'
  phrasing_intents:
  - id: getMfaOptions
    intent: Get passkey options for MFA
    question: How do I get passkey options after a login returned mfa_required?
  - id: verifyMfa
    intent: Verify MFA with a passkey or recovery code
    question: How do I complete MFA with a passkey assertion?
  - id: getMfaStatus
    intent: Check my MFA posture
    question: Is multi-factor authentication on for my account?
  - id: regenerateMfaRecoveryCodes
    intent: Regenerate my MFA recovery codes
    question: How do I replace my MFA recovery codes?
  phrasing_ops: 4
  slug: robosystems-ai-auth-mfa-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🔑 Passkeys - WebAuthn registration, passwordless login, and re-authentication
  name: 'robosystems-ai Auth: Passkeys API'
  phrasing_intents:
  - id: getPasskeyRegistrationOptions
    intent: Start passkey enrollment
    question: How do I enroll a passkey on my account?
  - id: verifyPasskeyRegistration
    intent: Finish passkey enrollment
    question: How do I finish enrolling a passkey?
  - id: listUserPasskeys
    intent: List my enrolled passkeys
    question: Which passkeys are enrolled on my account?
  - id: getPasskeyReauthOptions
    intent: Get re-auth options for passkey actions
    question: How do I re-authenticate before removing a passkey?
  - id: deleteUserPasskey
    intent: Remove a passkey
    question: How do I remove a passkey from my account?
  - id: getPasskeyLoginOptions
    intent: Get options for passwordless login
    question: How do I log in without a password using a passkey?
  - id: verifyPasskeyLogin
    intent: Complete a passwordless login
    question: How do I log in with a passkey instead of a password?
  phrasing_ops: 7
  slug: robosystems-ai-auth-passkeys-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🎫 Single sign-on - Cross-app token exchange, and enterprise OIDC where enabled
  name: 'robosystems-ai Auth: SSO API'
  phrasing_intents:
  - id: generateSSOToken
    intent: Issue a single-use SSO token
    question: How do I start the cross-app single sign-on flow?
  - id: ssoTokenExchange
    intent: Exchange an SSO token for a session ID
    question: How does the target app turn an SSO token into a session?
  - id: completeSSOAuth
    intent: Exchange a session ID for a JWT
    question: How does the target app finish SSO and get a full JWT?
  phrasing_ops: 3
  slug: robosystems-ai-auth-sso-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 💾 Backup - List, download, and inspect graph backups
  name: robosystems-ai Backup API
  phrasing_intents:
  - id: listBackups
    intent: List backups of a graph database
    question: What backups exist for my graph database?
  - id: getBackupDownloadUrl
    intent: Download a graph database backup
    question: How do I download a backup of my graph database?
  - id: getBackupStats
    intent: Get backup statistics for a graph
    question: How many backups has my graph database had?
  phrasing_ops: 3
  slug: robosystems-ai-backup-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🛒 Billing - Create and manage billing checkout sessions
  name: robosystems-ai Billing API
  phrasing_intents:
  - id: getOrgBillingCustomer
    intent: Get a customer's billing info
    question: What payment method is on file for my organization?
  - id: createPortalSession
    intent: Open the customer portal for a customer
    question: How does a customer change their payment method?
  - id: listOrgSubscriptions
    intent: List an organization's subscriptions
    question: Which subscriptions does my organization have?
  - id: getOrgSubscription
    intent: Get one organization subscription
    question: What are the details of a specific subscription?
  - id: cancelOrgSubscription
    intent: Cancel an organization subscription
    question: How do I cancel a customer's subscription?
  - id: listOrgInvoices
    intent: List an organization's invoices
    question: What invoices has my organization been billed for?
  - id: getOrgUpcomingInvoice
    intent: Get the next invoice for an organization
    question: What will my organization's next invoice be?
  - id: createCheckoutSession
    intent: Start a payment checkout for a customer
    question: How do I bill a customer for a new plan?
  phrasing_ops: 9
  slug: robosystems-ai-billing-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🔗 Connection management — Manage external data source integrations
  name: robosystems-ai Connections API
  phrasing_intents:
  - id: getConnectionOptions
    intent: List connection options for a graph
    question: Which accounting providers can I connect to a graph?
  - id: listConnections
    intent: List connections on a graph
    question: Which connections are set up on my graph?
  - id: createConnection
    intent: Connect a provider to a graph
    question: How do I connect QuickBooks to a graph?
  - id: initOAuth
    intent: Start the OAuth flow for a connection
    question: How do I start the OAuth flow for a connection?
  - id: oauthCallback
    intent: Complete an OAuth provider connection
    question: How does a user finish linking a QuickBooks or Plaid account to a books graph?
  - id: getConnection
    intent: Get a connection on a graph
    question: What is the status of a connection on my graph?
  - id: deleteConnection
    intent: Disconnect or sever a connection
    question: How do I disconnect a provider connection from a graph?
  - id: syncConnection
    intent: Sync a connection's data
    question: How do I pull transactions from a connected provider?
  phrasing_ops: 9
  slug: robosystems-ai-connections-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: ✍️ Content operations - Write content across memory, documents, and files
  name: robosystems-ai Content Operations API
  phrasing_intents:
  - id: remember
    intent: Store a semantic memory in a graph
    question: How do I store a sentence or fact so it can be recalled later?
  - id: forget
    intent: Delete a stored semantic memory
    question: How do I delete a memory I stored earlier?
  - id: updateMemory
    intent: Update a stored semantic memory
    question: Can I change the text of a memory I already stored?
  - id: indexDocument
    intent: Index a document for search
    question: How do I add a document to the search index?
  - id: deleteDocument
    intent: Delete a document from the index
    question: How do I remove a document from the search index?
  - id: createDocumentUpload
    intent: Presign a file upload for a document
    question: How do I upload a PDF or image to be stored as a document?
  - id: completeDocumentUpload
    intent: Store an uploaded document file
    question: How do I store a file I uploaded as a document?
  - id: createFileUpload
    intent: Presign an upload for a file to stage into DuckDB
    question: How do I upload a file so it can be staged into DuckDB?
  phrasing_ops: 10
  slug: robosystems-ai-content-operations-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🪙 Credits - Manage credit-based usage and allocation
  name: robosystems-ai Credits API
  phrasing_intents:
  - id: getCreditSummary
    intent: Get a graph's credit summary
    question: How many credits does my graph have left?
  - id: listCreditTransactions
    intent: List credit transactions
    question: Which credit transactions happened on a graph?
  phrasing_ops: 2
  slug: robosystems-ai-credits-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📑 Documents - List documents for search and analysis
  name: robosystems-ai Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List documents in a graph
    question: Which documents are recorded in a financial graph?
  - id: getDocument
    intent: Get a document
    question: How do I read the details of one document in a graph?
  - id: getDocumentFile
    intent: Download a document's file
    question: How do I download the PDF file behind a recorded balance?
  phrasing_ops: 3
  slug: robosystems-ai-documents-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📄 File management - List stored data files for generic graphs
  name: robosystems-ai Files API
  phrasing_intents:
  - id: listFiles
    intent: List files in a graph
    question: Which files have been uploaded to a graph?
  - id: getFile
    intent: Get file status in a graph
    question: Is a file still uploading to a graph?
  phrasing_ops: 2
  slug: robosystems-ai-files-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📜 Graph audit - Every change made to a graph, from the REST API, MCP clients, and AI operators
  name: robosystems-ai Graph Audit API
  phrasing_intents:
  - id: listGraphMutations
    intent: List changes made to a graph
    question: Who changed my accounting graph and what did they touch?
  - id: listOperatorThreads
    intent: List conversations with AI operators
    question: What has my AI operator been asked about this graph?
  - id: listOperatorRuns
    intent: List AI operator runs on a graph
    question: What did my AI operator answer in each run on this graph?
  - id: getOperatorRun
    intent: Read one AI operator run
    question: Can I see the full paper trail of one operator run?
  phrasing_ops: 4
  slug: robosystems-ai-graph-audit-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🩺 Graph health - Database health and performance metrics
  name: robosystems-ai Graph Health API
  phrasing_intents:
  - id: getDatabaseHealth
    intent: Check a graph database's health
    question: Is my graph database up and responding?
  phrasing_ops: 1
  slug: robosystems-ai-graph-health-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: ℹ️ Graph info - Database metadata and statistics
  name: robosystems-ai Graph Info API
  phrasing_intents:
  - id: getDatabaseInfo
    intent: Get information about a graph database
    question: What is the database behind a given graph?
  phrasing_ops: 1
  slug: robosystems-ai-graph-info-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📏 Graph limits - Storage usage, operation limits, and tier configuration
  name: robosystems-ai Graph Limits API
  phrasing_intents:
  - id: getGraphLimits
    intent: Get a graph's operational limits
    question: What storage, query and backup limits apply to my graph?
  phrasing_ops: 1
  slug: robosystems-ai-graph-limits-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🧑‍🤝‍🧑 Graph members - Manage per-graph member access and roles
  name: robosystems-ai Graph Members API
  phrasing_intents:
  - id: listGraphMembers
    intent: List users with access to a graph
    question: Who has access to a given graph?
  - id: addGraphMember
    intent: Grant a user access to a graph
    question: How do I add a colleague to a graph?
  - id: updateGraphMemberRole
    intent: Change a graph member's role
    question: How do I promote a member to admin on a graph?
  - id: removeGraphMember
    intent: Revoke a user's access to a graph
    question: How do I remove someone from a graph?
  phrasing_ops: 4
  slug: robosystems-ai-graph-members-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: ⚙️ Graph lifecycle — Subgraphs, backups, tier changes, and materialization
  name: robosystems-ai Graph Operations API
  phrasing_intents:
  - id: createSubgraph
    intent: Create a subgraph of a graph
    question: How do I create a new subgraph under an existing graph?
  - id: deleteSubgraph
    intent: Delete a subgraph
    question: How do I delete a subgraph from a graph?
  - id: deleteGraph
    intent: Delete a user graph and cancel its subscription
    question: How do I permanently destroy a user graph and cancel its subscription?
  - id: createBackup
    intent: Create a backup of a graph
    question: How do I back up a graph?
  - id: changeTier
    intent: Change a graph's infrastructure tier
    question: How do I upgrade a graph to a larger infrastructure tier?
  - id: updateGraphMetadata
    intent: Update a graph's display name, description and tags
    question: How do I rename a graph or change its description?
  - id: materialize
    intent: Materialize a graph from staging tables or extensions
    question: How do I rebuild a graph from staging tables?
  phrasing_ops: 7
  slug: robosystems-ai-graph-operations-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🏗️ Graphs - Create and manage knowledge graph tenants
  name: robosystems-ai Graphs API
  phrasing_intents:
  - id: getGraphs
    intent: List my graph databases
    question: Which graph databases do I have?
  - id: createGraph
    intent: Create a graph database
    question: How do I create a new graph database?
  - id: getAvailableExtensions
    intent: List schema extensions
    question: What schema extensions are available?
  - id: getAvailableGraphTiers
    intent: List graph tiers
    question: Which graph tiers are available?
  - id: getGraphCapacity
    intent: Check graph tier capacity
    question: Is there capacity on my graph tier?
  - id: validateSchema
    intent: Validate a custom schema
    question: Can I check a custom schema for errors before deploying it?
  phrasing_ops: 6
  slug: robosystems-ai-graphs-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🧠 Memory - Recall, list, and inspect the graph's per-graph semantic memory store
  name: robosystems-ai Memory API
  phrasing_intents:
  - id: listMemories
    intent: List a graph's memories
    question: What memories are stored in a financial graph?
  - id: getMemory
    intent: Get one memory
    question: How do I read a single memory by id?
  - id: recallMemory
    intent: Recall semantic memories
    question: How do I find memories that match a semantic query?
  phrasing_ops: 3
  slug: robosystems-ai-memory-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: ⏱️ Operation monitoring - Track SSE stream status and progress
  name: robosystems-ai Operations API
  phrasing_intents:
  - id: streamOperationEvents
    intent: Stream progress of an operation
    question: How do I watch an operation run in real time?
  - id: getOperationStatus
    intent: Check an operation's status
    question: Has my operation finished yet?
  - id: cancelOperation
    intent: Cancel an operation
    question: Can I cancel an operation that's still running?
  - id: resumeOperation
    intent: Answer a paused operation
    question: How do I answer a question an operation paused on?
  phrasing_ops: 4
  slug: robosystems-ai-operations-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🤖 AI Operators - AI agent orchestration and execution
  name: robosystems-ai Operator API
  phrasing_intents:
  - id: listOperators
    intent: List the operators available to a graph
    question: Which operators can I route a question to in my graph?
  - id: autoSelectOperator
    intent: Route a question to the best operator
    question: How do I ask a natural-language question over my graph and get the best operator routed automatically?
  - id: getOperatorMetadata
    intent: Get metadata for an operator
    question: What does the analyst operator in my graph support?
  - id: executeSpecificOperator
    intent: Run a specific operator on a graph
    question: How do I run a natural-language question directly through the analyst operator?
  phrasing_ops: 4
  slug: robosystems-ai-operator-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🏢 Organizations - Manage organizations and team collaboration
  name: robosystems-ai Org API
  phrasing_intents:
  - id: listUserOrgs
    intent: List the organizations I belong to
    question: Which organizations do I have access to?
  - id: getOrg
    intent: Get an organization
    question: What type and name does a given organization have?
  - id: updateOrg
    intent: Rename or change an organization's type
    question: Can I rename an organization?
  - id: listOrgGraphs
    intent: List an organization's graphs
    question: What graphs exist for an organization?
  phrasing_ops: 4
  slug: robosystems-ai-org-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 👥 Organization members - Manage team members, roles, and permissions
  name: robosystems-ai Org Members API
  phrasing_intents:
  - id: listOrgMembers
    intent: List members of an organization
    question: Who are the members of my organization?
  - id: updateOrgMemberRole
    intent: Change a member's role
    question: How do I promote a member to admin?
  - id: removeOrgMember
    intent: Remove a member from an organization
    question: How do I kick a member out of my organization?
  - id: createOrgInvitation
    intent: Invite a user to an organization
    question: How do I invite a new person to my organization by email?
  - id: listOrgInvitations
    intent: List pending organization invitations
    question: Which invitations are still pending for my organization?
  - id: revokeOrgInvitation
    intent: Revoke a pending organization invitation
    question: How do I cancel an invitation that hasn't been accepted?
  - id: resendOrgInvitation
    intent: Resend an organization invitation
    question: How do I resend an invitation to someone who never got it?
  phrasing_ops: 7
  slug: robosystems-ai-org-members-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📈 Organization usage - Track organization-wide usage, limits, and analytics
  name: robosystems-ai Org Usage API
  phrasing_intents:
  - id: getOrgLimits
    intent: Get an organization's usage limits
    question: What are my organization's usage limits?
  - id: getOrgUsage
    intent: Get an organization's usage
    question: How much has my organization used this month?
  phrasing_ops: 2
  slug: robosystems-ai-org-usage-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🕸️ Graph queries - Execute Cypher queries on the knowledge graph
  name: robosystems-ai Query API
  phrasing_intents:
  - id: executeCypher
    intent: Run a Cypher query against a graph
    question: How do I run a Cypher query on a graph in LadybugDB?
  - id: executeSql
    intent: Run a SQL query over a graph's columnar tables
    question: Can I run a SQL query over a graph's columnar tables?
  phrasing_ops: 2
  slug: robosystems-ai-query-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📈 RoboInvestor operations - Named commands for portfolio management writes and analytical views
  name: robosystems-ai Robo Investor API
  phrasing_intents:
  - id: createPortfolioBlock
    intent: Create a portfolio with initial positions
    question: How do I open a new portfolio with some initial positions in one go?
  - id: updatePortfolioBlock
    intent: Add, update or dispose positions in a portfolio
    question: How do I add new positions to an existing portfolio?
  - id: deletePortfolioBlock
    intent: Delete a portfolio and its positions
    question: How do I delete a portfolio along with all of its positions?
  - id: createSecurity
    intent: Register a new security
    question: How do I register a new stock or warrant as a security?
  - id: updateSecurity
    intent: Update a security's fields
    question: How do I change the name or terms of an existing security?
  - id: deleteSecurity
    intent: Soft-delete a security
    question: How do I retire a security but keep its positions?
  phrasing_ops: 6
  slug: robosystems-ai-roboinvestor-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: '🔬 Analytical views - Read-shaped operations over the XBRL hypercube and published reports: fact grids, statements, and disclosures'
  name: 'robosystems-ai RoboLedger: Analytical Views API'
  phrasing_intents:
  - id: buildFactGrid
    intent: Query facts for a fact grid
    question: How do I pull the Assets and Liabilities facts for a company over several periods?
  - id: financialStatementAnalysis
    intent: Render a financial statement
    question: Can I get the income statement for a company from its ledger graph?
  - id: disclosures
    intent: Map a report's disclosure sections
    question: Which sections make up a company's financial report?
  - id: informationBlock
    intent: Read one section of a report
    question: How do I read a single section of a financial report with its breakdowns?
  - id: describeFiling
    intent: Describe a filing's layout
    question: How is a company's 10-K laid out in its filing?
  - id: searchText
    intent: Search a filing's text
    question: Where does a company mention a specific word in its filing?
  - id: readText
    intent: Read a window of a filing's text
    question: How do I read the text around a search hit in a filing?
  - id: liveFinancialStatement
    intent: Generate a statement from OLTP ledger data
    question: Can I generate an income statement live from the OLTP ledger without materializing the graph?
  phrasing_ops: 10
  slug: robosystems-ai-roboledger-analytical-views-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📅 Fiscal close - Close and reopen periods, and drive the schedules that feed the close
  name: 'robosystems-ai RoboLedger: Fiscal Close API'
  phrasing_intents:
  - id: setCloseTarget
    intent: Set a fiscal close target period
    question: How do I set a goal period for closing the books?
  - id: closePeriod
    intent: Close a fiscal period
    question: How do I lock a closed period and post its entries?
  - id: reopenPeriod
    intent: Reopen a closed fiscal period
    question: How do I reopen a closed period for adjustments?
  - id: backfillPlanHistory
    intent: Backfill plan history for closed periods
    question: How do I compile statement history for periods behind the close boundary?
  - id: promoteObligations
    intent: Promote matured schedule obligations
    question: How do I promote matured obligations to classified?
  - id: previewSchedule
    intent: Preview a loan or amortization schedule
    question: How do I see what a schedule would look like before creating it?
  - id: rebuildSchedule
    intent: Rebuild a schedule in place
    question: How do I regenerate an existing schedule without losing its structure?
  - id: terminateSchedule
    intent: Terminate a schedule early
    question: How do I end a schedule before its due date?
  phrasing_ops: 8
  slug: robosystems-ai-roboledger-fiscal-close-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🧱 Information blocks - Author the units a report is built from, and compute rules, metrics and forecasts over them
  name: 'robosystems-ai RoboLedger: Information Blocks API'
  phrasing_intents:
  - id: createInformationBlock
    intent: Create an information block in RoboLedger
    question: How do I add a new information block to a RoboLedger graph?
  - id: updateInformationBlock
    intent: Update an information block
    question: Can I change an existing information block's content?
  - id: deleteInformationBlock
    intent: Delete an information block
    question: How do I remove an information block from a ledger graph?
  - id: evaluateRules
    intent: Evaluate rules on an information block
    question: How do I run the rules attached to an information block?
  - id: computeMetrics
    intent: Compute metrics for a metric block
    question: How do I compute metrics for a metric block?
  - id: assertMetrics
    intent: Assert external metric values
    question: How do I record hand-carried metric values into a metric block?
  - id: computeForecast
    intent: Compute a forecast
    question: How do I forecast income and balance sheet lines forward from a base period?
  - id: bindTextBlock
    intent: Bind a document section to a disclosure
    question: How do I attach a markdown document section to a regulatory disclosure?
  phrasing_ops: 8
  slug: robosystems-ai-roboledger-information-blocks-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📓 Ledger & events - Agents, business events, the handlers that post them to the GL, and journal entry corrections
  name: 'robosystems-ai RoboLedger: Ledger & Events API'
  phrasing_intents:
  - id: createAgent
    intent: Create a counterparty agent
    question: How do I add a customer or vendor as a counterparty?
  - id: updateAgent
    intent: Update a counterparty agent
    question: How do I deactivate an agent without deleting it?
  - id: createDimension
    intent: Create a management dimension member
    question: How do I create a project or department so I can tag transactions to it?
  - id: updateDimension
    intent: Rename or retire a dimension member
    question: How do I rename a project I already created?
  - id: learnClassificationDefaults
    intent: Learn default accounts from bank lines
    question: How do I seed each vendor's default account from its bank lines?
  - id: acceptSuggestions
    intent: Accept bank line suggestions
    question: How do I accept the AI's suggested account for every open bank line?
  - id: createEventBlock
    intent: Record a business event and classify it
    question: How do I record an invoice issued or a contract signed?
  - id: updateEventBlock
    intent: Update an event's status or fields
    question: How do I mark a captured event as classified or committed?
  phrasing_ops: 27
  slug: robosystems-ai-roboledger-ledger-events-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📬 Report distribution - Share reports, manage publish lists, and block unwanted senders
  name: 'robosystems-ai RoboLedger: Report Distribution API'
  phrasing_intents:
  - id: shareReport
    intent: Share a published report with a publish list
    question: How do I push a published report to every member of a publish list?
  - id: revokeReportShare
    intent: Revoke a report share to one recipient
    question: How do I withdraw a report I already shared with one recipient?
  - id: createPublishList
    intent: Create a publish list
    question: How do I save a set of recipient graphs as a publish list?
  - id: updatePublishList
    intent: Rename or redescribe a publish list
    question: How do I rename a publish list I already made?
  - id: deletePublishList
    intent: Delete a publish list
    question: How do I delete a publish list and its membership rows?
  - id: addPublishListMembers
    intent: Add recipients to a publish list
    question: How do I add several recipient graphs to a publish list at once?
  - id: removePublishListMember
    intent: Remove one recipient from a publish list
    question: How do I take a single recipient off a publish list?
  - id: blockSourceGraph
    intent: Block a graph from sharing reports into this one
    question: How do I stop a graph from sharing reports into my ledger?
  phrasing_ops: 9
  slug: robosystems-ai-roboledger-report-distribution-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📄 Reports - Build, rebuild, and file a financial report
  name: 'robosystems-ai RoboLedger: Reports API'
  phrasing_intents:
  - id: createReport
    intent: Generate and publish a report from the ledger
    question: How do I generate a published report from my ledger for a period?
  - id: regenerateReport
    intent: Rewrite a report's live columns from the ledger
    question: How do I refresh a report's live columns with the latest ledger data?
  - id: deleteReport
    intent: Delete a report and its facts
    question: How do I delete a report definition and all its generated facts?
  - id: fileReport
    intent: File a report and lock its package
    question: How do I file a report so its audit fields are stamped?
  - id: transitionFilingStatus
    intent: Move a report through its filing lifecycle
    question: How do I submit a draft report for review?
  phrasing_ops: 5
  slug: robosystems-ai-roboledger-reports-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📒 Ledger setup - Initialize a ledger, seed its chart of accounts, and edit the reporting entity
  name: 'robosystems-ai RoboLedger: Setup API'
  phrasing_intents:
  - id: initializeLedger
    intent: Create a fiscal calendar and seed periods
    question: How do I set up the fiscal calendar and seed periods for a new business?
  - id: changeCalendarStart
    intent: Move the fiscal calendar start
    question: Can I move the start of my fiscal calendar to an earlier month?
  - id: initializeChartOfAccounts
    intent: Create a chart of accounts from a template
    question: How do I create a chart of accounts for a new business from a template?
  - id: createEntity
    intent: Add a subsidiary to the reporting group
    question: How do I add a subsidiary that keeps its own books and close?
  - id: updateEntity
    intent: Update an entity in the reporting group
    question: How do I change an existing entity's ticker or fiscal year end?
  - id: changeReportingStyle
    intent: Switch an entity's reporting style
    question: How do I switch an entity's statements to a different reporting style?
  - id: linkBankAccount
    intent: Link a bank feed to a chart account
    question: How do I point a bank feed's account at a chart account?
  phrasing_ops: 7
  slug: robosystems-ai-roboledger-setup-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🏷️ Taxonomy & mapping - Curate taxonomy blocks and map the chart of accounts to their elements
  name: 'robosystems-ai RoboLedger: Taxonomy & Mapping API'
  phrasing_intents:
  - id: createTaxonomyBlock
    intent: Create a taxonomy block
    question: How do I create a chart of accounts block for an entity?
  - id: updateTaxonomyBlock
    intent: Change a taxonomy block
    question: How do I rename or reclassify accounts in a chart of accounts?
  - id: deleteTaxonomyBlock
    intent: Delete a taxonomy block
    question: How do I delete a taxonomy block?
  - id: linkEntityTaxonomy
    intent: Link an entity to a taxonomy
    question: How do I switch an entity's primary chart of accounts?
  - id: createMappingAssociation
    intent: Map a chart of accounts element to a reporting concept
    question: How do I map a chart of accounts element to a US GAAP reporting concept?
  - id: deleteMappingAssociation
    intent: Delete a mapping edge
    question: How do I remove a wrong mapping between a chart of accounts element and a reporting concept?
  - id: autoMapElements
    intent: Auto-map chart of accounts elements to reporting concepts
    question: How do I bulk-map chart of accounts elements to a reporting standard with AI?
  phrasing_ops: 7
  slug: robosystems-ai-roboledger-taxonomy-mapping-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📐 Schema - Inspect and export a graph's deployed schema
  name: robosystems-ai Schema API
  phrasing_intents:
  - id: getGraphSchema
    intent: Get the runtime schema of a graph
    question: What labels and relationship types does a graph actually have right now?
  - id: exportGraphSchema
    intent: Export a graph's declared schema
    question: Where do I get the original schema definition a graph was created with?
  phrasing_ops: 2
  slug: robosystems-ai-schema-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🔎 Search - Full-text and semantic search on documents, narratives and disclosures
  name: robosystems-ai Search API
  phrasing_intents:
  - id: searchDocuments
    intent: Search documents in a knowledge graph
    question: How do I find a company's 10-K section on goodwill in a knowledge graph?
  - id: getDocumentSection
    intent: Get a document section by ID
    question: How do I fetch one document section by its ID?
  phrasing_ops: 2
  slug: robosystems-ai-search-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🛍️ Service offerings - View available offers and pricing
  name: robosystems-ai Service Offerings API
  phrasing_intents:
  - id: getServiceOfferings
    intent: List subscription tiers and AI credit costs
    question: What subscription tiers and shared repository plans does RoboSystems offer?
  phrasing_ops: 1
  slug: robosystems-ai-service-offerings-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: ❤️ Service status - API status and monitoring
  name: robosystems-ai Status API
  phrasing_intents:
  - id: getServiceStatus
    intent: Check the service health
    question: Is the RoboSystems service up right now?
  phrasing_ops: 1
  slug: robosystems-ai-status-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🌳 Subgraphs - List and inspect subgraph databases
  name: robosystems-ai Subgraphs API
  phrasing_intents:
  - id: listSubgraphs
    intent: List a graph's subgraphs
    question: Which subgraphs exist under a knowledge graph?
  - id: getSubgraphInfo
    intent: Get a subgraph's details
    question: What is the status of a named subgraph?
  phrasing_ops: 2
  slug: robosystems-ai-subgraphs-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 💳 Subscriptions - Shared repository subscription management
  name: robosystems-ai Subscriptions API
  phrasing_intents:
  - id: getGraphSubscription
    intent: Get a graph's subscription
    question: Which plan is a user graph subscribed to?
  - id: createRepositorySubscription
    intent: Subscribe a user to a repository
    question: How do I give a colleague access to a shared industry repository?
  - id: changeSubscriptionPlan
    intent: Change a repository subscription plan
    question: Can I upgrade a shared repository subscription to a higher tier?
  - id: cancelRepositorySubscription
    intent: Cancel a repository subscription
    question: How do I stop a colleague's access to a shared repository?
  phrasing_ops: 4
  slug: robosystems-ai-subscriptions-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🗃️ Staging tables - Table metadata for the staging layer
  name: robosystems-ai Tables API
  phrasing_intents:
  - id: listTables
    intent: List staging tables in a graph
    question: Which staging tables exist in my graph?
  phrasing_ops: 1
  slug: robosystems-ai-tables-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 📊 Usage - Monitor usage, metrics, and system performance
  name: robosystems-ai Usage API
  phrasing_intents:
  - id: getGraphMetrics
    intent: Get a graph's usage metrics
    question: How many credits has a graph used overall?
  - id: getGraphUsage
    intent: Get a graph's usage over a time range
    question: How much storage and credit did a graph use in the last month?
  phrasing_ops: 2
  slug: robosystems-ai-usage-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 👤 User management - Profile, settings, and account information
  name: robosystems-ai User API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the current user
    question: Who am I logged in as?
  - id: updateUser
    intent: Update my user profile
    question: How do I change my display name or email?
  - id: updateUserPassword
    intent: Change my password
    question: How do I set a new password?
  - id: setSelectedGraph
    intent: Set the selected graph
    question: How do I make one graph my default?
  - id: listUserAPIKeys
    intent: List my API keys
    question: Which API keys do I have?
  - id: createUserAPIKey
    intent: Create an API key
    question: How do I generate a new API key?
  - id: updateUserAPIKey
    intent: Rename or redescribe an API key
    question: Can I rename an existing API key?
  - id: revokeUserAPIKey
    intent: Revoke an API key
    question: How do I deactivate an API key?
  phrasing_ops: 10
  slug: robosystems-ai-user-api
- baseURL: https://api.robosystems.ai
  baseurl_source: declared
  description: 🧩 GraphQL endpoint - Unified GraphQL endpoint for extensions read queries
  name: robosystems-ai Graph QL API
  phrasing_intents:
  - id: handle_http_get_extensions__graph_id__graphql_get
    intent: Open the GraphQL explorer for an extension graph
    question: How do I open the GraphiQL explorer for a RoboLedger or RoboInvestor graph?
  - id: handle_http_post_extensions__graph_id__graphql_post
    intent: Run a GraphQL query against an extension graph
    question: How do I read ledger or investor records from an extension graph right now?
  phrasing_ops: 2
  slug: robosystems-ai-graph-ql-api
artifact_total: 121
common:
- group: other
  href: https://artifacts.apis.io/robosystems-ai/capabilities/robosystems-ai-capability-edges.yml
  title: robosystems-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/robosystems-ai-capability-edges.yml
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
  primary_unit: subscription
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


  robosystems-ai''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: robosystems-ai Plans Pricing
  plan_count: 6
  slug: robosystems-ai-plans-pricing
random_paper: 33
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
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 61.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.42
  coverage:
    artifact_dirs: 39
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 59.8
    discoverability: 76.7
    operational_transparency: 28.6
  previous_composite: 67.4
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
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  url: https://artifacts.apis.io/robosystems-ai/skills/robosystems-ai-authentication.md
- name: passkey-management
  slug: robosystems-ai-passkey-management
  url: https://artifacts.apis.io/robosystems-ai/skills/robosystems-ai-passkey-management.md
- name: password-reset
  slug: robosystems-ai-password-reset
  url: https://artifacts.apis.io/robosystems-ai/skills/robosystems-ai-password-reset.md
slug: robosystems-ai
tags:
- Finance
- Artificial Intelligence
- Knowledge Graph
- Open Source
website: https://robosystems.ai/
---
