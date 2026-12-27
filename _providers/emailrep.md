---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: EmailRep Agentic Access
  operation_count: 98
  slug: emailrep-agentic-access
  summary_line: 98 operations · 48 acting
api_count: 1
apis:
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The BinExplode API from EmailRep — 2 operation(s) for binexplode.
  name: EmailRep Bin Explode API
  phrasing_intents:
  - id: postScan
    intent: Explode a binary file
    question: How do I start a binary explosion on a file?
  - id: getScan
    intent: Get a binary explosion's results
    question: Where do I get the results of a binexplode?
  phrasing_ops: 2
  slug: emailrep-binexplode-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The DLP release requests API from EmailRep — 4 operation(s) for dlp release requests.
  name: EmailRep DLP release requests API
  phrasing_intents:
  - id: v0ListDLPReleaseRequests
    intent: List DLP release requests
    question: Which blocked messages have DLP release requests awaiting review?
  - id: v0GetDLPReleaseRequest
    intent: Get one DLP release request
    question: How do I look up a single DLP release request by ID?
  - id: v0ApproveDLPReleaseRequest
    intent: Approve a DLP release request
    question: How do I release a blocked message that a sender asked about?
  - id: v0DenyDLPReleaseRequest
    intent: Deny a DLP release request
    question: How do I decline a sender's request to release a blocked message?
  phrasing_ops: 4
  slug: emailrep-dlp-release-requests-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Email Bombs API from EmailRep — 3 operation(s) for email bombs.
  name: EmailRep Email Bombs API
  phrasing_intents:
  - id: listEmailBombs
    intent: List email bombs
    question: Which mailboxes are currently under an email bomb?
  - id: createEmailBomb
    intent: Mark a mailbox as an email bomb
    question: How do I mark a time range on a mailbox as an email bomb?
  - id: getEmailBomb
    intent: Get an email bomb
    question: What are the start and end times of a specific email bomb?
  - id: dismissEmailBomb
    intent: Dismiss an email bomb
    question: How do I mark an email bomb as reviewed?
  phrasing_ops: 4
  slug: emailrep-email-bombs-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Enrichment API from EmailRep — 1 operation(s) for enrichment.
  name: EmailRep Enrichment API
  phrasing_intents:
  - id: linkAnalysisEvaluate
    intent: Analyze a link for malicious content
    question: Is this URL a phishing link?
  phrasing_ops: 1
  slug: emailrep-enrichment-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Events in the audit log API from EmailRep — 3 operation(s) for events in the audit log.
  name: EmailRep Events in the audit log API
  phrasing_intents:
  - id: listEventsInAuditLog
    intent: List audit log events
    question: Who changed what in the Sublime platform recently?
  - id: listEventTypesForAuditLog
    intent: List audit log event types
    question: Which event types are recorded in the audit log?
  - id: getEventFromAuditLog
    intent: Get an audit log event
    question: Can I look up one audit log event by its ID?
  phrasing_ops: 3
  slug: emailrep-events-in-the-audit-log-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Export API from EmailRep — 4 operation(s) for export.
  name: EmailRep Export API
  phrasing_intents:
  - id: v0ListMessageExportJobs
    intent: List message export jobs
    question: Which message export jobs have I run?
  - id: v0ExportDashboardHandler
    intent: Export a dashboard report
    question: How do I export flagged messages as a CSV report?
  - id: v0EstimateDashboardExportSize
    intent: Estimate a dashboard export size
    question: How big will my dashboard export be before I run it?
  - id: v0DeleteMessageExportJob
    intent: Delete a message export job
    question: Can I delete an old message export job?
  - id: v0GetMessageExportJob
    intent: Get a message export job
    question: Has my message export finished?
  phrasing_ops: 5
  slug: emailrep-export-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Hunt Jobs API from EmailRep — 3 operation(s) for hunt jobs.
  name: EmailRep Hunt Jobs API
  phrasing_intents:
  - id: startHuntJob
    intent: Start a hunt job
    question: How do I start a hunt job to find flagged messages in a time range?
  - id: getHuntJob
    intent: Get a hunt job
    question: What status is a hunt job in?
  - id: getHuntJobResults
    intent: Get a hunt job's results
    question: What messages did a hunt job find?
  phrasing_ops: 3
  slug: emailrep-hunt-jobs-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Lists API from EmailRep — 4 operation(s) for lists.
  name: EmailRep Lists API
  phrasing_intents:
  - id: getLists
    intent: List lists of a given type
    question: Which lists of a certain type exist in my account?
  - id: createList
    intent: Create a suppression list
    question: How do I create a list to hold email addresses I never want to send to?
  - id: deleteList
    intent: Delete a suppression list
    question: How do I drop a suppression list I no longer use?
  - id: getList
    intent: Get a list
    question: What is the description of a specific list?
  - id: patchList
    intent: Update a list's description
    question: Can I change the description of an existing list?
  - id: getListEntries
    intent: List all entries in a list
    question: What entries are in a particular list?
  - id: setListEntries
    intent: Replace all entries in a list
    question: How do I overwrite every entry in a list with a new set?
  - id: deleteListEntry
    intent: Remove a string from a list
    question: How do I remove a string from a list?
  phrasing_ops: 10
  slug: emailrep-lists-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Live flow API from EmailRep — 1 operation(s) for live flow.
  name: EmailRep Live flow API
  phrasing_intents:
  - id: analyzeRawMessageLiveFlow
    intent: Process a raw email message
    question: How do I feed a raw eml into the live flow for analysis?
  phrasing_ops: 1
  slug: emailrep-live-flow-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Mailboxes API from EmailRep — 1 operation(s) for mailboxes.
  name: EmailRep Mailboxes API
  phrasing_intents:
  - id: listMailboxes
    intent: List mailboxes
    question: Which email mailboxes do I have access to?
  phrasing_ops: 1
  slug: emailrep-mailboxes-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Message Groups API from EmailRep — 18 operation(s) for message groups.
  name: EmailRep Message Groups API
  phrasing_intents:
  - id: listMessageGroups
    intent: List flagged email message groups
    question: Which email message groups have been flagged as phishing?
  - id: dismissMultipleMessageGroups
    intent: Dismiss several message groups
    question: How do I dismiss a batch of flagged message groups?
  - id: huntMessageGroups
    intent: Hunt message groups with MQL (deprecated)
    question: Can I still use MQL to hunt message groups?
  - id: getHuntResults
    intent: Get results of a hunt (deprecated)
    question: Can I still fetch hunt results by task ID?
  - id: graymailMultipleMessageGroups
    intent: Move several message groups to graymail
    question: How do I mark a batch of message groups as graymail?
  - id: moveToSpamMultipleMessageGroups
    intent: Move several message groups to spam
    question: How do I send a batch of message groups to spam?
  - id: quarantineMultipleMessageGroups
    intent: Quarantine several message groups
    question: How do I quarantine a batch of message groups?
  - id: restoreMultipleMessageGroups
    intent: Restore several message groups
    question: How do I restore a batch of message groups from trash?
  phrasing_ops: 18
  slug: emailrep-message-groups-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Messages API from EmailRep — 19 operation(s) for messages.
  name: EmailRep Messages API
  phrasing_intents:
  - id: analyzeMessage
    intent: Analyze a raw message with rules
    question: Can I analyze an inbound email with my active detection rules?
  - id: getMessageAttachmentImageRaw
    intent: Render an attachment image from raw bytes
    question: How do I render an attachment image from its raw base64 bytes?
  - id: attackScoreForRawMessage
    intent: Score an attack on a raw message
    question: What attack score does a raw email message get?
  - id: createMessage
    intent: Create a message from a raw message
    question: How do I import a raw email into Sublime as a message?
  - id: getMessageCanonicalGroupActionState
    intent: Get manual action state for a message group
    question: What manual actions have been taken on a group of messages?
  - id: getMessage
    intent: Retrieve a message
    question: How do I fetch a message by its ID?
  - id: actionMessage
    intent: Take an action on a single message
    question: How do I move a single message to spam or quarantine?
  - id: analyzeMessageByID
    intent: Analyze a message for threats
    question: Can I test a message against my detection rules?
  phrasing_ops: 19
  slug: emailrep-messages-api
- baseURL: https://emailrep.io
  baseurl_source: spec
  description: Report email addresses as malicious so the reputation graph picks up the signal.
  name: EmailRep Reports API
  phrasing_intents:
  - id: reportEmail
    intent: Report a malicious email address
    question: How do I flag an email address as phishing or spam?
  phrasing_ops: 1
  slug: emailrep-reports-api
- baseURL: https://emailrep.io
  baseurl_source: spec
  description: Query email address reputation and threat-intelligence signals.
  name: EmailRep Reputation API
  phrasing_intents:
  - id: queryEmailReputation
    intent: Check an email address's reputation
    question: Is this email address suspicious or a spam trap?
  phrasing_ops: 1
  slug: emailrep-reputation-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Roles API from EmailRep — 1 operation(s) for roles.
  name: EmailRep Roles API
  phrasing_intents:
  - id: assignRoleToUser
    intent: Assign a role to a user
    question: How do I give a user a role in the organization?
  phrasing_ops: 1
  slug: emailrep-roles-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Rules API from EmailRep — 7 operation(s) for rules.
  name: EmailRep Rules API
  phrasing_intents:
  - id: listRules
    intent: List detection rules
    question: Which detection rules are in my feed?
  - id: createRule
    intent: Create a detection rule
    question: How do I create a new detection rule?
  - id: listRuleHistory
    intent: List rule history across the feed
    question: What has happened to my rules across the feed over time?
  - id: validateRule
    intent: Validate a rule before creating it
    question: Can I check a rule's MQL and YAML fields before saving it?
  - id: deleteRule
    intent: Delete a detection rule
    question: How do I permanently remove a rule?
  - id: getRule
    intent: Get a detection rule
    question: What source and severity does a specific rule have?
  - id: updateRule
    intent: Update a detection rule
    question: How do I change the source of an existing rule?
  - id: activateRule
    intent: Activate a detection rule
    question: How do I turn a rule on?
  phrasing_ops: 10
  slug: emailrep-rules-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The SCIM API from EmailRep — 8 operation(s) for scim.
  name: EmailRep SCIM API
  phrasing_intents:
  - id: listSCIMResourceTypes
    intent: List SCIM resource types
    question: Which resource types does SCIM support for provisioning users and groups?
  - id: getSCIMResourceType
    intent: Get a SCIM resource type
    question: What does one SCIM resource type definition contain?
  - id: listSCIMSchemas
    intent: List SCIM schemas
    question: Which SCIM schemas are available for users and groups?
  - id: getSCIMSchema
    intent: Get a SCIM schema
    question: What attributes does a particular SCIM schema define?
  - id: getSCIMServiceProviderConfig
    intent: Get SCIM service provider config
    question: What SCIM capabilities does the service provider advertise?
  - id: listSCIMUsers
    intent: List SCIM users
    question: How do I provision users into Sublime through SCIM?
  - id: createSCIMUser
    intent: Provision a user via SCIM
    question: How do I provision a new user into Sublime through SCIM?
  - id: deleteSCIMUser
    intent: Delete a SCIM user
    question: How do I deprovision a user from Sublime through SCIM?
  phrasing_ops: 12
  slug: emailrep-scim-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The Tasks API from EmailRep — 1 operation(s) for tasks.
  name: EmailRep Tasks API
  phrasing_intents:
  - id: getTask
    intent: Get a task
    question: How do I look up a single task by its ID?
  phrasing_ops: 1
  slug: emailrep-tasks-api
- baseURL_template: '{scheme}://{server}'
  baseurl_source: spec_template
  description: The User Reports API from EmailRep — 1 operation(s) for user reports.
  name: EmailRep User Reports API
  phrasing_intents:
  - id: listUserReports
    intent: List user reports
    question: Which users have reported a message as spam?
  phrasing_ops: 1
  slug: emailrep-user-reports-api
arazzos:
- description: Query an email's reputation and, when the signals show it is malicious, report it back into the reputation graph.
  name: EmailRep Screen and Report Malicious Sender
  slug: emailrep-screen-and-report-malicious-workflow
- description: Pull a human-readable reputation summary for an inbound sender and escalate low-reputation, spoofable senders by reporting them.
  name: EmailRep Triage Inbound Sender
  slug: emailrep-triage-inbound-sender-workflow
- description: Confirm an email's domain resolves and is deliverable before reporting it, so junk addresses never pollute the reputation graph.
  name: EmailRep Verify Before Report
  slug: emailrep-verify-before-report-workflow
artifact_total: 52
collections:
- collection_type: postman
  name: EmailRep API
  slug: postman-emailrep-api
- collection_type: open
  name: EmailRep API
  slug: open-emailrep-api
- collection_type: open
  name: EmailRep Reports API
  slug: open-emailrep-reports-api
- collection_type: open
  name: EmailRep Reports Reputation API
  slug: open-emailrep-reputation-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/sublime-security/emailrep.io/issues
- group: agent
  href: https://artifacts.apis.io/emailrep/agentic-access/emailrep-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emailrep-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/emailrep/security/emailrep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emailrep-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/emailrep/authentication/emailrep-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emailrep-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/emailrep/overview
- group: design
  href: https://artifacts.apis.io/emailrep/arazzo/emailrep-screen-and-report-malicious-workflow.yml
  title: EmailRep Screen and Report Malicious Sender
  type: Arazzo
  url: arazzo/emailrep-screen-and-report-malicious-workflow.yml
- group: design
  href: https://artifacts.apis.io/emailrep/arazzo/emailrep-triage-inbound-sender-workflow.yml
  title: EmailRep Triage Inbound Sender
  type: Arazzo
  url: arazzo/emailrep-triage-inbound-sender-workflow.yml
- group: design
  href: https://artifacts.apis.io/emailrep/arazzo/emailrep-verify-before-report-workflow.yml
  title: EmailRep Verify Before Report
  type: Arazzo
  url: arazzo/emailrep-verify-before-report-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://emailrep.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sublime.security/reference/emailrep-introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sublime.security/reference/emailrep-introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/sublime-security/emailrep.io#simple-usage
- group: start
  title: ''
  type: SignUp
  url: https://emailrep.io/key
- group: commercial
  title: ''
  type: Pricing
  url: https://emailrep.io/key
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sublimesecurity.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sublimesecurity.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.sublimesecurity.com
- group: operate
  title: ''
  type: Support
  url: https://emailrep.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sublime-security
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/sublime-security/emailrep.io
- group: other
  title: ''
  type: Operator
  url: https://sublimesecurity.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sublime-security
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: Sublime Platform
  type: Tools
  url: https://github.com/sublime-security/sublime-platform
- group: build
  title: Sublime Rules
  type: Tools
  url: https://github.com/sublime-security/sublime-rules
- group: build
  title: Sublime CLI
  type: Tools
  url: https://github.com/sublime-security/sublime-cli
- group: build
  title: OpenCTI Connectors
  type: Tools
  url: https://github.com/sublime-security/connectors
- group: build
  title: MQL VS Code Extension
  type: Tools
  url: https://github.com/sublime-security/mql-vscode
- group: build
  title: ICS Phishing Toolkit
  type: Tools
  url: https://github.com/sublime-security/ics-phishing-toolkit
- group: build
  title: Strelka File Scanning
  type: Tools
  url: https://github.com/sublime-security/strelka
- group: learn
  title: Detection Engineering Workshop
  type: Tutorials
  url: https://github.com/sublime-security/detection-workshop
- group: commercial
  href: https://artifacts.apis.io/emailrep/plans/emailrep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emailrep-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/emailrep/rate-limits/emailrep-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emailrep-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/emailrep/finops/emailrep-finops.yml
  title: ''
  type: FinOps
  url: finops/emailrep-finops.yml
- group: design
  href: https://artifacts.apis.io/emailrep/vocabulary/emailrep-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emailrep-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/emailrep/rules/emailrep-spectral-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/emailrep-spectral-rules.yml
- group: docs
  href: https://artifacts.apis.io/emailrep/json-schema/api-email-reputation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/api-email-reputation-schema.json
- group: docs
  href: https://artifacts.apis.io/emailrep/json-schema/api-email-reputation-details-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/api-email-reputation-details-schema.json
- group: docs
  href: https://artifacts.apis.io/emailrep/json-schema/api-report-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/api-report-request-schema.json
- group: docs
  href: https://artifacts.apis.io/emailrep/json-schema/api-report-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/api-report-response-schema.json
- group: design
  href: https://artifacts.apis.io/emailrep/json-structure/api-email-reputation-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/api-email-reputation-structure.json
- group: design
  href: https://artifacts.apis.io/emailrep/json-structure/api-email-reputation-details-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/api-email-reputation-details-structure.json
- group: design
  href: https://artifacts.apis.io/emailrep/json-structure/api-report-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/api-report-request-structure.json
- group: design
  href: https://artifacts.apis.io/emailrep/json-structure/api-report-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/api-report-response-structure.json
- group: design
  href: https://artifacts.apis.io/emailrep/json-ld/emailrep-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emailrep-api-context.jsonld
- group: build
  href: https://artifacts.apis.io/emailrep/examples/api-email-reputation-example.json
  title: ''
  type: Examples
  url: examples/api-email-reputation-example.json
- group: build
  href: https://artifacts.apis.io/emailrep/examples/api-email-reputation-details-example.json
  title: ''
  type: Examples
  url: examples/api-email-reputation-details-example.json
- group: build
  href: https://artifacts.apis.io/emailrep/examples/api-report-request-example.json
  title: ''
  type: Examples
  url: examples/api-report-request-example.json
- group: build
  href: https://artifacts.apis.io/emailrep/examples/api-report-response-example.json
  title: ''
  type: Examples
  url: examples/api-report-response-example.json
- group: build
  href: https://artifacts.apis.io/emailrep/packages/emailrep-packages.yml
  title: ''
  type: Packages
  url: packages/emailrep-packages.yml
- group: build
  href: https://artifacts.apis.io/emailrep/packages/emailrep-packages.yml
  title: ''
  type: SDKs
  url: packages/emailrep-packages.yml
- group: build
  href: https://artifacts.apis.io/emailrep/cli/emailrep-cli.yml
  title: ''
  type: CLI
  url: cli/emailrep-cli.yml
- group: agent
  href: https://artifacts.apis.io/emailrep/mcp/emailrep-mcp.yml
  title: Sublime Security documentation MCP server (exposes the EmailRep Alpha API spec)
  type: MCPServer
  url: mcp/emailrep-mcp.yml
- group: build
  href: https://artifacts.apis.io/emailrep/mcp/emailrep-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/emailrep-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/emailrep/llms/emailrep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emailrep-llms.txt
- group: design
  href: https://artifacts.apis.io/emailrep/conventions/emailrep-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emailrep-conventions.yml
- group: design
  href: https://artifacts.apis.io/emailrep/errors/emailrep-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emailrep-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emailrep/lifecycle/emailrep-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emailrep-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/emailrep/conformance/emailrep-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emailrep-conformance.yml
- group: design
  href: https://artifacts.apis.io/emailrep/data-model/emailrep-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emailrep-data-model.yml
- group: auth
  href: https://artifacts.apis.io/emailrep/security/emailrep-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/emailrep-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/emailrep/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/emailrep/overlays/emailrep-reputation-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emailrep-reputation-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emailrep/overlays/emailrep-reports-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emailrep-reports-api-overlay.yaml
created: '2026-05-28'
description: EmailRep is an email address reputation and threat-intelligence API operated by Sublime Security, Inc. It crawls and enriches data across social media profiles, professional networking sites, dark-web credential leaks, data breaches, phishing kits, phishing emails, spam lists, open mail relays, spam traps, domain age and reputation, and email-deliverability signals to predict the risk associated with any email address. The free, JSON-over-HTTP REST API returns a `reputation`, a `suspicious` flag, a `references` count, and a detailed signal block (blacklisted, malicious_activity, credentials_leaked, data_breach, domain_reputation, deliverable, spoofable, profiles, and more). A POST `/report` endpoint lets analysts contribute observations of malicious email behavior back into the reputation graph.
examples:
- key_count: 23
  name: Api Email Reputation Details Example
  slug: api-email-reputation-details-example
- key_count: 6
  name: Api Email Reputation Example
  slug: api-email-reputation-example
- key_count: 5
  name: Api Report Request Example
  slug: api-report-request-example
- key_count: 2
  name: Api Report Response Example
  slug: api-report-response-example
finops:
- has_sources: true
  method: derived
  name: EmailRep Finops
  primary_unit: ''
  service_category: ''
  slug: emailrep-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emailrep.png
json_schemas:
- name: EmailReputationDetails
  property_count: 23
  slug: api-email-reputation-details
- name: EmailReputation
  property_count: 6
  slug: api-email-reputation
- name: ReportRequest
  property_count: 5
  slug: api-report-request
- name: ReportResponse
  property_count: 2
  slug: api-report-response
json_structures:
- name: Api Email Reputation Details Structure
  property_count: 23
  slug: api-email-reputation-details-structure
- name: Api Email Reputation Structure
  property_count: 6
  slug: api-email-reputation-structure
- name: Api Report Request Structure
  property_count: 5
  slug: api-report-request-structure
- name: Api Report Response Structure
  property_count: 2
  slug: api-report-response-structure
jsonld:
- class_count: 4
  name: Emailrep Api Context
  property_count: 35
  slug: emailrep-api-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.sublime.security over HTTP; 6 tools listed.
  name: Sublime Security documentation MCP server (exposes the EmailRep Alpha API spec)
  slug: sublime-security-docs
modified: '2026-08-13'
name: EmailRep
nav: Providers
network: true
overview: 'EmailRep publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Bin Explode API, DLP release requests API, Email Bombs API, and 16 more. Tagged areas include Security, Email, Email Reputation, Threat Intelligence, and Phishing.


  The EmailRep catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  EmailRep''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, and 57 more developer resources.'
plans:
- name: EmailRep Plans Pricing
  plan_count: 3
  slug: emailrep-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: EmailRep Rate Limits
  slug: emailrep-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: EmailRep — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: emailrep-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: EmailRep API Rules
  rule_count: 47
  severity_counts:
    error: 17
    hint: 0
    info: 3
    warn: 27
  slug: emailrep-spectral-rules
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.1
  coverage:
    artifact_dirs: 36
    catalog_earned: 73.0
    catalog_earned_first_party: 24.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 58.5
    contract_governance: 31.8
    contract_quality: 66.1
    developer_ergonomics: 72.7
    discoverability: 66.7
    operational_transparency: 33.3
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/emailrep/emailrep-2026-06-20T180624.png
security:
- kind: authentication
  name: EmailRep Authentication
  slug: emailrep-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: EmailRep Domain Security
  slug: emailrep-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: EmailRep Trust Center
  slug: emailrep-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Report a malicious sender to EmailRep
  slug: emailrep-report-malicious-sender
  url: https://artifacts.apis.io/emailrep/skills/emailrep-report-malicious-sender.md
- name: Screen an inbound sender with EmailRep
  slug: emailrep-screen-inbound-sender
  url: https://artifacts.apis.io/emailrep/skills/emailrep-screen-inbound-sender.md
- name: Verify an address before reporting it to EmailRep
  slug: emailrep-verify-before-report
  url: https://artifacts.apis.io/emailrep/skills/emailrep-verify-before-report.md
slug: emailrep
tags:
- Security
- Email
- Email Reputation
- Threat Intelligence
- Phishing
- Fraud Prevention
- Anti-Abuse
- Deliverability
- Risk Scoring
- Public APIs
website: https://emailrep.io
---
