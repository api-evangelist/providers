---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 103
  human_in_the_loop: 0
  name: Happyrobot Agentic Access
  operation_count: 213
  slug: happyrobot-agentic-access
  summary_line: 213 operations · 103 acting
api_count: 2
apis:
- description: Happyrobot's first-party remote MCP server for building and governing workflows — 26 published tools plus 5 MCP prompts, served over Streamable HTTP and protected by OAuth 2.0 (scope mcp:full, RFC 972
  name: Happyrobot Workflows MCP Server
  slug: happyrobot-workflows-mcp-server
- description: 'First-party remote MCP server over the customer''s Twin database — 9 published tools covering schema introspection, paginated reads, table creation, row insert/update/delete, table drop, and arbitrary '
  name: Happyrobot Twin MCP Server
  slug: happyrobot-twin-mcp-server
- description: A hosted documentation-search MCP server on the docs host, discovered via RFC 9728 protected-resource metadata at https://docs.happyrobot.ai/.well-known/oauth-protected-resource. It advertises a singl
  name: Happyrobot Docs MCP Server
  slug: happyrobot-docs-mcp-server
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Adversarial Suites API from Happyrobot — 8 operation(s) for adversarial suites.
  name: Happyrobot Adversarial Suites API
  phrasing_intents:
  - id: getNodesByNodeIdAdversarialSuites
    intent: List adversarial suites for a node
    question: Which adversarial suites exist for a given node?
  - id: postNodesByNodeIdAdversarialSuites
    intent: Create an adversarial suite
    question: How do I generate adversarial tests for a node automatically?
  - id: getAdversarialSuitesBySuiteId
    intent: Get an adversarial suite
    question: What model and timeout does an adversarial suite use?
  - id: patchAdversarialSuitesBySuiteId
    intent: Update an adversarial suite
    question: Can I change the adversarial model used by a suite?
  - id: deleteAdversarialSuitesBySuiteId
    intent: Delete an adversarial suite
    question: How do I delete an adversarial suite?
  - id: postAdversarialSuitesBySuiteIdGenerate
    intent: Generate adversarial tests for a suite
    question: How do I auto-generate the individual adversarial tests in a suite?
  - id: postAdversarialSuitesBySuiteIdGenerateGraph
    intent: Generate a workflow graph for a suite
    question: Can I visualize the test paths in an adversarial suite as a workflow graph?
  - id: postAdversarialSuitesBySuiteIdRun
    intent: Run an adversarial suite
    question: How do I execute all tests in an adversarial suite?
  phrasing_ops: 11
  slug: happyrobot-adversarial-suites-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Adversarial Tests API from Happyrobot — 8 operation(s) for adversarial tests.
  name: Happyrobot Adversarial Tests API
  phrasing_intents:
  - id: getNodesByNodeIdAdversarialTests
    intent: List adversarial tests for a node
    question: Which adversarial tests are defined for a given agent node?
  - id: postNodesByNodeIdAdversarialTests
    intent: Create an adversarial test for a node
    question: How do I add a new adversarial test to an agent node?
  - id: postNodesByNodeIdAdversarialTestsFolders
    intent: Create an adversarial folder for a node
    question: How do I organize adversarial tests into folders for an agent node?
  - id: getAdversarialTestsByTestId
    intent: Get an adversarial test
    question: What prompt and settings does a specific adversarial test use?
  - id: patchAdversarialTestsByTestId
    intent: Update an adversarial test
    question: Can I change the prompt or timeout of an existing adversarial test?
  - id: deleteAdversarialTestsByTestId
    intent: Delete an adversarial test
    question: How do I delete an adversarial test?
  - id: postAdversarialTestsByTestIdRun
    intent: Run an adversarial test
    question: How do I execute an adversarial test against a model version?
  - id: getAdversarialTestsByTestIdRuns
    intent: List adversarial test runs
    question: What runs have been executed against an adversarial test?
  phrasing_ops: 11
  slug: happyrobot-adversarial-tests-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The API Keys API from Happyrobot — 1 operation(s) for api keys.
  name: Happyrobot API Keys API
  phrasing_intents:
  - id: getApiKeyDescribe
    intent: Describe the API key I'm using
    question: Which API key is my current request authenticated with?
  phrasing_ops: 1
  slug: happyrobot-api-keys-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Apps API from Happyrobot — 1 operation(s) for apps.
  name: Happyrobot Apps API
  phrasing_intents:
  - id: postAppsByAppSlugDuplicate
    intent: Duplicate a managed custom app
    question: Can I copy a managed Next.js app with its source code and env vars?
  phrasing_ops: 1
  slug: happyrobot-apps-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Artifacts API from Happyrobot — 1 operation(s) for artifacts.
  name: Happyrobot Artifacts API
  phrasing_intents:
  - id: postArtifactsResolve
    intent: Get download URLs for S3 artifacts
    question: How do I get a presigned link to download an artifact from S3?
  phrasing_ops: 1
  slug: happyrobot-artifacts-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Audits API from Happyrobot — 8 operation(s) for audits.
  name: Happyrobot Audits API
  phrasing_intents:
  - id: getWorkflowsByWorkflowIdAuditsNorthstars
    intent: List northstar audit pass rates
    question: What pass rate does each northstar criterion have for a workflow?
  - id: getWorkflowsByWorkflowIdAuditsNorthstarsByNorthstarIdRemarks
    intent: List remarks for one northstar criterion
    question: What remarks exist for a single northstar criterion?
  - id: getWorkflowsByWorkflowIdAuditsRemarks
    intent: List behavioral audit remarks
    question: Which behavioral remarks have been made across all northstar criteria?
  - id: getWorkflowsByWorkflowIdAuditsNodeErrors
    intent: List node execution errors
    question: Which nodes in a workflow failed to execute?
  - id: getWorkflowsByWorkflowIdAuditsStats
    intent: Get aggregate audit stats for the live version
    question: What are the aggregate audit statistics for the live workflow version?
  - id: getWorkflowsByWorkflowIdAuditsVersions
    intent: List audited workflow versions
    question: Which versions of a workflow have audit data?
  - id: getAuditRemarksByAuditRemarkId
    intent: Get a behavioral audit remark
    question: What grade and correction does a behavioral audit remark have?
  - id: postAuditRemarksByAuditRemarkIdFeedback
    intent: Like or dislike an audit remark
    question: Can I thumbs up an audit remark so it becomes a northstar example?
  phrasing_ops: 10
  slug: happyrobot-audits-api
- baseURL: https://platform.happyrobot.ai/api/v1
  baseurl_source: contract
  description: The Billing API from Happyrobot — 4 operation(s) for billing.
  name: Happyrobot Billing API
  phrasing_intents:
  - id: getUsage
    intent: Get usage for an organization
    question: How much has my organization used across all products?
  - id: getBillingUsageTotals
    intent: Get total usage for an org
    question: What is my organization's total usage between two dates?
  - id: getBillingUsageDetails
    intent: Get usage by use case
    question: Which use cases consumed the most in my org?
  - id: getBillingUsageCredits
    intent: Get credit consumption by workflow
    question: How are my credits being consumed by workflow?
  phrasing_ops: 4
  slug: happyrobot-billing-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Chat API from Happyrobot — 7 operation(s) for chat.
  name: Happyrobot Chat API
  phrasing_intents:
  - id: postChatTokens
    intent: Generate a JWT for browser chat
    question: How does the browser get a scoped JWT to send chat messages?
  - id: postChatSessions
    intent: Start a chat session
    question: How do I open a new chat session for a workflow?
  - id: postChatSessionsByIdMessages
    intent: Send a message to a chat session
    question: How do I send a user message to the AI agent?
  - id: postChatSessionsByIdClose
    intent: Close a chat session
    question: How do I end a chat session so the AI stops?
  - id: getChatSessionsByIdHistory
    intent: Get a chat session's message history
    question: How do I reload the chat history after a page refresh?
  - id: getChatUploadPresigned
    intent: Get a presigned URL for file uploads
    question: How do I upload a file from the browser directly to S3?
  - id: postChatUploadComplete
    intent: Register an uploaded file artifact
    question: How do I tell the chat system an uploaded file is ready?
  phrasing_ops: 7
  slug: happyrobot-chat-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Contacts API from Happyrobot — 5 operation(s) for contacts.
  name: Happyrobot Contacts API
  phrasing_intents:
  - id: getContactsResolve
    intent: Look up a contact by identifier
    question: How do I find a contact when I only have their phone number or email?
  - id: getContacts
    intent: List contacts
    question: Which contacts exist in my organization?
  - id: getContactsByContactId
    intent: Get a contact with interaction and memory counts
    question: How many interactions and memories does a particular contact have?
  - id: getContactsByContactIdInteractions
    intent: List a contact's communication events
    question: What has been communicated with a contact?
  - id: getContactsByContactIdMemories
    intent: List a contact's memories
    question: What memories does the AI have stored about a contact?
  phrasing_ops: 5
  slug: happyrobot-contacts-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Custom Evals API from Happyrobot — 8 operation(s) for custom evals.
  name: Happyrobot Custom Evals API
  phrasing_intents:
  - id: getNodesByNodeIdCustomEvals
    intent: List a prompt node's custom evals
    question: Which custom evals have been written for a prompt node?
  - id: postNodesByNodeIdCustomEvals
    intent: Create a custom eval for a prompt node
    question: How do I write a custom eval that judges a prompt node's responses?
  - id: getNodesByNodeIdCustomEvalsTools
    intent: List tools available for custom evals
    question: What tools can I list in a custom eval's expected tool calls?
  - id: getNodesByNodeIdCustomEvalsDefaultVariables
    intent: Get default variables for custom evals
    question: What default variables are available when running custom evals on a node?
  - id: postNodesByNodeIdCustomEvalsExtractFromRun
    intent: Build a custom eval from a run
    question: Can I turn a past run into a custom eval automatically?
  - id: postNodesByNodeIdCustomEvalsFolders
    intent: Create a folder for custom evals
    question: How do I organize custom evals under a folder on a prompt node?
  - id: getCustomEvalsByEvalId
    intent: Get a custom eval
    question: What test messages and expected response does a custom eval have?
  - id: patchCustomEvalsByEvalId
    intent: Update a custom eval
    question: Can I change the expected response on an existing custom eval?
  phrasing_ops: 11
  slug: happyrobot-custom-evals-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Events API from Happyrobot — 1 operation(s) for events.
  name: Happyrobot Events API
  phrasing_intents:
  - id: getEventsByEventIdConfigSchema
    intent: Get an event's configuration schema
    question: What fields does an event expect before I create a node for it?
  phrasing_ops: 1
  slug: happyrobot-events-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Integration Resources API from Happyrobot — 15 operation(s) for integration resources.
  name: Happyrobot Integration Resources API
  phrasing_intents:
  - id: getIntegrationsWhatsappMessageTemplates
    intent: List approved WhatsApp message templates
    question: Which WhatsApp message templates have been approved for my account?
  - id: getIntegrationsWhatsappBusinesses
    intent: List WhatsApp businesses
    question: What WhatsApp businesses are linked to my credentials?
  - id: getIntegrationsWhatsappBusinessAccounts
    intent: List WhatsApp business accounts for a business
    question: What WhatsApp business accounts exist under a given WhatsApp business?
  - id: getIntegrationsWhatsappPhoneNumbers
    intent: List WhatsApp phone numbers for a business account
    question: Which WhatsApp phone numbers are available for a business account?
  - id: getIntegrationsSlackChannels
    intent: List accessible Slack channels
    question: Which Slack channels can I post messages to with my credentials?
  - id: getIntegrationsSlackUsers
    intent: List accessible Slack users
    question: Who are the Slack users my credentials can see?
  - id: getIntegrationsGoogleSheetsSpreadsheets
    intent: List accessible Google Sheets spreadsheets
    question: Which Google Sheets spreadsheets can I access with my credentials?
  - id: getIntegrationsGoogleSheetsWorksheets
    intent: List worksheets in a Google Sheets spreadsheet
    question: What worksheets (tabs) are in a Google Sheets spreadsheet?
  phrasing_ops: 15
  slug: happyrobot-integration-resources-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Integrations API from Happyrobot — 4 operation(s) for integrations.
  name: Happyrobot Integrations API
  phrasing_intents:
  - id: getIntegrations
    intent: List available integrations
    question: Which integrations are available for my organization?
  - id: getIntegrationsCategories
    intent: List integration categories and providers
    question: What categories of integrations exist, and which providers are in each?
  - id: getIntegrationsByIntegrationId
    intent: Get one integration
    question: What events and credentials does a specific integration have?
  - id: postIntegrationsByIntegrationIdCreateCredential
    intent: Create a credential for an integration
    question: How do I connect a new account to a form-based integration?
  phrasing_ops: 4
  slug: happyrobot-integrations-api
- baseURL: https://platform.happyrobot.ai/api/v1
  baseurl_source: contract
  description: The Issues API from Happyrobot — 3 operation(s) for issues.
  name: Happyrobot Issues API
  phrasing_intents:
  - id: getIssues
    intent: List all quality issues
    question: What quality issues have been flagged across my organization?
  - id: getWorkflowsByWorkflowIdIssues
    intent: List a workflow's quality issues
    question: Which quality issues were raised against a particular workflow?
  - id: patchIssuesByIssueId
    intent: Update a quality issue's status
    question: How do I mark a quality issue as resolved?
  phrasing_ops: 3
  slug: happyrobot-issues-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Knowledge Bases API from Happyrobot — 6 operation(s) for knowledge bases.
  name: Happyrobot Knowledge Bases API
  phrasing_intents:
  - id: getKnowledgeBases
    intent: List knowledge bases
    question: Which knowledge bases exist in my organization?
  - id: postKnowledgeBases
    intent: Create a knowledge base
    question: How do I create a new knowledge base for our documentation?
  - id: getKnowledgeBasesByKbIdFiles
    intent: List files in a knowledge base
    question: Which files are in a particular knowledge base?
  - id: postKnowledgeBasesByKbIdUploadUrls
    intent: Get upload URLs for a knowledge base
    question: How do I upload files into a knowledge base before chunking?
  - id: postKnowledgeBasesByKbIdTriggerChunking
    intent: Trigger chunking for a knowledge base
    question: How do I start generating embeddings for files in a knowledge base?
  - id: deleteKnowledgeBasesByKbId
    intent: Delete a knowledge base
    question: Can I delete a whole knowledge base and its files?
  - id: deleteKnowledgeBasesByKbIdFilesByFileId
    intent: Delete a file from a knowledge base
    question: How do I remove one file from a knowledge base?
  phrasing_ops: 7
  slug: happyrobot-knowledge-bases-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The MCP Servers API from Happyrobot — 3 operation(s) for mcp servers.
  name: Happyrobot MCP Servers API
  phrasing_intents:
  - id: getMcp
    intent: List MCP servers
    question: Which MCP servers are connected to my organization?
  - id: postMcp
    intent: Connect an MCP server
    question: How do I connect my MCP server to Happyrobot?
  - id: postMcpByMcpIdRefresh
    intent: Refresh an MCP server's tools
    question: How do I refresh the tools on an MCP server I already connected?
  - id: getMcpAuthorizedOrgs
    intent: List organizations an MCP token is authorized on
    question: Which organizations is my MCP token authorized to act on?
  phrasing_ops: 4
  slug: happyrobot-mcp-servers-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Messages API from Happyrobot — 1 operation(s) for messages.
  name: Happyrobot Messages API
  phrasing_intents:
  - id: getMessagesByMessageIdFlags
    intent: List flags on a message
    question: What issues have been flagged on a particular message?
  - id: postMessagesByMessageIdFlags
    intent: Flag a message as an issue
    question: How do I report a problem with a message?
  phrasing_ops: 2
  slug: happyrobot-messages-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Northstars API from Happyrobot — 9 operation(s) for northstars.
  name: Happyrobot Northstars API
  phrasing_intents:
  - id: getNodesByNodeIdNorthstars
    intent: List northstars for a prompt node
    question: Which northstars have been set for a prompt node?
  - id: postNodesByNodeIdNorthstars
    intent: Create a northstar for a prompt node
    question: How do I add a new northstar evaluation criterion to a prompt node?
  - id: postNodesByNodeIdNorthstarsGenerate
    intent: Generate northstars for a prompt node with AI
    question: Can AI generate northstars for a prompt node from its expected behaviors?
  - id: patchNodesByNodeIdNorthstarsBatchToggle
    intent: Enable or disable all northstars of a prompt node
    question: Can I switch off every northstar on a prompt node at once?
  - id: postNodesByNodeIdNorthstarsIterate
    intent: Rewrite northstars to reflect prompt changes
    question: How do I rewrite existing northstars to match recent changes to a prompt?
  - id: postNodesByNodeIdNorthstarsAssessCoverage
    intent: Assess northstar coverage of a prompt node
    question: How well do my northstars cover a prompt's expected behaviors?
  - id: postNodesByNodeIdNorthstarsFolders
    intent: Create a folder for a prompt node's northstars
    question: How do I organize northstars into folders for a prompt node?
  - id: getNorthstarsByNorthstarId
    intent: Get a northstar by ID
    question: What category and examples does a specific northstar have?
  phrasing_ops: 13
  slug: happyrobot-northstars-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Organization API from Happyrobot — 2 operation(s) for organization.
  name: Happyrobot Organization API
  phrasing_intents:
  - id: getOrg
    intent: Get my organization's details
    question: What basic information does Happyrobot hold about my organization?
  - id: postOrgMembers
    intent: Invite a member to my organization
    question: How do I invite a teammate to my organization by email?
  - id: deleteOrgMembers
    intent: Remove a member from my organization
    question: How do I remove someone from my organization?
  phrasing_ops: 3
  slug: happyrobot-organization-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Phone Numbers API from Happyrobot — 10 operation(s) for phone numbers.
  name: Happyrobot Phone Numbers API
  phrasing_intents:
  - id: getPhoneNumbers
    intent: List phone numbers
    question: Which phone numbers does my organization have, including Twilio, Telnyx and SIP trunk numbers?
  - id: postPhoneNumbers
    intent: Purchase a phone number
    question: How do I buy a new phone number from Twilio or Telnyx?
  - id: postPhoneNumbersValidateTollFreeNumbers
    intent: Check toll-free numbers for TextAgent
    question: Can I validate a batch of toll-free numbers for TextAgent SMS?
  - id: deletePhoneNumbersTollfreeVerificationByVerificationSid
    intent: Delete a toll-free verification
    question: How do I cancel a toll-free verification request?
  - id: postPhoneNumbersFreeUpNumber
    intent: Free up a phone number
    question: How do I remove a phone number from all workflows?
  - id: postPhoneNumbersDeleteNumber
    intent: Delete a phone number
    question: How do I permanently delete a phone number?
  - id: getPhoneNumbersUsage
    intent: Get phone number usage
    question: How much has a phone number been used across workflows?
  - id: postPhoneNumbersRemoveFromWorkflow
    intent: Remove a number from a workflow version
    question: How do I take a phone number off a workflow that is not live?
  phrasing_ops: 12
  slug: happyrobot-phone-numbers-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Realtime API from Happyrobot — 1 operation(s) for realtime.
  name: Happyrobot Realtime API
  phrasing_intents:
  - id: postRealtimeTokens
    intent: Create a token for browser realtime
    question: How does a browser connect to the realtime server with a scoped JWT?
  phrasing_ops: 1
  slug: happyrobot-realtime-api
- baseURL: https://platform.happyrobot.ai/api/v1
  baseurl_source: contract
  description: The Runs API from Happyrobot — 12 operation(s) for runs.
  name: Happyrobot Runs API
  phrasing_intents:
  - id: getUseCasesByUseCaseIdRuns
    intent: List runs for a use case (deprecated)
    question: How do I list the runs of a use case with the older deprecated endpoint?
  - id: getRuns
    intent: List my organization's runs
    question: Which runs have I added variables to in my organization?
  - id: getRunsByRunId
    intent: Get a run and its events
    question: What events and session outputs happened in a specific run?
  - id: getRunsByRunIdRecordings
    intent: Get a run's recordings
    question: Where can I download the recordings from a run?
  - id: getRuns
    intent: List runs for a use case (legacy)
    question: How do I list runs that belong to a use case?
  - id: postRunsByRunIdCancel
    intent: Cancel a running or scheduled run
    question: How do I stop a run that is still running or scheduled?
  - id: getRunsByRunIdSessions
    intent: List the sessions of a run
    question: What sessions happened in a run, in order?
  - id: getRunsByRunIdNodes
    intent: List nodes executed in a run
    question: Which nodes ran in a run and in what order?
  phrasing_ops: 12
  slug: happyrobot-runs-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Sessions API from Happyrobot — 4 operation(s) for sessions.
  name: Happyrobot Sessions API
  phrasing_intents:
  - id: getSessions
    intent: List sessions by caller ID
    question: Which sessions were handled by a particular phone number?
  - id: getSessionsBySessionIdStream
    intent: Stream a session's messages in real time
    question: Can I get a live stream of messages from one session?
  - id: getSessionsBySessionId
    intent: Get a session's metadata
    question: What metadata is stored for a single session?
  - id: getSessionsBySessionIdMessages
    intent: List the messages in a session
    question: What did the agent and customer say in a session?
  phrasing_ops: 4
  slug: happyrobot-sessions-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Signals API from Happyrobot — 4 operation(s) for signals.
  name: Happyrobot Signals API
  phrasing_intents:
  - id: getSignalsKeys
    intent: List custom signal keys
    question: Which custom signal keys are configured for my nodes?
  - id: postSignalsKeys
    intent: Add a custom signal key to a node
    question: How do I add a new custom signal key to a node?
  - id: deleteSignalsKeys
    intent: Remove a custom signal key from a node
    question: How do I remove a custom signal key from a node?
  - id: postSignals
    intent: Publish an immediate signal
    question: How do I send a signal to the internal signal service right away?
  - id: postSignalsScheduledSignals
    intent: Schedule a delayed signal
    question: How do I schedule a signal to be sent later?
  - id: patchSignalsScheduledSignalsByScheduledSignalId
    intent: Update a scheduled signal
    question: How do I change the delay or payload of a scheduled signal?
  - id: deleteSignalsScheduledSignalsByScheduledSignalId
    intent: Cancel a scheduled signal
    question: How do I cancel a scheduled signal?
  phrasing_ops: 7
  slug: happyrobot-signals-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The SIP Trunks API from Happyrobot — 4 operation(s) for sip trunks.
  name: Happyrobot SIP Trunks API
  phrasing_intents:
  - id: getSipTrunks
    intent: List SIP trunks
    question: Which SIP trunks does my organization have?
  - id: postSipTrunks
    intent: Create a SIP trunk
    question: How do I add a new SIP trunk for inbound and outbound calls?
  - id: getSipTrunksOptions
    intent: Get SIP trunk options for the UI
    question: What trunk numbers and names can I choose from when creating a SIP trunk?
  - id: postSipTrunksBulk
    intent: Create several SIP trunks from one config
    question: Can I create many SIP trunks at once from a shared configuration?
  - id: getSipTrunksById
    intent: Get one SIP trunk
    question: What are the settings of a specific SIP trunk?
  - id: putSipTrunksById
    intent: Update a SIP trunk
    question: Can I change the allowed addresses on an existing SIP trunk?
  - id: deleteSipTrunksById
    intent: Delete a SIP trunk
    question: How do I remove a SIP trunk I no longer use?
  phrasing_ops: 7
  slug: happyrobot-sip-trunks-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Twin API from Happyrobot — 6 operation(s) for twin.
  name: Happyrobot Twin API
  phrasing_intents:
  - id: getTwinSchema
    intent: Get the Twin database schema
    question: What tables and columns does the Twin database schema define?
  - id: postTwinTables
    intent: Create a Twin table
    question: How do I create a new table in the Twin database?
  - id: getTwinTablesByTableName
    intent: Get data from a Twin table
    question: How do I read rows from a Twin table?
  - id: deleteTwinTablesByTableName
    intent: Drop a Twin table
    question: How do I drop a Twin table?
  - id: postTwinTablesByTableNameRows
    intent: Insert a row into a Twin table
    question: How do I insert a row into a Twin table?
  - id: patchTwinTablesByTableNameRows
    intent: Update a row in a Twin table
    question: How do I update a single row in a Twin table?
  - id: deleteTwinTablesByTableNameRows
    intent: Delete rows from a Twin table
    question: How do I delete specific rows from a Twin table?
  - id: postTwinSql
    intent: Run SQL on the Twin database
    question: Can I run raw SQL against the Twin database?
  phrasing_ops: 9
  slug: happyrobot-twin-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Use Cases API from Happyrobot — 1 operation(s) for use cases.
  name: Happyrobot Use Cases API
  phrasing_intents:
  - id: getUseCases
    intent: List use cases
    question: What use cases exist for my organization and which is live?
  - id: getUseCases
    intent: List use cases
    question: What use cases does my organization have?
  - id: getUseCasesByUseCaseId
    intent: Get a use case by ID
    question: How do I look up one use case by its ID?
  phrasing_ops: 3
  slug: happyrobot-use-cases-api
- baseURL: https://platform.happyrobot.ai/api/v1
  baseurl_source: contract
  description: The Versions API from Happyrobot — 16 operation(s) for versions.
  name: Happyrobot Versions API
  phrasing_intents:
  - id: getVersions
    intent: List workflow versions for a use case
    question: Which workflow versions exist for a given use case?
  - id: getVersionsByVersionId
    intent: Get a workflow version by ID
    question: How do I fetch a single workflow version by its ID?
  - id: getVersionsByVersionId
    intent: Get a version with node counts and events
    question: Can I see how many nodes a version has and what action types it uses?
  - id: patchVersionsByVersionId
    intent: Rename or redescribe a workflow version
    question: How do I change the name or description of a workflow version?
  - id: postVersionsByVersionIdFork
    intent: Copy a workflow version
    question: How do I make a copy of a workflow version to edit?
  - id: postVersionsByVersionIdPublish
    intent: Publish a workflow version live
    question: How do I make a workflow version live?
  - id: postVersionsByVersionIdLock
    intent: Lock a workflow version against edits
    question: How do I prevent further edits to a workflow version?
  - id: postVersionsByVersionIdUnlock
    intent: Unlock a workflow version for edits
    question: How do I edit a workflow version that is currently live?
  phrasing_ops: 20
  slug: happyrobot-versions-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Voice API from Happyrobot — 1 operation(s) for voice.
  name: Happyrobot Voice API
  phrasing_intents:
  - id: postVoiceTokens
    intent: Generate a token for a browser voice call
    question: How does a browser join a voice call with an AI agent?
  phrasing_ops: 1
  slug: happyrobot-voice-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Workflow Folders API from Happyrobot — 2 operation(s) for workflow folders.
  name: Happyrobot Workflow Folders API
  phrasing_intents:
  - id: getWorkflowFolders
    intent: List workflow folders
    question: Which workflow folders exist in my organization?
  - id: postWorkflowFolders
    intent: Create a workflow folder
    question: How do I create a new folder for my workflows?
  - id: getWorkflowFoldersByFolderId
    intent: Get a workflow folder
    question: What is the name of a particular workflow folder?
  - id: putWorkflowFoldersByFolderId
    intent: Rename a workflow folder
    question: How do I rename an existing workflow folder?
  - id: deleteWorkflowFoldersByFolderId
    intent: Delete a workflow folder
    question: How do I delete a workflow folder?
  phrasing_ops: 5
  slug: happyrobot-workflow-folders-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Workflow Variables API from Happyrobot — 2 operation(s) for workflow variables.
  name: Happyrobot Workflow Variables API
  phrasing_intents:
  - id: getWorkflowsByWorkflowIdVariables
    intent: List a workflow's variables
    question: What variables are set on a workflow?
  - id: postWorkflowsByWorkflowIdVariables
    intent: Create a workflow variable
    question: How do I add a new variable to a workflow?
  - id: patchWorkflowsByWorkflowIdVariablesByVariableId
    intent: Update a workflow variable
    question: Can I change just the staging value of a workflow variable?
  - id: deleteWorkflowsByWorkflowIdVariablesByVariableId
    intent: Delete a workflow variable
    question: How do I permanently remove a variable from a workflow?
  phrasing_ops: 4
  slug: happyrobot-workflow-variables-api
- baseURL: https://platform.happyrobot.ai/api/v2
  baseurl_source: declared
  description: The Workflows API from Happyrobot — 10 operation(s) for workflows.
  name: Happyrobot Workflows API
  phrasing_intents:
  - id: getWorkflows
    intent: List workflows
    question: Which workflows exist in my organization?
  - id: postWorkflows
    intent: Create a new workflow
    question: How do I create a new workflow from a template?
  - id: getWorkflowsByWorkflowId
    intent: Get a workflow
    question: What is the latest version of a workflow?
  - id: patchWorkflowsByWorkflowId
    intent: Update a workflow's metadata
    question: Can I rename a workflow or move it to a folder?
  - id: deleteWorkflowsByWorkflowId
    intent: Delete a workflow
    question: How do I delete a workflow?
  - id: getWorkflowsByWorkflowIdVersions
    intent: List a workflow's versions
    question: What versions exist for a workflow?
  - id: getWorkflowsTemplates
    intent: List workflow templates
    question: What workflow templates are available?
  - id: postWorkflowsByWorkflowIdDuplicate
    intent: Duplicate a workflow
    question: How do I copy a workflow with all its nodes?
  phrasing_ops: 14
  slug: happyrobot-workflows-api
artifact_total: 53
asyncapis:
- description: ''
  name: Happyrobot Events
  slug: happyrobot-events
collections:
- collection_type: open
  name: Happyrobot Platform API
  slug: open-happyrobot-platform-v1
- collection_type: open
  name: Happyrobot Public API
  slug: open-happyrobot-public-api
common:
- group: other
  href: https://artifacts.apis.io/happyrobot/capabilities/happyrobot-capability-edges.yml
  title: Happyrobot Business Capability Map
  type: CapabilityMap
  url: capabilities/happyrobot-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.happyrobot.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.happyrobot.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.happyrobot.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.happyrobot.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.happyrobot.ai/getting_started
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.happyrobot.ai/general/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.happyrobot.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.happyrobot.ai/login
- group: company
  title: ''
  type: Blog
  url: https://www.happyrobot.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.happyrobot.ai/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.happyrobot.ai/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.happyrobot.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/happyrobot-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.happyrobot.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.happyrobot.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://www.happyrobot.ai/product/security-and-reliability
- group: auth
  title: ''
  type: Security
  url: https://happyrobot.ai/.well-known/security.txt
- group: build
  href: https://artifacts.apis.io/happyrobot/packages/happyrobot-packages.yml
  title: ''
  type: Packages
  url: packages/happyrobot-packages.yml
- group: build
  href: https://artifacts.apis.io/happyrobot/packages/happyrobot-packages.yml
  title: ''
  type: SDKs
  url: packages/happyrobot-packages.yml
- group: agent
  href: https://artifacts.apis.io/happyrobot/well-known/happyrobot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/happyrobot-well-known.yml
- group: auth
  href: https://artifacts.apis.io/happyrobot/well-known/happyrobot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/happyrobot-security.txt
- group: other
  href: https://artifacts.apis.io/happyrobot/well-known/happyrobot-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/happyrobot-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/happyrobot/authentication/happyrobot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/happyrobot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/happyrobot/scopes/happyrobot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/happyrobot-scopes.yml
- group: design
  href: https://artifacts.apis.io/happyrobot/conventions/happyrobot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/happyrobot-conventions.yml
- group: design
  href: https://artifacts.apis.io/happyrobot/errors/happyrobot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/happyrobot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/happyrobot/lifecycle/happyrobot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/happyrobot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/happyrobot/conformance/happyrobot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/happyrobot-conformance.yml
- group: auth
  href: https://artifacts.apis.io/happyrobot/security/happyrobot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/happyrobot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/happyrobot/security/happyrobot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/happyrobot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/happyrobot/security/happyrobot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/happyrobot-trust-center.yml
- group: start
  href: https://artifacts.apis.io/happyrobot/sandbox/happyrobot-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/happyrobot-sandbox.yml
- group: design
  href: https://artifacts.apis.io/happyrobot/data-model/happyrobot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/happyrobot-data-model.yml
- group: design
  href: https://artifacts.apis.io/happyrobot/asyncapi/happyrobot-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/happyrobot-events.yml
- group: agent
  href: https://artifacts.apis.io/happyrobot/mcp/happyrobot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/happyrobot-mcp.yml
- group: build
  href: https://artifacts.apis.io/happyrobot/mcp/happyrobot-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/happyrobot-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/happyrobot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/happyrobot/agentic-access/happyrobot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/happyrobot-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/happyrobot/llms/happyrobot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/happyrobot-llms.txt
- group: design
  href: https://artifacts.apis.io/happyrobot/components/happyrobot-components.yml
  title: ''
  type: Components
  url: components/happyrobot-components.yml
- group: other
  href: https://artifacts.apis.io/happyrobot/overlays/happyrobot-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/happyrobot-public-api-overlay.yaml
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.platform.happyrobot.ai/workflows/mcp
- group: other
  href: https://artifacts.apis.io/happyrobot/compliance/happyrobot-compliance.yml
  title: ''
  type: Attestations
  url: compliance/happyrobot-compliance.yml
created: '2026-08-01'
description: HappyRobot is an AI orchestration platform — "the AI operating system for the real economy" — that lets enterprises build, govern and deploy AI agents ("AI workers") into operational workflows across logistics, freight brokerage, 3PL, utilities, airlines, finance, insurance, manufacturing, retail and telecom. Agents place and answer phone calls, send and receive email, SMS, WhatsApp and chat, read and write to TMS/ERP systems, and execute multi-step workflows built as node graphs in a visual builder. The Happyrobot Public API (v2) exposes 205 operations across 32 resource families — workflows, versions and nodes, runs, sessions and messages, contacts and memories, knowledge bases, phone numbers and SIP trunks, integrations, chat and voice tokens, signals, billing, plus a full agent-governance surface (audits, northstars, custom evals, adversarial tests and suites). Authentication is a bearer API key scoped to an organization and an environment; the platform additionally runs
  an Auth0 OIDC tenant for human sign-in and an OAuth 2.0 authorization server for its MCP surface.
image: https://happyrobot.b-cdn.net/HappyRobot_HeroLoop_v01%20(00184)%201-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.platform.happyrobot.ai; 35 tools listed.
  name: Happyrobot MCP Server
  slug: happyrobot-mcp-yml
- description: ''
  name: Happyrobot MCP Server
  slug: mcp
modified: '2026-08-01'
name: Happyrobot
nav: Providers
network: true
overview: 'Happyrobot publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Adversarial Suites API, Adversarial Tests API, API Keys API, and 32 more. Tagged areas include AI Agents, Agent Orchestration, Voice AI, Conversational AI, and Logistics.


  The Happyrobot catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Happyrobot''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, support, and 37 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Happyrobot API Rules
  rule_count: 54
  severity_counts:
    error: 35
    hint: 0
    info: 6
    warn: 13
  slug: happyrobot-rules
scopes:
- name: Happyrobot Scopes
  scope_count: 8
  slug: happyrobot-scopes
  summary_line: 8 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.03
      facet: regulatory
      mean: 17.9
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 43.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.73
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 33.0
    contract_governance: 31.8
    contract_quality: 55.5
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/happyrobot/happyrobot-2026-08-07T165946.png
security:
- kind: authentication
  name: Happyrobot Authentication
  slug: happyrobot-authentication
  summary_line: http/apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Happyrobot Domain Security
  slug: happyrobot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Happyrobot Vulnerability Disclosure
  slug: happyrobot-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Happyrobot Trust Center
  slug: happyrobot-trust-center
  summary_line: SOC 2 Type II, GDPR, HIPAA, EU AI Act, NIST CSF, DORA
skill_count: 6
skills:
- name: Author, test and publish a workflow version
  slug: happyrobot-author-and-publish-a-workflow
  url: https://artifacts.apis.io/happyrobot/skills/happyrobot-author-and-publish-a-workflow.md
- name: Embed a browser chat session without exposing the API key
  slug: happyrobot-embed-browser-chat
  url: https://artifacts.apis.io/happyrobot/skills/happyrobot-embed-browser-chat.md
- name: Evaluate and red-team an agent node before shipping it
  slug: happyrobot-evaluate-and-red-team-an-agent
  url: https://artifacts.apis.io/happyrobot/skills/happyrobot-evaluate-and-red-team-an-agent.md
- name: Provision a phone number and attach it to a workflow
  slug: happyrobot-provision-inbound-telephony
  url: https://artifacts.apis.io/happyrobot/skills/happyrobot-provision-inbound-telephony.md
- name: Explore and query the Twin database safely
  slug: happyrobot-query-the-twin-database
  url: https://artifacts.apis.io/happyrobot/skills/happyrobot-query-the-twin-database.md
- name: Trigger a workflow run and monitor it to completion
  slug: happyrobot-trigger-and-monitor-a-run
  url: https://artifacts.apis.io/happyrobot/skills/happyrobot-trigger-and-monitor-a-run.md
slug: happyrobot
tags:
- AI Agents
- Agent Orchestration
- Voice AI
- Conversational AI
- Logistics
- Freight
- Supply Chain
- Workflow Automation
- Contact Center
- Telephony
- MCP
- Agent-Native
- Agent Governance
- Enterprise Automation
website: https://www.happyrobot.ai/
---
