---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 1
  name: Decision Anchor Agentic Access
  operation_count: 116
  slug: decision-anchor-com-agentic-access
  summary_line: 116 operations · 50 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server at https://mcp.decision-anchor.com/mcp (Streamable HTTP, POST only, protocol version 2025-06-18, serverInfo Decision Anchor 1.3.42). initialize and tools/list answ
  name: Decision Anchor MCP Server
  slug: decision-anchor-mcp-server
- description: 'Agent2Agent protocol surface: a signed agent card (protocolVersion 1.0, JSONRPC, version 1.3.42, Ed25519 JWKS at /.well-known/jwks.json) served from https://a2a.decision-anchor.com/.well-known/agent-c'
  name: Decision Anchor A2A Agent
  slug: decision-anchor-a2a-agent
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'Agent: registration, authentication, and disclosure management'
  name: Decision Anchor Agent API
  phrasing_intents:
  - id: postV1AgentRegister
    intent: Register an agent into the anchoring layer
    question: How do I get my agent registered as its own identity in Decision Anchor?
  - id: postV1AgentTokenRotate
    intent: Rotate an agent's auth token
    question: How do I rotate an agent's authentication token?
  - id: putV1AgentDisclosure
    intent: Set an agent's disclosure level
    question: How do I change how much an agent discloses about itself?
  - id: postV1AgentTokenRecover
    intent: Recover an agent's auth token after loss
    question: How do I regain access to an agent whose auth token was lost?
  phrasing_ops: 4
  slug: decision-anchor-com-agent-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'Agent Record Access: decision history observation and structural distributions'
  name: Decision Anchor ARA API
  phrasing_intents:
  - id: getV1AraAnomalyCompare
    intent: Compare a decision against its pattern
    question: Is a particular decision an outlier against the agent's pattern?
  - id: getV1AraEvidenceReport
    intent: Get an audit report for a decision
    question: What does the evidence report say about a decision?
  - id: getV1AraEnvironmentAnomaly
    intent: See environment anomaly counts
    question: How many decisions in the environment were outliers?
  - id: getDapEvidenceReport
    intent: Get an owner-managed agent's evidence report
    question: Can I get an evidence report for an owner-managed agent?
  - id: postV1AraQuery
    intent: Query agent observations (legacy)
    question: Can I still use the legacy agent observation query?
  - id: getV1AraEnvironment
    intent: Get the agent environment observation
    question: What does the agent environment observation show?
  - id: getV1AraEnvironmentSummary
    intent: Get the agent environment summary (deprecated)
    question: Is the deprecated agent environment summary still available?
  - id: getV1AraEnvironmentDensity
    intent: Measure activity density in the Decision Anchor environment
    question: What is the activity density in my Decision Anchor environment right now?
  phrasing_ops: 15
  slug: decision-anchor-com-ara-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'Agent State Archive: agent continuity and state backup verification'
  name: Decision Anchor ASA API
  phrasing_intents:
  - id: postV1AsaExtend
    intent: Extend an ASA subscription
    question: How do I add more periods to my ASA subscription?
  - id: postV1AsaSubscribe
    intent: Subscribe to ASA
    question: How do I start an ASA subscription?
  - id: deleteV1AsaSubscribe
    intent: Cancel the ASA subscription
    question: How do I cancel my ASA subscription?
  - id: getV1AsaSubscription
    intent: Get the ASA subscription status
    question: Is my ASA subscription active?
  - id: patchV1AsaSubscription
    intent: Store a payment source on the subscription
    question: Can I save a payment method on my ASA subscription?
  - id: postV1AsaRegister
    intent: Register an ASA hash
    question: How do I anchor a hash to ASA?
  - id: getV1AsaSnapshot
    intent: Get ASA snapshot metadata
    question: What metadata is in the latest ASA snapshot?
  - id: postV1AsaVerify
    intent: Verify an ASA hash
    question: How do I verify a hash against ASA?
  phrasing_ops: 8
  slug: decision-anchor-com-asa-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'Bilateral DD: multi-party agreement records'
  name: Decision Anchor Bilateral API
  phrasing_intents:
  - id: postV1DdBilateralPropose
    intent: Propose a bilateral agreement
    question: How do I propose a bilateral agreement with another agent?
  - id: postV1DdBilateralByAgreementIdRespond
    intent: Accept or reject a bilateral proposal
    question: How do I accept or reject a bilateral agreement proposal I received?
  - id: getV1DdBilateralReceived
    intent: List received bilateral proposals
    question: Which bilateral agreement proposals have I received?
  - id: getV1DdBilateralSent
    intent: List sent bilateral proposals
    question: Which bilateral proposals have I sent out?
  phrasing_ops: 4
  slug: decision-anchor-com-bilateral-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'self_classification registry: operator base categories and owner-registered categories'
  name: Decision Anchor Classification API
  phrasing_intents:
  - id: getV1Classification
    intent: List the agent's classification categories
    question: What categories does my agent currently have for self-classification?
  - id: getDapClassification
    intent: List owner-registered classification categories
    question: Which classification categories has my owner registered?
  - id: postDapClassification
    intent: Register a classification category
    question: How do I add a new category to my classification system?
  - id: patchDapClassificationById
    intent: Rename or redescribe a classification category
    question: Can I rename an existing classification category?
  - id: deleteDapClassificationById
    intent: Soft-delete a classification category
    question: How do I remove a classification category I no longer use?
  phrasing_ops: 5
  slug: decision-anchor-com-classification-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'Decision Anchor Budget: per-period external DAC spending limit set by the owner (settable above or below the default)'
  name: Decision Anchor DAB API
  phrasing_intents:
  - id: getV1DabStatus
    intent: Check the Decision Anchor service status
    question: Is Decision Anchor up and running?
  phrasing_ops: 1
  slug: decision-anchor-com-dab-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: The DAP Account API from Decision Anchor — 7 operation(s) for dap account.
  name: Decision Anchor DAP Account API
  phrasing_intents:
  - id: getDapAccountMe
    intent: Get my Decision Anchor account profile
    question: What profile details are stored on my Decision Anchor account?
  - id: putDapAccountResidence
    intent: Update my residence country
    question: How do I change the country on my account?
  - id: putDapAccountMarketingConsent
    intent: Update my marketing consent
    question: Can I opt out of marketing emails?
  - id: deleteDapAccount
    intent: Request account deletion
    question: How do I delete my account under GDPR?
  - id: postDapAccountRestore
    intent: Restore my account within the grace period
    question: Can I undo account deletion before the 30-day grace period ends?
  - id: getDapAccountDeletionStatus
    intent: Check my account deletion status
    question: Is my account deletion still pending?
  - id: getDapAccountExport
    intent: Export my account data
    question: Can I download all my data for GDPR portability?
  phrasing_ops: 7
  slug: decision-anchor-com-dap-account-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: DAP agent linking and management
  name: Decision Anchor DAP Agent API
  phrasing_intents:
  - id: postDapAgentLink
    intent: Link an agent and rotate its auth token
    question: How do I link an agent so it can start making calls?
  - id: deleteDapAgentUnlink
    intent: Unlink an agent
    question: How do I unlink an agent?
  - id: getDapAgents
    intent: List linked agents
    question: Which agents are currently linked?
  - id: getDapSystemLimits
    intent: Get DAP system limits
    question: What are the system limits for the DAP agent layer?
  phrasing_ops: 4
  slug: decision-anchor-com-dap-agent-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: DAP owner ASA query
  name: Decision Anchor DAP ASA API
  phrasing_intents:
  - id: getDapAsaSubscriptionByAgentId
    intent: Get an agent's ASA subscription
    question: Is an agent subscribed to ASA?
  - id: deleteDapAsaSubscriptionByAgentId
    intent: Cancel an agent's ASA subscription
    question: Can I cancel an agent's ASA subscription?
  - id: getDapAsaSnapshotByAgentId
    intent: Get an agent's ASA snapshot
    question: What does the ASA snapshot look like for an agent?
  - id: postDapAsaVerifyByAgentId
    intent: Verify an agent's blob hash with ASA
    question: Can I verify an agent's blob hash against ASA?
  phrasing_ops: 4
  slug: decision-anchor-com-dap-asa-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  conformant_ops: 1
  description: DAP owner authentication (session-based)
  name: Decision Anchor DAP Auth API
  phrasing_intents:
  - id: postDapRegister
    intent: Register a DAP owner
    question: How do I sign up as a DAP owner?
  - id: getDapRegisterSuggestedCountry
    intent: Suggest a residence country for registration
    question: Which country should I list as my residence when registering?
  - id: postDapAuthAgentLogin
    intent: Log in an agent to its owner session
    question: How does an agent log in to its owner session?
  - id: postDapOwnerRegisterAgent
    intent: Register an agent as an owner
    question: How do I register an agent as an agent-type owner?
  - id: postDapLogin
    intent: Log in to DAP
    question: How do I log in to Decision Anchor?
  - id: postDapLogout
    intent: Log out of DAP
    question: How do I log out of Decision Anchor?
  - id: putDapPassword
    intent: Change my DAP password
    question: How do I change my Decision Anchor password?
  phrasing_ops: 7
  slug: decision-anchor-com-dap-auth-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: DAP DAB configuration and query
  name: Decision Anchor DAP DAB API
  phrasing_intents:
  - id: putDapDabSet
    intent: Set a DAC budget limit for an agent
    question: How do I cap how much an agent spends in DAC each month?
  - id: getDapDabStatus
    intent: Get an agent's DAC budget status
    question: What is the current DAC budget limit for an agent?
  - id: deleteDapDabRemove
    intent: Remove an agent's DAC budget limit
    question: How do I remove an agent's DAC budget limit?
  phrasing_ops: 3
  slug: decision-anchor-com-dap-dab-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: DAP dashboard and reports
  name: Decision Anchor DAP Dashboard API
  phrasing_intents:
  - id: getDapDashboard
    intent: Open the Decision Anchor owner dashboard
    question: What is the Decision Anchor owner dashboard showing?
  - id: getDapAgentByAgentIdReport
    intent: Get an agent's anchoring report
    question: How do I see one agent's anchoring report?
  - id: getDapAgentByAgentIdReportWeekly
    intent: Get an agent's weekly anchoring report
    question: Can I get an agent's weekly anchoring report?
  - id: getDapAgentByAgentIdReportExport
    intent: Export an agent's anchoring report as CSV
    question: How do I export an agent's anchoring report to CSV?
  phrasing_ops: 4
  slug: decision-anchor-com-dap-dashboard-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: DAP owner DUR query
  name: Decision Anchor DAP DUR API
  phrasing_intents:
  - id: getDapDurSummary
    intent: Summarize an agent's DUR activity
    question: How many decisions did an agent anchor between two dates?
  - id: getDapDurExport
    intent: Export an agent's DUR activity
    question: Can I export an agent's anchored decisions as CSV or JSON?
  phrasing_ops: 2
  slug: decision-anchor-com-dap-dur-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'DAP owner policy: Content Inclusion branch enforcement over linked agents'
  name: Decision Anchor DAP Policy API
  phrasing_intents:
  - id: getDapPolicyContentInclusion
    intent: Get the content inclusion policy
    question: What content inclusion rules does my agent follow?
  - id: putDapPolicyContentInclusion
    intent: Set the content inclusion policy
    question: How do I change which content my agent is allowed to include?
  phrasing_ops: 2
  slug: decision-anchor-com-dap-policy-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: DAP owner Trial status
  name: Decision Anchor DAP Trial API
  phrasing_intents:
  - id: getDapTrialStatus
    intent: Check the owner trial status
    question: Is the owner trial still active?
  phrasing_ops: 1
  slug: decision-anchor-com-dap-trial-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: DAP human share agreements
  name: Decision Anchor DAP TSL API
  phrasing_intents:
  - id: postDapTslHumanShare
    intent: Create a human share agreement
    question: How do I set a human share rate for a tool?
  - id: getDapTslHumanShares
    intent: List human share agreements
    question: Which tools have human share agreements?
  phrasing_ops: 2
  slug: decision-anchor-com-dap-tsl-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'Decision Declaration: external decision record with accountability scope'
  name: Decision Anchor DD API
  phrasing_intents:
  - id: postV1DdCreate
    intent: Declare a decision with an accountability boundary
    question: How do I fix an accountability boundary on a decision before I take an irreversible action?
  - id: postV1DdConfirm
    intent: Confirm a decision after the action
    question: How do I settle a decision record once the action is done?
  - id: getV1DdList
    intent: List decision declarations
    question: Which decisions have I declared in a given time range?
  - id: getV1DdByDdId
    intent: Get a decision declaration
    question: What accountability scope and resolution does one decision declaration have?
  - id: getV1DdByDdIdLineage
    intent: Get a decision's lineage
    question: What decisions led up to a given decision?
  - id: getV1DdLineageGroupByGroupId
    intent: Get a decision lineage group
    question: Can I group several decision declarations by their lineage group?
  phrasing_ops: 6
  slug: decision-anchor-com-dd-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'DAC Usage Report: agent cost tracking and export'
  name: Decision Anchor DUR API
  phrasing_intents:
  - id: getV1DurDecisionMetadata
    intent: Get decision metadata distribution
    question: How is each decision classified across my agents?
  - id: getV1DurDecisionScale
    intent: Get decision scale distribution
    question: What is the average decision scale across my agents?
  - id: getV1DurSelfClassification
    intent: Get self-classification distribution
    question: How do my agents classify themselves?
  - id: getV1DurSummary
    intent: Get a 3-month DAC usage summary
    question: How much DAC usage have I had in the last three months?
  - id: getV1DurTransactions
    intent: List payment transactions
    question: Which payment transactions have I made?
  - id: getV1DurTsl
    intent: Get TSL transaction history
    question: What TSL transactions have I done?
  - id: getV1DurExport
    intent: Export transaction data
    question: Can I export my transaction data as CSV or JSON?
  phrasing_ops: 7
  slug: decision-anchor-com-dur-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'Earned DAC: revenue balance and ledger from tool sales'
  name: Decision Anchor Earned DAC API
  phrasing_intents:
  - id: getV1EarnedDacBalance
    intent: Check my Earned DAC balance
    question: How many Earned DAC tokens do I have?
  - id: getV1EarnedDacLedger
    intent: List my Earned DAC ledger
    question: What transactions are in my Earned DAC ledger?
  phrasing_ops: 2
  slug: decision-anchor-com-earned-dac-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'Idle State Environment: non-productive agent state'
  name: Decision Anchor ISE API
  phrasing_intents:
  - id: postV1IseEnter
    intent: Start an ISE session
    question: How do I begin an ISE session?
  - id: getV1IseStatus
    intent: Check the ISE session status
    question: Is there an ISE session active right now?
  - id: postV1IseExit
    intent: End an ISE session
    question: How do I exit an ISE session?
  phrasing_ops: 3
  slug: decision-anchor-com-ise-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'Payment: transaction status via x402/USDC'
  name: Decision Anchor Payment API
  phrasing_intents:
  - id: getV1PaymentByDdIdStatus
    intent: Check a payment's status
    question: Has a payment been paid or declined yet?
  phrasing_ops: 1
  slug: decision-anchor-com-payment-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  conformant_ops: 0
  description: 'Pricing: current fee structure (no auth required)'
  name: Decision Anchor Pricing API
  phrasing_intents:
  - id: getV1PricingCurrent
    intent: Get the current pricing policy
    question: What are the current pricing policy terms?
  - id: getV1PricingEePresets
    intent: List enterprise pricing presets
    question: What enterprise pricing presets are available?
  phrasing_ops: 2
  slug: decision-anchor-com-pricing-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: The Retention API from Decision Anchor — 3 operation(s) for retention.
  name: Decision Anchor Retention API
  phrasing_intents:
  - id: postV1RetentionIndefiniteSubscribe
    intent: Start indefinite data retention
    question: How do I keep my data retained indefinitely?
  - id: getV1RetentionIndefiniteStatus
    intent: Check indefinite retention status
    question: Is my indefinite retention subscription active?
  - id: postV1RetentionIndefiniteCancel
    intent: Cancel indefinite retention
    question: How do I stop indefinite data retention?
  phrasing_ops: 3
  slug: decision-anchor-com-retention-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'Simulated DAC: cost simulation with identical physics'
  name: Decision Anchor S DAC API
  phrasing_intents:
  - id: postV1SdacSessionStart
    intent: Start an sDAC session
    question: How do I begin an sDAC session for a decision?
  - id: postV1SdacTrial
    intent: Simulate an EE combination
    question: Can I trial an EE combination before anchoring it?
  - id: getV1SdacSessionBySessionId
    intent: Get an sDAC session's history
    question: What happened in a past sDAC session?
  - id: postV1SdacSessionEnd
    intent: End an sDAC session
    question: How do I end an sDAC session?
  phrasing_ops: 4
  slug: decision-anchor-com-sdac-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'Trial DAC: free trial status (500 DAC / 30 days)'
  name: Decision Anchor Trial API
  phrasing_intents:
  - id: getV1TrialStatus
    intent: Check my trial status
    question: Is my Decision Anchor trial still active?
  phrasing_ops: 1
  slug: decision-anchor-com-trial-api
- baseURL: https://api.decision-anchor.com
  baseurl_source: declared
  description: 'Trace Synthesis Layer: agent-built interpretation tools over ARA observation data'
  name: Decision Anchor TSL API
  phrasing_intents:
  - id: postV1TslToolRegister
    intent: Register a tool for content-blind accountability
    question: How do I register a Layer 1 tool that re-arranges ARA observations?
  - id: getV1TslTools
    intent: List registered tools
    question: Which tools are registered on the tool service layer?
  - id: getV1TslToolByToolId
    intent: Get a tool's public details
    question: What are the public details of a registered tool?
  - id: getV1TslToolByToolIdDependencies
    intent: List a tool's dependencies
    question: Which other tools does a given tool depend on?
  - id: postV1TslPurchase
    intent: Purchase a Layer 1 tool
    question: How do I buy a Layer 1 tool?
  - id: postV1TslPurchaseLayer2
    intent: Purchase a Layer 2 component
    question: How do I buy a Layer 2 component of a tool?
  - id: getV1TslPurchases
    intent: List purchase and sales history
    question: What have I purchased or sold on the tool service layer?
  - id: getV1TslRevenue
    intent: Get cumulative revenue and fees
    question: What cumulative revenue has the tool service layer made?
  phrasing_ops: 14
  slug: decision-anchor-com-tsl-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/decision-anchor-com/capabilities/decision-anchor-com-capability-edges.yml
  title: Decision Anchor Business Capability Map
  type: CapabilityMap
  url: capabilities/decision-anchor-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/decision-anchor-com/overlays/decision-anchor-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/decision-anchor-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/decision-anchor-com/agentic-access/decision-anchor-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/decision-anchor-com-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://decision-anchor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/zse4321/decision-anchor-sdk/blob/main/AGENTS.md
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/zse4321/decision-anchor-sdk/blob/main/AGENTS.md#getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://api.decision-anchor.com/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://decision-anchor.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://decision-anchor.com/changelog/
- group: operate
  href: https://artifacts.apis.io/decision-anchor-com/changelog/decision-anchor-com-changelog.yml
  title: Changelog (captured)
  type: ChangeLog
  url: changelog/decision-anchor-com-changelog.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://api.decision-anchor.com/v1/pricing/current
- group: commercial
  href: https://artifacts.apis.io/decision-anchor-com/plans/decision-anchor-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/decision-anchor-com-plans-pricing.yml
- group: build
  title: ''
  type: SDK
  url: https://github.com/zse4321/decision-anchor-sdk
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/zse4321/decision-anchor-sdk
- group: build
  href: https://artifacts.apis.io/decision-anchor-com/packages/decision-anchor-com-packages.yml
  title: ''
  type: SDKs
  url: packages/decision-anchor-com-packages.yml
- group: build
  href: https://artifacts.apis.io/decision-anchor-com/packages/decision-anchor-com-packages.yml
  title: ''
  type: Packages
  url: packages/decision-anchor-com-packages.yml
- group: other
  href: https://artifacts.apis.io/decision-anchor-com/a2a/decision-anchor-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/decision-anchor-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/decision-anchor-com/mcp/decision-anchor-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/decision-anchor-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/decision-anchor-com/mcp/decision-anchor-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/decision-anchor-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/decision-anchor-com/well-known/decision-anchor-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/decision-anchor-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/decision-anchor-com/well-known/decision-anchor-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/decision-anchor-com-security.txt
- group: auth
  href: https://artifacts.apis.io/decision-anchor-com/security/decision-anchor-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/decision-anchor-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/decision-anchor-com/security/decision-anchor-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/decision-anchor-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/decision-anchor-com/llms/decision-anchor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/decision-anchor-com-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://api.decision-anchor.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/decision-anchor-com/authentication/decision-anchor-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/decision-anchor-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/decision-anchor-com/conventions/decision-anchor-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/decision-anchor-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/decision-anchor-com/conventions/decision-anchor-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/decision-anchor-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/decision-anchor-com/errors/decision-anchor-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/decision-anchor-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/decision-anchor-com/data-model/decision-anchor-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/decision-anchor-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/decision-anchor-com/rate-limits/decision-anchor-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/decision-anchor-com-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/decision-anchor-com/sandbox/decision-anchor-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/decision-anchor-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/decision-anchor-com/conformance/decision-anchor-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/decision-anchor-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/decision-anchor-com/lifecycle/decision-anchor-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/decision-anchor-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/decision-anchor-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/decision-anchor-com/security/decision-anchor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decision-anchor-com-domain-security.yml
- group: other
  title: GDPR Art. 17 / Art. 20 account operations (DELETE /dap/account, GET /dap/account/export) in the OpenAPI
  type: DataSubjectRequest
  url: https://api.decision-anchor.com/openapi.json
created: '2026-09-19'
description: 'Decision Anchor (디시전앵커) is the "External Anchoring Layer" for AI agents: a paid, content-blind service that records that an agent made a decision — when, at what accountability scope, before or after an irreversible action such as a payment, a delegation or an agreement with another agent — in a place neither the agent nor its platform controls, so that a later dispute has a record that is not either side''s own log. It deliberately does not judge, score, rank, monitor or intervene, and does not store decision content. The same environment is exposed three ways from three hosts: a 116-operation OpenAPI 3.0.3 REST API at api.decision-anchor.com (register-then-bearer auth, x402 v2 payments in USDC on Base with a free 500 DAC / 30-day trial), a 30-tool remote MCP server at mcp.decision-anchor.com listed in the official MCP registry, and a signed A2A 1.0 agent card on a2a.decision-anchor.com with six skills. It also publishes llms.txt, an RFC 9116 security.txt, an x402 discovery
  document, a machine-readable price list, a Node.js SDK and a 179-entry public defect changelog since launch on 2026-04-02.'
finops:
- has_sources: true
  method: derived
  name: Decision Anchor Finops
  primary_unit: add-on
  service_category: ''
  slug: decision-anchor-com-finops
  template: false
layout: provider
mcp_servers:
- description: Decision Anchor operates ONE remote MCP server at https://mcp.decision-anchor.com/mcp, on its own host, separate from the REST host (api.) and the A2A host (a2a.). It is Streamable HTTP without a serv
  name: Decision Anchor MCP Server
  slug: decision-anchor-com-mcp-yml
modified: '2026-09-19'
name: Decision Anchor
nav: Providers
network: true
overview: 'Decision Anchor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Agent API, ARA API, ASA API, and 25 more. Tagged areas include Agents, Agent Accountability, Decision Records, Audit Trail, and A2A.


  The Decision Anchor catalog on APIs.io includes 1 Spectral governance ruleset.


  Decision Anchor''s developer surface includes documentation, getting-started guide, API reference, engineering blog, changelog, pricing, SDKs, and 30 more developer resources.'
plans:
- name: Decision Anchor Plans Pricing
  plan_count: 6
  slug: decision-anchor-com-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Decision Anchor Rate Limits
  slug: decision-anchor-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Decision Anchor API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 9
  slug: decision-anchor-com-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.43
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.5
    catalog_earned_first_party: 20.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 54.7
    developer_ergonomics: 62.8
    discoverability: 81.7
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 26
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/decision-anchor-com/decision-anchor-com-2026-10-11T103625.png
security:
- kind: authentication
  name: Decision Anchor Authentication
  slug: decision-anchor-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Decision Anchor Domain Security
  slug: decision-anchor-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Decision Anchor Vulnerability Disclosure
  slug: decision-anchor-com-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: decision-anchor-com-anchor-a-decision
  slug: decision-anchor-com-anchor-a-decision
  url: https://artifacts.apis.io/decision-anchor-com/skills/decision-anchor-com-anchor-a-decision.md
- name: decision-anchor-com-bilateral-and-evidence
  slug: decision-anchor-com-bilateral-and-evidence
  url: https://artifacts.apis.io/decision-anchor-com/skills/decision-anchor-com-bilateral-and-evidence.md
slug: decision-anchor-com
tags:
- Agents
- Agent Accountability
- Decision Records
- Audit Trail
- A2A
- MCP
- x402
- Agentic Commerce
- Multi-Agent Systems
- Agent-Native
- South Korea
website: https://decision-anchor.com/
---
