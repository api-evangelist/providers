---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 169
  human_in_the_loop: 20
  name: looot Agentic Access
  operation_count: 316
  slug: looot-agentic-access
  summary_line: 316 operations · 169 acting · 20 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Activation Proposals API from looot — 2 operation(s) for activation proposals.
  name: looot Activation Proposals API
  phrasing_intents:
  - id: getV1ActivationProposals
    intent: List activation review proposals
    question: What activation review proposals exist for my account?
  - id: postV1ActivationProposals
    intent: Assemble an activation review proposal
    question: How do I turn a compatibility audit into an activation review proposal?
  - id: getV1ActivationProposalsByProposalId
    intent: Get an activation review proposal
    question: What does a specific activation review proposal contain?
  phrasing_ops: 3
  slug: looot-activation-proposals-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Admin API from looot — 8 operation(s) for admin.
  name: looot Admin API
  phrasing_intents:
  - id: getV1AdminOverview
    intent: Get platform totals and daily run counts
    question: How many jobs has my platform run each day?
  - id: getV1AdminWorkspaces
    intent: List workspaces with their members and ledger
    question: Which workspaces exist and who are their members?
  - id: getV1AdminUsers
    intent: List every user across workspaces
    question: Who are all the users across every workspace?
  - id: getV1AdminProviders
    intent: List registered providers and their stats
    question: Which providers are registered and how many calls have they had?
  - id: getV1AdminAudit
    intent: Read the platform operator audit trail
    question: Who added or removed platform operators?
  - id: getV1AdminOpsSignals
    intent: Get the operational signals
    question: What are the operational signals for the platform?
  - id: getV1AdminRankings
    intent: Get job and provider rankings
    question: What are the top jobs and providers ranked by volume?
  - id: getV1AdminHealth
    intent: Check the operator admin app health
    question: Is the operator admin app healthy?
  phrasing_ops: 8
  slug: looot-admin-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Artifacts API from looot — 2 operation(s) for artifacts.
  name: looot Artifacts API
  phrasing_intents:
  - id: getV1ArtifactsByArtifactId
    intent: Get an artifact's metadata
    question: What version and size does an artifact have?
  - id: deleteV1ArtifactsByArtifactId
    intent: Delete an artifact's content
    question: Can I remove an artifact's content but keep its metadata?
  - id: getV1ArtifactsByArtifactIdContent
    intent: Download an artifact's content
    question: How do I download an artifact's content with integrity verification?
  phrasing_ops: 3
  slug: looot-artifacts-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Audit Records API from looot — 1 operation(s) for audit records.
  name: looot Audit Records API
  phrasing_intents:
  - id: getV1AuditRecords
    intent: Inspect tenant audit records
    question: What actions has my tenant taken in the system?
  phrasing_ops: 1
  slug: looot-audit-records-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Balance API from looot — 1 operation(s) for balance.
  name: looot Balance API
  phrasing_intents:
  - id: getV1Balance
    intent: Check my workspace balance
    question: How much money is left in my workspace?
  phrasing_ops: 1
  slug: looot-balance-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Billing API from looot — 1 operation(s) for billing.
  name: looot Billing API
  phrasing_intents:
  - id: postV1BillingStripeWebhook
    intent: Receive Stripe webhook events
    question: How does Stripe send payment events to looot billing?
  phrasing_ops: 1
  slug: looot-billing-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Budgets API from looot — 5 operation(s) for budgets.
  name: looot Budgets API
  phrasing_intents:
  - id: getV1Budgets
    intent: List budgets
    question: Which budgets have I set up?
  - id: postV1Budgets
    intent: Create a budget draft
    question: How do I start a new budget draft?
  - id: getV1BudgetsByBudgetId
    intent: Get a budget
    question: What are the details of one budget?
  - id: postV1BudgetsByBudgetIdRevisions
    intent: Revise a budget draft
    question: Can I edit a budget draft after creating it?
  - id: postV1BudgetsByBudgetIdPublish
    intent: Publish a budget version
    question: How do I publish a budget version?
  - id: postV1BudgetsPreview
    intent: Preview budget consumption
    question: Can I see how much a budget would spend without committing it?
  phrasing_ops: 6
  slug: looot-budgets-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Candidate Contradictions API from looot — 1 operation(s) for candidate contradictions.
  name: looot Candidate Contradictions API
  phrasing_intents:
  - id: getV1CandidateContradictions
    intent: List persisted contradiction findings
    question: Which candidate contradictions have been persisted?
  - id: postV1CandidateContradictions
    intent: Recompute and persist contradiction findings
    question: How do I recompute contradiction findings for a provider?
  phrasing_ops: 2
  slug: looot-candidate-contradictions-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Candidate Metadata Bundles API from looot — 1 operation(s) for candidate metadata bundles.
  name: looot Candidate Metadata Bundles API
  phrasing_intents:
  - id: postV1CandidateMetadataBundles
    intent: Import up to 100 metadata sources at once
    question: How do I import many provider metadata sources in one request?
  phrasing_ops: 1
  slug: looot-candidate-metadata-bundles-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Candidate Metadata Imports API from looot — 1 operation(s) for candidate metadata imports.
  name: looot Candidate Metadata Imports API
  phrasing_intents:
  - id: postV1CandidateMetadataImports
    intent: Import provider catalog metadata as candidates
    question: How do I import a provider's catalog metadata as quarantine candidates?
  phrasing_ops: 1
  slug: looot-candidate-metadata-imports-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Candidate Review Batches API from looot — 1 operation(s) for candidate review batches.
  name: looot Candidate Review Batches API
  phrasing_intents:
  - id: postV1CandidateReviewBatches
    intent: Start reviewing selected ready candidates
    question: How do I move ready diff candidates into reviewing?
  phrasing_ops: 1
  slug: looot-candidate-review-batches-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Candidate Review Plans API from looot — 1 operation(s) for candidate review plans.
  name: looot Candidate Review Plans API
  phrasing_intents:
  - id: postV1CandidateReviewPlans
    intent: Validate selected candidates for review
    question: How do I validate the target candidates I've selected for a review?
  phrasing_ops: 1
  slug: looot-candidate-review-plans-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Candidate Source Diffs API from looot — 1 operation(s) for candidate source diffs.
  name: looot Candidate Source Diffs API
  phrasing_intents:
  - id: getV1CandidateSourceDiffs
    intent: Compare candidate source operations
    question: How do I see what operations were added, removed or changed between two candidate sources?
  phrasing_ops: 1
  slug: looot-candidate-source-diffs-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Candidate Sources API from looot — 1 operation(s) for candidate sources.
  name: looot Candidate Sources API
  phrasing_intents:
  - id: getV1CandidateSources
    intent: List candidate sources
    question: Which OpenAPI or metadata sources are quarantined for review?
  phrasing_ops: 1
  slug: looot-candidate-sources-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Candidates API from looot — 3 operation(s) for candidates.
  name: looot Candidates API
  phrasing_intents:
  - id: getV1Candidates
    intent: List quarantined imported candidates
    question: Which API candidates have been imported into quarantine?
  - id: postV1Candidates
    intent: Import an OpenAPI document into quarantine
    question: How do I import an OpenAPI document so it can be reviewed?
  - id: postV1CandidatesByCandidateIdReview
    intent: Review a candidate without activating it
    question: Can I change a candidate's review status without activating it?
  - id: getV1CandidatesByCandidateIdReviewerSummary
    intent: Get a reviewer projection of a candidate
    question: What does the reviewer projection say about a candidate?
  phrasing_ops: 4
  slug: looot-candidates-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Capability Requests API from looot — 1 operation(s) for capability requests.
  name: looot Capability Requests API
  phrasing_intents:
  - id: getV1CapabilityRequests
    intent: List capability requests
    question: Which capability requests has my tenant made?
  - id: postV1CapabilityRequests
    intent: Request a capability
    question: How do I request a new capability for my tenant?
  phrasing_ops: 2
  slug: looot-capability-requests-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Capacity API from looot — 2 operation(s) for capacity.
  name: looot Capacity API
  phrasing_intents:
  - id: getV1Capacity
    intent: Get capacity for a provider operation
    question: How much capacity is left for a given operation on my connection?
  - id: postV1CapacitySnapshots
    intent: Record a capacity snapshot
    question: How do I report observed capacity and its evidence digest?
  phrasing_ops: 2
  slug: looot-capacity-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Catalog API from looot — 5 operation(s) for catalog.
  name: looot Catalog API
  phrasing_intents:
  - id: getV1CatalogEndpoints
    intent: Browse the catalog of provider endpoints
    question: Which provider endpoints are available on a given platform?
  - id: getV1CatalogSearch
    intent: Search the catalog by keyword
    question: How do I find a provider endpoint by name?
  - id: getV1CatalogOverview
    intent: Summarize what the catalog covers
    question: What categories and platforms does the catalog include?
  - id: getV1CatalogOverlay
    intent: See my workspace's catalog overlay
    question: Which provider endpoints are connected to my workspace?
  - id: postV1CatalogEndpointsByEndpointIdVerify
    intent: Verify an endpoint by running its test request
    question: How do I verify that an endpoint works before using it?
  phrasing_ops: 5
  slug: looot-catalog-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Cli Runs API from looot — 4 operation(s) for cli runs.
  name: looot Cli Runs API
  phrasing_intents:
  - id: getV1CliRuns
    intent: List CLI runs
    question: Which CLI runs have I started?
  - id: postV1CliRuns
    intent: Start a CLI run
    question: How do I run a command-line tool through the CLI run service?
  - id: getV1CliRunsByCliRunId
    intent: Get a CLI run's status and exit code
    question: Did my CLI run succeed or fail?
  - id: getV1CliRunsByCliRunIdArtifactsStdout
    intent: Download a CLI run's stdout
    question: Where do I download the standard output a CLI run captured?
  - id: getV1CliRunsByCliRunIdArtifactsStderr
    intent: Download a CLI run's stderr
    question: Where do I download the standard error a CLI run captured?
  phrasing_ops: 5
  slug: looot-cli-runs-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Cli Tools API from looot — 5 operation(s) for cli tools.
  name: looot Cli Tools API
  phrasing_intents:
  - id: getV1CliTools
    intent: List CLI tool definitions
    question: Which CLI tools are defined in my looot account?
  - id: postV1CliTools
    intent: Create a draft CLI tool definition
    question: How do I create a new CLI tool definition as a draft?
  - id: getV1CliToolsByToolId
    intent: Get a CLI tool definition and its lifecycle
    question: What is the current lifecycle state of a CLI tool definition?
  - id: postV1CliToolsByToolIdRevisions
    intent: Revise a CLI tool definition's allowlist and deny patterns
    question: How do I change the binary allowlist and deny patterns of a tool definition?
  - id: postV1CliToolsByToolIdPublish
    intent: Publish a CLI tool definition
    question: How do I publish a CLI tool definition so it can be used?
  - id: postV1CliToolsByToolIdRevoke
    intent: Revoke a CLI tool definition
    question: How do I revoke a CLI tool definition so it can no longer be used?
  phrasing_ops: 6
  slug: looot-cli-tools-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Compatibility Drafts API from looot — 3 operation(s) for compatibility drafts.
  name: looot Compatibility Drafts API
  phrasing_intents:
  - id: getV1CompatibilityDrafts
    intent: List compatibility drafts
    question: Which compatibility drafts have been created for my account?
  - id: postV1CompatibilityDrafts
    intent: Create a compatibility draft from a candidate
    question: How do I turn an accepted candidate into a compatibility draft?
  - id: getV1CompatibilityDraftsByDraftId
    intent: Get one compatibility draft
    question: What is the state of a specific compatibility draft?
  - id: getV1CompatibilityDraftsByDraftIdGates
    intent: Audit the gates of a compatibility draft
    question: What compatibility gates has a draft passed or failed?
  - id: postV1CompatibilityDraftsByDraftIdGates
    intent: Submit evidence for a compatibility gate
    question: How do I submit evidence for a compatibility gate?
  phrasing_ops: 5
  slug: looot-compatibility-drafts-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Compatibility Gate Submissions API from looot — 1 operation(s) for compatibility gate submissions.
  name: looot Compatibility Gate Submissions API
  phrasing_intents:
  - id: postV1CompatibilityGateSubmissionsBySubmissionIdDecision
    intent: Approve or reject a compatibility gate submission
    question: Can I independently approve a gate submission that failed?
  phrasing_ops: 1
  slug: looot-compatibility-gate-submissions-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Connections API from looot — 14 operation(s) for connections.
  name: looot Connections API
  phrasing_intents:
  - id: getV1Connections
    intent: List registered connections
    question: Which write-only API credentials have I registered?
  - id: postV1Connections
    intent: Register a write-only API credential
    question: How do I register a bearer token for a provider?
  - id: postV1ConnectionsByConnectionIdRotate
    intent: Rotate a write-only credential
    question: How do I rotate the secret on a connection I already registered?
  - id: postV1ConnectionsByConnectionIdRevoke
    intent: Revoke a connection and delete its credential
    question: How do I revoke a connection and delete its encrypted secret?
  - id: postV1ConnectionsByConnectionIdTest
    intent: Test a connection's local fixture access
    question: Can I verify a connection's fixture credentials without calling the provider?
  - id: getV1ConnectionsByConnectionIdTestReceipts
    intent: List successful fixture-access receipts
    question: Which fixture-access tests on my connection succeeded?
  - id: postV1ConnectionsByConnectionIdProbe
    intent: Probe a connection's provider
    question: How do I run a real health probe against the provider behind a connection?
  - id: postV1ConnectionsByConnectionIdAuthorize
    intent: Start an OAuth PKCE grant for a connection
    question: How do I start an OAuth authorization-code flow for a connection?
  phrasing_ops: 16
  slug: looot-connections-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Discover API from looot — 1 operation(s) for discover.
  name: looot Discover API
  phrasing_intents:
  - id: getV1Discover
    intent: List the API's discoverable operations
    question: Which operations does the looot API expose?
  phrasing_ops: 1
  slug: looot-discover-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Email API from looot — 1 operation(s) for email.
  name: looot Email API
  phrasing_intents:
  - id: postV1EmailResendWebhook
    intent: Resend a delivery event webhook
    question: Can I resend a delivery event webhook to my endpoint?
  phrasing_ops: 1
  slug: looot-email-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Email Deliveries API from looot — 1 operation(s) for email deliveries.
  name: looot Email Deliveries API
  phrasing_intents:
  - id: getV1EmailDeliveries
    intent: List outbound email deliveries
    question: Which emails has my workspace sent out?
  - id: postV1EmailDeliveries
    intent: Send an outbound email delivery
    question: How do I send an invitation email from the dashboard composer?
  phrasing_ops: 2
  slug: looot-email-deliveries-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Invitations API from looot — 1 operation(s) for invitations.
  name: looot Invitations API
  phrasing_intents:
  - id: postV1InvitationsRedeem
    intent: Accept an organization invitation
    question: How do I accept an invitation to join an organization?
  phrasing_ops: 1
  slug: looot-invitations-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Ledger API from looot — 1 operation(s) for ledger.
  name: looot Ledger API
  phrasing_intents:
  - id: getV1Ledger
    intent: List ledger entries
    question: What ledger entries have been recorded?
  phrasing_ops: 1
  slug: looot-ledger-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Media Downloads API from looot — 1 operation(s) for media downloads.
  name: looot Media Downloads API
  phrasing_intents:
  - id: getV1MediaDownloadsByRunIdByMediaId
    intent: Download a run's stored media
    question: How do I download a file from a run's media results?
  phrasing_ops: 1
  slug: looot-media-downloads-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Monid Trace API from looot — 1 operation(s) for monid trace.
  name: looot Monid Trace API
  phrasing_intents:
  - id: getV1MonidTrace
    intent: Trace a Monid-derived story
    question: Can a reviewer see the full trace of a Monid-derived story?
  phrasing_ops: 1
  slug: looot-monid-trace-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Normalized Route Verifications API from looot — 2 operation(s) for normalized route verifications.
  name: looot Normalized Route Verifications API
  phrasing_intents:
  - id: postV1NormalizedRouteVerificationsByVerificationIdDecision
    intent: Approve or reject a route verification
    question: Can I independently approve or reject a route verification?
  - id: postV1NormalizedRouteVerificationsByVerificationIdPublish
    intent: Publish an approved route as waterfall-ready
    question: Can I publish an approved route verification so it's waterfall-ready but not executable?
  phrasing_ops: 2
  slug: looot-normalized-route-verifications-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Normalized Routes API from looot — 3 operation(s) for normalized routes.
  name: looot Normalized Routes API
  phrasing_intents:
  - id: getV1NormalizedRoutes
    intent: List normalized route contracts
    question: Which normalized route contracts are available?
  - id: postV1NormalizedRoutes
    intent: Create a normalized route contract
    question: How do I create a normalized route contract pinned to a digest?
  - id: getV1NormalizedRoutesByRouteId
    intent: Get a normalized route contract
    question: What capability and steps does a normalized route contract have?
  - id: getV1NormalizedRoutesByRouteIdVerification
    intent: Get fixture verification for a route
    question: Did the fixtures pass verification for a normalized route?
  - id: postV1NormalizedRoutesByRouteIdVerification
    intent: Verify a normalized route offline
    question: How do I verify a normalized route against deterministic fixtures?
  phrasing_ops: 5
  slug: looot-normalized-routes-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Onboarding Jobs API from looot — 4 operation(s) for onboarding jobs.
  name: looot Onboarding Jobs API
  phrasing_intents:
  - id: getV1OnboardingJobs
    intent: List onboarding jobs in the workspace
    question: Which onboarding jobs are running in my workspace?
  - id: postV1OnboardingJobs
    intent: Start an ADR-005 onboarding job
    question: How do I start an ADR-005 onboarding job from an OpenAPI document?
  - id: getV1OnboardingJobsByJobId
    intent: Get an onboarding job
    question: What stage and status is a specific onboarding job at?
  - id: postV1OnboardingJobsByJobIdAdvance
    intent: Advance an onboarding job
    question: How do I run the next stages of an onboarding job whose prerequisites are met?
  - id: postV1OnboardingJobsByJobIdDecisions
    intent: Record a decision on an onboarding gate
    question: How do I approve or reject a rights or production approval gate in onboarding?
  phrasing_ops: 5
  slug: looot-onboarding-jobs-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Openapi.json API from looot — 1 operation(s) for openapi.json.
  name: looot Openapi.json API
  phrasing_intents:
  - id: getV1OpenapiJson
    intent: Get the OpenAPI contract
    question: Where is the OpenAPI document for the looot API?
  phrasing_ops: 1
  slug: looot-openapi-json-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Operations API from looot — 2 operation(s) for operations.
  name: looot Operations API
  phrasing_intents:
  - id: getV1OperationsByEndpointId
    intent: Inspect an operation
    question: What does a given operation endpoint do?
  - id: postV1OperationsReapStaleHolds
    intent: Release stuck reservations
    question: How do I settle reservations that have been stuck open too long?
  phrasing_ops: 2
  slug: looot-operations-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Ops API from looot — 3 operation(s) for ops.
  name: looot Ops API
  phrasing_intents:
  - id: getV1OpsSummary
    intent: Check credential health and operational inventory
    question: Are my credentials still working and what is the operational inventory?
  - id: postV1OpsProbeResults
    intent: Record a daily probe run's verdict
    question: How do I record the outcome of a daily probe run?
  - id: getV1OpsSignals
    intent: Get platform operational signals
    question: What is the provider health, route quality and latency across the platform?
  phrasing_ops: 3
  slug: looot-ops-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Organizations API from looot — 12 operation(s) for organizations.
  name: looot Organizations API
  phrasing_intents:
  - id: postV1OrganizationsByOrganizationIdOverflowPolicy
    intent: Allow or disallow same-endpoint overflow relays
    question: Can my organization opt in to same-endpoint overflow relays?
  - id: postV1OrganizationsByOrganizationIdAlertSettings
    intent: Set the connection-alert email recipient
    question: How do I get email alerts when a connection fails?
  - id: getV1OrganizationsByOrganizationIdAutoTopUp
    intent: Get auto top-up settings and saved card
    question: When does my organization auto top up?
  - id: postV1OrganizationsByOrganizationIdAutoTopUp
    intent: Set auto top-up settings
    question: How do I auto top up when my balance runs low?
  - id: postV1OrganizationsByOrganizationIdAutoTopUpSaveCardSession
    intent: Start a card setup session for auto top-up
    question: How do I save a card for auto top-up without charging?
  - id: getV1Organizations
    intent: List organizations I belong to
    question: Which organizations do I belong to?
  - id: postV1Organizations
    intent: Create an organization
    question: How do I create a new organization?
  - id: getV1OrganizationsByOrganizationId
    intent: Get an organization
    question: What are the details of one organization?
  phrasing_ops: 15
  slug: looot-organizations-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Output Mappings API from looot — 6 operation(s) for output mappings.
  name: looot Output Mappings API
  phrasing_intents:
  - id: getV1OutputMappings
    intent: List output mappings
    question: Which output mappings exist for my tenant?
  - id: postV1OutputMappings
    intent: Create an output mapping
    question: How do I create a new output mapping from a definition?
  - id: getV1OutputMappingsByMappingId
    intent: Get an output mapping and its versions
    question: What does a particular output mapping contain and which versions exist?
  - id: postV1OutputMappingsByMappingIdRevisions
    intent: Create a new version of an output mapping
    question: How do I create the next immutable version of an output mapping?
  - id: postV1OutputMappingsByMappingIdPreview
    intent: Preview an output mapping evaluation
    question: Can I test an output mapping against sample data without publishing it?
  - id: postV1OutputMappingsByMappingIdPublish
    intent: Publish an output mapping version
    question: How do I publish a version of an output mapping so it can be used?
  - id: postV1OutputMappingsByMappingIdRollback
    intent: Roll back an output mapping to a version
    question: Can I revert an output mapping back to an earlier published version?
  phrasing_ops: 7
  slug: looot-output-mappings-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Platform Keys API from looot — 2 operation(s) for platform keys.
  name: looot Platform Keys API
  phrasing_intents:
  - id: getV1PlatformKeys
    intent: List registered providers and their platform-key status
    question: Which providers have platform keys registered?
  - id: putV1PlatformKeysByProviderId
    intent: Set a provider's platform key
    question: How do I register a platform key for a provider?
  - id: patchV1PlatformKeysByProviderId
    intent: Update a provider's platform key settings
    question: Can I change only the fee on a provider's platform key?
  - id: deleteV1PlatformKeysByProviderId
    intent: Revoke a provider's platform key
    question: How do I revoke a provider's platform key?
  phrasing_ops: 4
  slug: looot-platform-keys-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Platform Oauth API from looot — 2 operation(s) for platform oauth.
  name: looot Platform Oauth API
  phrasing_intents:
  - id: getV1PlatformOauth
    intent: List OAuth app status for all providers
    question: Which of my connected providers have OAuth apps registered?
  - id: getV1PlatformOauthByProviderId
    intent: Check a provider's OAuth app status
    question: Is OAuth set up for one specific provider?
  - id: putV1PlatformOauthByProviderId
    intent: Set a provider's OAuth client id and secret
    question: How do I register a new OAuth client id and secret for a provider?
  - id: patchV1PlatformOauthByProviderId
    intent: Rotate a provider's OAuth client id or secret
    question: Can I rotate just the OAuth client id without resending the secret?
  - id: deleteV1PlatformOauthByProviderId
    intent: Revoke a provider's OAuth credentials
    question: How do I revoke a provider's OAuth client id and secret?
  phrasing_ops: 5
  slug: looot-platform-oauth-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Platform Operators API from looot — 2 operation(s) for platform operators.
  name: looot Platform Operators API
  phrasing_intents:
  - id: getV1PlatformOperators
    intent: List organizations with platform-operator authority
    question: Which organizations hold platform-operator authority?
  - id: postV1PlatformOperators
    intent: Grant platform-operator authority to an organization
    question: How do I give another organization platform-operator authority?
  - id: deleteV1PlatformOperatorsByOrganizationId
    intent: Revoke an organization's platform-operator authority
    question: How do I take away platform-operator authority from an organization?
  phrasing_ops: 3
  slug: looot-platform-operators-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Price Policies API from looot — 1 operation(s) for price policies.
  name: looot Price Policies API
  phrasing_intents:
  - id: getV1PricePolicies
    intent: List price policies
    question: Which price policies are configured for my account?
  - id: postV1PricePolicies
    intent: Add a price policy
    question: How do I add a new price policy?
  phrasing_ops: 2
  slug: looot-price-policies-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Prices API from looot — 1 operation(s) for prices.
  name: looot Prices API
  phrasing_intents:
  - id: getV1Prices
    intent: List price versions for an operation
    question: Which price versions exist for a given operation?
  - id: postV1Prices
    intent: Add a price version
    question: How do I add a new price version for an operation?
  phrasing_ops: 2
  slug: looot-prices-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Activation Bundles API from looot — 4 operation(s) for provider activation bundles.
  name: looot Provider Activation Bundles API
  phrasing_intents:
  - id: getV1ProviderActivationBundles
    intent: List disabled provider activation bundles
    question: Which provider activation bundles are currently disabled?
  - id: postV1ProviderActivationBundles
    intent: Compile a disabled provider activation bundle
    question: How do I compile a disabled provider activation bundle from a revision?
  - id: getV1ProviderActivationBundlesByBundleId
    intent: Get one disabled provider activation bundle
    question: What does a specific disabled provider activation bundle contain?
  - id: getV1ProviderActivationBundlesByBundleIdReadiness
    intent: Check readiness of a disabled bundle
    question: Is a disabled provider activation bundle ready to activate?
  - id: getV1ProviderActivationBundlesByBundleIdEvidence
    intent: Get evidence for readiness blockers
    question: What evidence and independent decisions block a disabled bundle's readiness?
  - id: postV1ProviderActivationBundlesByBundleIdEvidence
    intent: Submit evidence for a readiness blocker
    question: How do I submit evidence for a readiness blocker on a disabled bundle?
  phrasing_ops: 6
  slug: looot-provider-activation-bundles-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Activation Change Requests API from looot — 5 operation(s) for provider activation change requests.
  name: looot Provider Activation Change Requests API
  phrasing_intents:
  - id: getV1ProviderActivationChangeRequests
    intent: List provider activation change requests
    question: Which provider activation change requests have been assembled?
  - id: postV1ProviderActivationChangeRequests
    intent: Assemble an activation change set
    question: How do I bundle six approved blocker decisions into an activation change set?
  - id: getV1ProviderActivationChangeRequestsByRequestId
    intent: Get a provider activation change set
    question: What does a specific activation change set contain?
  - id: getV1ProviderActivationChangeRequestsByRequestIdDecision
    intent: Get the decision on an activation change set
    question: Was a particular activation change set approved or rejected?
  - id: postV1ProviderActivationChangeRequestsByRequestIdDecision
    intent: Approve or reject an activation change set
    question: How do I approve an activation change request?
  - id: postV1ProviderActivationChangeRequestsByRequestIdDryRun
    intent: Dry-run an activation change request
    question: Can I test an activation change request against the real planner before applying it?
  - id: postV1ProviderActivationChangeRequestsByRequestIdApply
    intent: Apply an activation change request
    question: How do I apply an activation change request that passed its dry run?
  phrasing_ops: 7
  slug: looot-provider-activation-change-requests-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Activation Evidence Submissions API from looot — 1 operation(s) for provider activation evidence submissions.
  name: looot Provider Activation Evidence Submissions API
  phrasing_intents:
  - id: postV1ProviderActivationEvidenceSubmissionsBySubmissionIdDecision
    intent: Approve or reject provider activation evidence
    question: Can I approve a provider's activation evidence submission?
  phrasing_ops: 1
  slug: looot-provider-activation-evidence-submissions-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Authoring API from looot — 3 operation(s) for provider authoring.
  name: looot Provider Authoring API
  phrasing_intents:
  - id: getV1ProviderAuthoringSchema
    intent: Get the canonical provider mapping schema
    question: Where is the canonical JSON Schema for mapping provider fields?
  - id: getV1ProviderAuthoringTemplatesByPackageId
    intent: Get a package-derived mapping template
    question: Can I get a deterministic mapping template from a package?
  - id: postV1ProviderAuthoringValidate
    intent: Validate a provider mapping
    question: How do I check a provider mapping without saving or running it?
  phrasing_ops: 3
  slug: looot-provider-authoring-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Availability Overrides API from looot — 1 operation(s) for provider availability overrides.
  name: looot Provider Availability Overrides API
  phrasing_intents:
  - id: getV1ProviderAvailabilityOverrides
    intent: List provider drain and disable overrides
    question: Which providers are currently drained or disabled by operator overrides?
  - id: postV1ProviderAvailabilityOverrides
    intent: Drain or disable a provider
    question: How do I drain a provider so no requests go to it?
  phrasing_ops: 2
  slug: looot-provider-availability-overrides-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Breadth Gaps API from looot — 2 operation(s) for provider breadth gaps.
  name: looot Provider Breadth Gaps API
  phrasing_intents:
  - id: getV1ProviderBreadthGaps
    intent: List provider integration targets with their gaps
    question: Which external provider targets are missing a given capability?
  - id: postV1ProviderBreadthGapsPreview
    intent: Preview up to 100 provider targets
    question: Can I preview provider targets without saving them?
  phrasing_ops: 2
  slug: looot-provider-breadth-gaps-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Capability Coverage API from looot — 1 operation(s) for provider capability coverage.
  name: looot Provider Capability Coverage API
  phrasing_intents:
  - id: getV1ProviderCapabilityCoverage
    intent: Measure provider capability coverage
    question: How much of a provider's capabilities does my fixture cover?
  phrasing_ops: 1
  slug: looot-provider-capability-coverage-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Mapping Reviews API from looot — 1 operation(s) for provider mapping reviews.
  name: looot Provider Mapping Reviews API
  phrasing_intents:
  - id: getV1ProviderMappingReviewsByPackageId
    intent: Get a package's mapping review status
    question: Is the provider mapping for a package still under review?
  phrasing_ops: 1
  slug: looot-provider-mapping-reviews-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Onboarding API from looot — 1 operation(s) for provider onboarding.
  name: looot Provider Onboarding API
  phrasing_intents:
  - id: postV1ProviderOnboardingBatchCompatibilityDrafts
    intent: Create compatibility drafts for selected operations
    question: Can I generate compatibility drafts for up to 100 explicitly selected operations at once?
  phrasing_ops: 1
  slug: looot-provider-onboarding-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Onboarding Queue API from looot — 1 operation(s) for provider onboarding queue.
  name: looot Provider Onboarding Queue API
  phrasing_intents:
  - id: getV1ProviderOnboardingQueue
    intent: List the next onboarding actions
    question: What is the next action to complete in my provider onboarding?
  phrasing_ops: 1
  slug: looot-provider-onboarding-queue-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Package Drafts API from looot — 2 operation(s) for provider package drafts.
  name: looot Provider Package Drafts API
  phrasing_intents:
  - id: getV1ProviderPackageDrafts
    intent: List disabled provider package drafts
    question: Which disabled engineering packages are still in draft?
  - id: postV1ProviderPackageDrafts
    intent: Compile a proposal into a disabled package
    question: How do I turn a reviewed proposal into a disabled engineering package?
  - id: getV1ProviderPackageDraftsByPackageId
    intent: Get one disabled provider package draft
    question: What's in a specific disabled engineering package draft?
  phrasing_ops: 3
  slug: looot-provider-package-drafts-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Package Revisions API from looot — 3 operation(s) for provider package revisions.
  name: looot Provider Package Revisions API
  phrasing_intents:
  - id: getV1ProviderPackageRevisions
    intent: List disabled provider package revisions
    question: Which disabled provider package revisions exist?
  - id: postV1ProviderPackageRevisions
    intent: Create the next disabled package revision
    question: How do I create the next revision of a disabled provider package mapping?
  - id: getV1ProviderPackageRevisionsByRevisionId
    intent: Get one disabled package revision
    question: What does a specific disabled package revision contain?
  - id: postV1ProviderPackageRevisionsByRevisionIdReview
    intent: Approve or reject a disabled package revision
    question: How do I approve a disabled package revision?
  phrasing_ops: 4
  slug: looot-provider-package-revisions-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Registry API from looot — 2 operation(s) for provider registry.
  name: looot Provider Registry API
  phrasing_intents:
  - id: postV1ProviderRegistryImport
    intent: Bulk-register direct endpoints
    question: How do I register many direct endpoints in one call?
  - id: postV1ProviderRegistryByEndpointIdEffectClassification
    intent: Classify an endpoint's effect
    question: How do I mark an endpoint as idempotent or effectful?
  phrasing_ops: 2
  slug: looot-provider-registry-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Registry Publications API from looot — 1 operation(s) for provider registry publications.
  name: looot Provider Registry Publications API
  phrasing_intents:
  - id: postV1ProviderRegistryPublications
    intent: Publish a provider activation bundle
    question: How do I publish a provider activation bundle into the live registry?
  phrasing_ops: 1
  slug: looot-provider-registry-publications-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Target Catalogs API from looot — 10 operation(s) for provider target catalogs.
  name: looot Provider Target Catalogs API
  phrasing_intents:
  - id: getV1ProviderTargetCatalogs
    intent: List provider target catalog versions
    question: Which provider target catalog versions exist for my provider?
  - id: postV1ProviderTargetCatalogs
    intent: Submit a provider target catalog version
    question: How do I submit a new immutable provider target catalog version?
  - id: getV1ProviderTargetCatalogsByCatalogId
    intent: Get a provider target catalog version
    question: What does a specific provider target catalog version contain?
  - id: getV1ProviderTargetCatalogsByCatalogIdDiff
    intent: Diff added, removed and changed targets
    question: What changed between two provider target catalog versions?
  - id: postV1ProviderTargetCatalogsByCatalogIdImports
    intent: Quarantine an OpenAPI document against a catalog digest
    question: How do I check whether a new OpenAPI document matches an exact stored catalog digest?
  - id: postV1ProviderTargetCatalogsByCatalogIdImportPlans
    intent: Plan changes to a provider target catalog
    question: Can I plan which targets would be added or changed in a provider target catalog without importing?
  - id: postV1ProviderTargetCatalogsByCatalogIdBatchImports
    intent: Quarantine OpenAPI docs for selected targets
    question: How do I quarantine several OpenAPI documents for specific added or changed targets?
  - id: getV1ProviderTargetCatalogsByCatalogIdProgress
    intent: Page a catalog's import progress
    question: Which targets in a provider target catalog are still being imported?
  phrasing_ops: 11
  slug: looot-provider-target-catalogs-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Target Import Receipts API from looot — 1 operation(s) for provider target import receipts.
  name: looot Provider Target Import Receipts API
  phrasing_intents:
  - id: getV1ProviderTargetImportReceipts
    intent: List catalog-to-candidate import receipts
    question: Which import receipts exist for a catalog or target?
  phrasing_ops: 1
  slug: looot-provider-target-import-receipts-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Provider Target Imports API from looot — 1 operation(s) for provider target imports.
  name: looot Provider Target Imports API
  phrasing_intents:
  - id: postV1ProviderTargetImports
    intent: Preflight a provider target import
    question: Can I check a provider target manifest against an OpenAPI document before importing it?
  phrasing_ops: 1
  slug: looot-provider-target-imports-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Providers API from looot — 5 operation(s) for providers.
  name: looot Providers API
  phrasing_intents:
  - id: getV1Providers
    intent: List all providers in the registry
    question: Which providers are registered in the looot registry?
  - id: getV1ProvidersByProviderId
    intent: Get one registered provider
    question: What is the display name and category of a registered provider?
  - id: getV1ProvidersByProviderIdEndpoints
    intent: List a provider's endpoint versions
    question: Which endpoint versions has a provider published?
  - id: postV1ProvidersByProviderIdEndpoints
    intent: Register a new endpoint version for a provider
    question: How do I register a new endpoint for a provider?
  - id: getV1ProvidersByProviderIdDefinition
    intent: Get a provider's full definition and health
    question: What does a provider's full definition include, and is it healthy?
  - id: putV1ProvidersByProviderIdDefinition
    intent: Create or update a provider's definition
    question: How do I create a provider's definition if it doesn't exist?
  - id: postV1ProvidersByProviderIdDefinitionImportOpenapi
    intent: Import an OpenAPI doc into a provider definition
    question: Can I import an OpenAPI document to generate a provider definition patch?
  phrasing_ops: 7
  slug: looot-providers-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Proxy Sessions API from looot — 3 operation(s) for proxy sessions.
  name: looot Proxy Sessions API
  phrasing_intents:
  - id: getV1ProxySessions
    intent: List local proxy sessions
    question: Which local forward-proxy sessions are running?
  - id: postV1ProxySessions
    intent: Start a local proxy session
    question: How do I start a local forward-proxy session?
  - id: getV1ProxySessionsByProxySessionId
    intent: Get a proxy session's status
    question: Is my proxy session still running?
  - id: postV1ProxySessionsByProxySessionIdStop
    intent: Stop a proxy session
    question: How do I stop a proxy session and clean up its state file?
  phrasing_ops: 4
  slug: looot-proxy-sessions-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Public Catalog API from looot — 3 operation(s) for public catalog.
  name: looot Public Catalog API
  phrasing_intents:
  - id: getV1PublicCatalog
    intent: Search the public catalog by text or capability
    question: Which cloud providers are listed in the looot public catalog?
  - id: getV1PublicCatalogByCatalogItemId
    intent: Inspect a public catalog item
    question: What does a single published catalog item describe?
  - id: postV1PublicCatalogCompare
    intent: Compare public catalog items by ID
    question: How do I compare different cloud provider catalog items side by side?
  phrasing_ops: 3
  slug: looot-public-catalog-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Public Catalog Publications API from looot — 1 operation(s) for public catalog publications.
  name: looot Public Catalog Publications API
  phrasing_intents:
  - id: postV1PublicCatalogPublications
    intent: Make an active endpoint browsable and searchable
    question: How do I make an endpoint version I already published searchable?
  phrasing_ops: 1
  slug: looot-public-catalog-publications-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Quarantine Reviews API from looot — 3 operation(s) for quarantine reviews.
  name: looot Quarantine Reviews API
  phrasing_intents:
  - id: getV1QuarantineReviews
    intent: List pending malware quarantine reviews
    question: Which files are waiting on a manual malware review?
  - id: postV1QuarantineReviews
    intent: Request a manual malware review for a file
    question: How do I get a human reviewer to check a suspicious file?
  - id: getV1QuarantineReviewsByReviewId
    intent: Get one malware quarantine review
    question: What is the decision on a specific malware review?
  - id: postV1QuarantineReviewsByReviewIdDecide
    intent: Decide a pending malware review
    question: How do I accept or reject a suspicious file in a pending review?
  phrasing_ops: 4
  slug: looot-quarantine-reviews-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Quotes API from looot — 3 operation(s) for quotes.
  name: looot Quotes API
  phrasing_intents:
  - id: getV1Quotes
    intent: List quotes
    question: Which quotes have I issued?
  - id: postV1Quotes
    intent: Issue a quote
    question: How do I issue a quote to a customer?
  - id: getV1QuotesByQuoteId
    intent: Get a quote
    question: What are the details of one quote?
  - id: postV1QuotesPreview
    intent: Preview a quote without issuing it
    question: Can I preview a quote before issuing it?
  phrasing_ops: 4
  slug: looot-quotes-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Reconciliations API from looot — 2 operation(s) for reconciliations.
  name: looot Reconciliations API
  phrasing_intents:
  - id: getV1Reconciliations
    intent: List pending reconciliation cases
    question: Which reconciliation cases are still open for my tenant?
  - id: postV1ReconciliationsByAttemptId
    intent: Record a reconciliation decision
    question: How do I close a reconciliation attempt with a decision?
  phrasing_ops: 2
  slug: looot-reconciliations-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Route Decisions API from looot — 2 operation(s) for route decisions.
  name: looot Route Decisions API
  phrasing_intents:
  - id: getV1RouteDecisions
    intent: List persisted route decisions
    question: Which route decisions have been saved?
  - id: getV1RouteDecisionsByDecisionId
    intent: Get a persisted route decision
    question: What did a specific route decision decide?
  phrasing_ops: 2
  slug: looot-route-decisions-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Route Plans API from looot — 2 operation(s) for route plans.
  name: looot Route Plans API
  phrasing_intents:
  - id: postV1RoutePlansPreview
    intent: Preview a route decision plan
    question: Can I preview a route plan against the published policy before committing it?
  - id: postV1RoutePlansShadow
    intent: Shadow-evaluate a route plan
    question: Can I run a route plan without committing it?
  phrasing_ops: 2
  slug: looot-route-plans-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Route Policies API from looot — 5 operation(s) for route policies.
  name: looot Route Policies API
  phrasing_intents:
  - id: getV1RoutePolicies
    intent: List route policies
    question: Which route policies are configured in my account?
  - id: postV1RoutePolicies
    intent: Create a route policy draft
    question: How do I start a new route policy draft?
  - id: getV1RoutePoliciesByPolicyId
    intent: Get a route policy
    question: What does one route policy contain?
  - id: postV1RoutePoliciesByPolicyIdRevisions
    intent: Revise a route policy draft
    question: How do I edit a route policy draft?
  - id: postV1RoutePoliciesByPolicyIdPublish
    intent: Publish a route policy version
    question: How do I publish a route policy version?
  - id: postV1RoutePoliciesByPolicyIdRollback
    intent: Roll back a route policy to a prior version
    question: How do I roll back a route policy to an earlier version?
  phrasing_ops: 6
  slug: looot-route-policies-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Route Supply API from looot — 1 operation(s) for route supply.
  name: looot Route Supply API
  phrasing_intents:
  - id: getV1RouteSupply
    intent: List fixture route supply
    question: What fixture route supply is available to me?
  phrasing_ops: 1
  slug: looot-route-supply-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Route Templates API from looot — 2 operation(s) for route templates.
  name: looot Route Templates API
  phrasing_intents:
  - id: postV1RouteTemplates
    intent: Generate a route template from compatible inputs
    question: Can I turn a set of compatible inputs into a complete route template?
  - id: postV1RouteTemplatesCreate
    intent: Generate and create an immutable route template
    question: Can I generate a compatible route template and create it in one step?
  phrasing_ops: 2
  slug: looot-route-templates-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Run Replays API from looot — 1 operation(s) for run replays.
  name: looot Run Replays API
  phrasing_intents:
  - id: postV1RunReplays
    intent: Plan or admit a safe replay of a run
    question: Can I replay a run as a safe read-only replay?
  phrasing_ops: 1
  slug: looot-run-replays-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Runs API from looot — 6 operation(s) for runs.
  name: looot Runs API
  phrasing_intents:
  - id: getV1Runs
    intent: List runs
    question: Which runs have I dispatched through looot?
  - id: postV1Runs
    intent: Run an endpoint and wait for its result
    question: How do I dispatch a call to an endpoint and wait for its result?
  - id: getV1RunsByRunId
    intent: Get a run
    question: What was the result of a specific run?
  - id: postV1RunsByRunIdCancel
    intent: Cancel a run
    question: How do I cancel a run that is still running?
  - id: getV1RunsByRunIdMediaByMediaId
    intent: Download a stored media result
    question: How do I download the audio, image, video or PDF a run produced?
  - id: getV1RunsByRunIdAttempts
    intent: Inspect a run's durable attempts
    question: Which durable attempts were made for a run?
  - id: getV1RunsByRunIdArtifacts
    intent: List a run's artifacts
    question: What artifacts were generated by a run?
  phrasing_ops: 7
  slug: looot-runs-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Session Context API from looot — 1 operation(s) for session context.
  name: looot Session Context API
  phrasing_intents:
  - id: getV1SessionContext
    intent: Get the local session context
    question: Which organization and scopes does my current session context belong to?
  phrasing_ops: 1
  slug: looot-session-context-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Skill Bundle Ids API from looot — 1 operation(s) for skill bundle ids.
  name: looot Skill Bundle Ids API
  phrasing_intents:
  - id: getV1SkillBundleIds
    intent: List skill bundle IDs known to the tenant
    question: Which skill bundle IDs does the tenant know about?
  phrasing_ops: 1
  slug: looot-skill-bundle-ids-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Skill Bundles API from looot — 8 operation(s) for skill bundles.
  name: looot Skill Bundles API
  phrasing_intents:
  - id: postV1SkillBundles
    intent: Quarantine a skill bundle's metadata
    question: How do I upload a skill bundle's manifest and content digests without distributing the files?
  - id: getV1SkillBundlesByBundleId
    intent: List redacted versions of a skill bundle
    question: What versions of a skill bundle are available, redacted?
  - id: postV1SkillBundlesByBundleIdByVersionReview
    intent: Submit quarantined metadata for review
    question: How do I get a quarantined skill bundle version reviewed?
  - id: postV1SkillBundlesByBundleIdByVersionPublish
    intent: Verify and publish a reviewed skill bundle version
    question: How do I publish a skill bundle version after it has been reviewed?
  - id: postV1SkillBundlesByBundleIdByVersionRevoke
    intent: Revoke a published skill bundle version
    question: How do I revoke a skill bundle version that was published by mistake?
  - id: postV1SkillBundlesByBundleIdByVersionRollback
    intent: Roll back to a published version
    question: How do I create a quarantined version that reverts to an earlier published version?
  - id: postV1SkillBundlesByBundleIdByVersionInstall
    intent: Install selected entries from a skill bundle
    question: How do I install only certain files from a published skill bundle?
  - id: postV1SkillBundlesByBundleIdByVersionDelete
    intent: Delete an unreferenced skill bundle version
    question: How do I delete a skill bundle version that is no longer referenced?
  phrasing_ops: 8
  slug: looot-skill-bundles-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Skill Installs API from looot — 2 operation(s) for skill installs.
  name: looot Skill Installs API
  phrasing_intents:
  - id: getV1SkillInstalls
    intent: List shared skill installations
    question: Which shared skills are installed for my tenant?
  - id: postV1SkillInstallsByInstallIdRemove
    intent: Remove a shared skill installation
    question: How do I uninstall a shared skill from my tenant?
  phrasing_ops: 2
  slug: looot-skill-installs-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Skill Trust Keys API from looot — 2 operation(s) for skill trust keys.
  name: looot Skill Trust Keys API
  phrasing_intents:
  - id: getV1SkillTrustKeys
    intent: List tenant trust keys
    question: Which public signing keys have I registered for tenant trust?
  - id: postV1SkillTrustKeys
    intent: Register a public signing key
    question: How do I register a public key so my tenant can sign?
  - id: postV1SkillTrustKeysByKeyIdRevoke
    intent: Revoke a trust key
    question: Can I revoke a public signing key I registered?
  phrasing_ops: 3
  slug: looot-skill-trust-keys-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Skill Uploads API from looot — 3 operation(s) for skill uploads.
  name: looot Skill Uploads API
  phrasing_intents:
  - id: getV1SkillUploads
    intent: List skill upload receipts
    question: Which skill uploads has my tenant made?
  - id: postV1SkillUploads
    intent: Quarantine skill metadata and tool drafts
    question: How do I quarantine a skill bundle and its tools in one transaction?
  - id: getV1SkillUploadsByUploadIdRemovalPlan
    intent: Preview a skill upload removal plan
    question: What would be removed if I delete a skill upload?
  - id: postV1SkillUploadsByUploadIdRemove
    intent: Remove a skill upload
    question: How do I delete a skill upload I no longer need?
  phrasing_ops: 4
  slug: looot-skill-uploads-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Taxonomies API from looot — 3 operation(s) for taxonomies.
  name: looot Taxonomies API
  phrasing_intents:
  - id: postV1Taxonomies
    intent: Create an immutable taxonomy version
    question: How do I create a new taxonomy version that can never be changed?
  - id: getV1TaxonomiesByTaxonomyId
    intent: Get the latest visible taxonomy version
    question: What is the most recent version of a taxonomy that is currently visible?
  - id: getV1TaxonomiesByTaxonomyIdByVersion
    intent: Get an exact visible taxonomy version
    question: Can I fetch a specific older version of a taxonomy by its version number?
  phrasing_ops: 3
  slug: looot-taxonomies-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Tenant Tools API from looot — 10 operation(s) for tenant tools.
  name: looot Tenant Tools API
  phrasing_intents:
  - id: getV1TenantTools
    intent: List tenant tools
    question: Which tenant tools are available to me?
  - id: postV1TenantTools
    intent: Create a tenant tool draft
    question: How do I create a new tenant tool draft?
  - id: getV1TenantToolsByToolId
    intent: Get redacted tenant tool metadata
    question: What lifecycle state is a tenant tool in?
  - id: postV1TenantToolsByToolIdRevisions
    intent: Create the next tenant tool revision
    question: How do I create a new revision of a tenant tool?
  - id: postV1TenantToolsByToolIdPublish
    intent: Publish a tenant tool revision
    question: How do I publish a tenant tool so it can be invoked?
  - id: postV1TenantToolsByToolIdRevoke
    intent: Revoke a published tenant tool
    question: How do I revoke a tenant tool I no longer need?
  - id: postV1TenantToolsByToolIdDelete
    intent: Delete an unused tenant tool draft
    question: Can I delete a tenant tool draft that was never published?
  - id: postV1TenantToolsByToolIdTombstone
    intent: Tombstone a revoked tenant tool
    question: How do I permanently remove a revoked tenant tool?
  phrasing_ops: 11
  slug: looot-tenant-tools-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Top Ups API from looot — 1 operation(s) for top ups.
  name: looot Top Ups API
  phrasing_intents:
  - id: getV1TopUps
    intent: List prepaid top-ups
    question: Which prepaid top-ups have I requested?
  - id: postV1TopUps
    intent: Request a prepaid top-up
    question: How do I buy a prepaid top-up?
  phrasing_ops: 2
  slug: looot-top-ups-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Vendor Submissions API from looot — 1 operation(s) for vendor submissions.
  name: looot Vendor Submissions API
  phrasing_intents:
  - id: getV1VendorSubmissions
    intent: List vendor submissions
    question: Which vendors have submitted metadata for my tenant?
  - id: postV1VendorSubmissions
    intent: Quarantine vendor metadata
    question: How do I quarantine vendor metadata without downloading the URLs?
  phrasing_ops: 2
  slug: looot-vendor-submissions-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Waterfall Runs API from looot — 3 operation(s) for waterfall runs.
  name: looot Waterfall Runs API
  phrasing_intents:
  - id: getV1WaterfallRuns
    intent: List normalized waterfall runs
    question: Which normalized waterfall runs have been started in my tenant?
  - id: postV1WaterfallRuns
    intent: Start a normalized waterfall run
    question: How do I start a normalized waterfall run?
  - id: getV1WaterfallRunsByWaterfallRunId
    intent: Get a waterfall run with cost lineage
    question: What cost lineage does a waterfall run have?
  - id: postV1WaterfallRunsByWaterfallRunIdAdvance
    intent: Advance a waterfall run by one boundary
    question: How do I advance a normalized waterfall run by one boundary?
  phrasing_ops: 4
  slug: looot-waterfall-runs-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Whoami API from looot — 1 operation(s) for whoami.
  name: looot Whoami API
  phrasing_intents:
  - id: getV1Whoami
    intent: See which organization and machine sessions I'm signed in as
    question: Which organization and machine sessions belong to the bearer token I'm using?
  phrasing_ops: 1
  slug: looot-whoami-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Workflow Callbacks API from looot — 1 operation(s) for workflow callbacks.
  name: looot Workflow Callbacks API
  phrasing_intents:
  - id: postV1WorkflowCallbacksByToken
    intent: Resolve an external callback
    question: How do I resolve an external callback with a signed capability?
  phrasing_ops: 1
  slug: looot-workflow-callbacks-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Workflow Product Imports API from looot — 1 operation(s) for workflow product imports.
  name: looot Workflow Product Imports API
  phrasing_intents:
  - id: getV1WorkflowProductImports
    intent: List workflow document imports awaiting review
    question: Which workflow documents are waiting for quarantine review?
  - id: postV1WorkflowProductImports
    intent: Import a workflow document into quarantine
    question: How do I import a workflow document into quarantine?
  phrasing_ops: 2
  slug: looot-workflow-product-imports-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Workflow Products API from looot — 2 operation(s) for workflow products.
  name: looot Workflow Products API
  phrasing_intents:
  - id: postV1WorkflowProductsByWorkflowIdActions
    intent: Pause, resume, clone or roll back a workflow product
    question: How do I pause a workflow product?
  - id: getV1WorkflowProductsByWorkflowIdVersionsByVersionExport
    intent: Export a pinned workflow product version
    question: How do I export a pinned version of a workflow product?
  phrasing_ops: 2
  slug: looot-workflow-products-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Workflow Runs API from looot — 4 operation(s) for workflow runs.
  name: looot Workflow Runs API
  phrasing_intents:
  - id: getV1WorkflowRunsByWorkflowRunId
    intent: Get a workflow run and its step facts
    question: What steps have been run in a workflow run and what did each step return?
  - id: postV1WorkflowRunsByWorkflowRunIdAdvance
    intent: Advance a ready workflow step
    question: How do I move a workflow run to its next ready step?
  - id: postV1WorkflowRunsByWorkflowRunIdCancel
    intent: Cancel a workflow run
    question: How do I cancel a workflow run that is still running?
  - id: postV1WorkflowRunsByWorkflowRunIdRetry
    intent: Retry a failed step
    question: How do I retry a step that failed but has no effect?
  phrasing_ops: 4
  slug: looot-workflow-runs-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Workflow Triggers API from looot — 3 operation(s) for workflow triggers.
  name: looot Workflow Triggers API
  phrasing_intents:
  - id: getV1WorkflowTriggers
    intent: List workflow triggers
    question: Which workflow triggers are set up for my tenant?
  - id: postV1WorkflowTriggers
    intent: Create a workflow trigger
    question: How do I schedule a workflow to run on a cron schedule?
  - id: postV1WorkflowTriggersByTriggerIdStatus
    intent: Pause, resume or revoke a trigger
    question: How do I pause a workflow trigger without deleting it?
  - id: postV1WorkflowTriggersByTriggerIdDeliver
    intent: Accept a trigger delivery
    question: How do I accept a delivery from a workflow trigger?
  phrasing_ops: 4
  slug: looot-workflow-triggers-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Workflow Waits API from looot — 3 operation(s) for workflow waits.
  name: looot Workflow Waits API
  phrasing_intents:
  - id: getV1WorkflowWaits
    intent: List pending workflow waits
    question: Which workflow waits are pending for my tenant?
  - id: postV1WorkflowWaitsByWaitIdToken
    intent: Mint a wait-bound capability token
    question: How do I get a short-lived token to resolve a workflow wait?
  - id: postV1WorkflowWaitsByWaitIdApproval
    intent: Approve or reject a workflow wait
    question: How do I approve a workflow wait with my bearer identity?
  phrasing_ops: 3
  slug: looot-workflow-waits-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Workflows API from looot — 6 operation(s) for workflows.
  name: looot Workflows API
  phrasing_intents:
  - id: getV1Workflows
    intent: List my workflows
    question: Which workflows are defined in my tenant?
  - id: postV1Workflows
    intent: Create a workflow with its first draft
    question: How do I create a new workflow with its first draft version?
  - id: getV1WorkflowsByWorkflowId
    intent: Get a workflow and all its versions
    question: What steps does a workflow have, and what versions exist?
  - id: postV1WorkflowsByWorkflowIdRevisions
    intent: Create the next draft version of a workflow
    question: How do I add another draft version to an existing workflow?
  - id: postV1WorkflowsByWorkflowIdPublish
    intent: Publish a workflow version
    question: How do I publish a workflow so it can be run?
  - id: postV1WorkflowsByWorkflowIdRuns
    intent: Start a pinned workflow run
    question: How do I start a run of a workflow using a specific version?
  - id: postV1WorkflowsPreview
    intent: Validate and preview a workflow
    question: Can I check a workflow for errors before creating it?
  phrasing_ops: 7
  slug: looot-workflows-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Workspace Directories API from looot — 4 operation(s) for workspace directories.
  name: looot Workspace Directories API
  phrasing_intents:
  - id: getV1WorkspaceDirectories
    intent: List durable directories
    question: Which durable directories exist in my workspace?
  - id: postV1WorkspaceDirectories
    intent: Create a durable directory
    question: How do I create a new durable directory?
  - id: getV1WorkspaceDirectoriesByPath
    intent: List a durable directory
    question: What does a specific durable directory contain?
  - id: postV1WorkspaceDirectoriesByPathMove
    intent: Move a durable directory
    question: How do I move a durable directory to another path?
  - id: postV1WorkspaceDirectoriesByPathDelete
    intent: Delete a durable directory
    question: How do I delete a durable directory?
  phrasing_ops: 5
  slug: looot-workspace-directories-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Workspace File Transfers API from looot — 3 operation(s) for workspace file transfers.
  name: looot Workspace File Transfers API
  phrasing_intents:
  - id: getV1WorkspaceFileTransfers
    intent: List file transfer links
    question: Which upload and download links have I issued for file transfers?
  - id: postV1WorkspaceFileTransfers
    intent: Issue a revocable file transfer link
    question: How do I create a revocable link for someone to upload or download files?
  - id: postV1WorkspaceFileTransfersConsume
    intent: Consume a transfer link
    question: How do I redeem a file transfer link once?
  - id: postV1WorkspaceFileTransfersByTokenHashRevoke
    intent: Revoke a transfer link
    question: How do I revoke a transfer link before it's consumed?
  phrasing_ops: 4
  slug: looot-workspace-file-transfers-api
- baseURL: https://api.looot.ai
  baseurl_source: declared
  description: The Workspace Files API from looot — 6 operation(s) for workspace files.
  name: looot Workspace Files API
  phrasing_intents:
  - id: getV1WorkspaceFiles
    intent: List files in the tenant workspace
    question: Which files exist in my tenant workspace?
  - id: postV1WorkspaceFiles
    intent: Create a bounded workspace file
    question: How do I create a bounded file in my workspace?
  - id: getV1WorkspaceFilesUsage
    intent: Check workspace file quota usage
    question: How much of my workspace file quota is used?
  - id: getV1WorkspaceFilesByPath
    intent: Read a workspace file as base64
    question: How do I read a workspace file's content as base64?
  - id: postV1WorkspaceFilesByPathUpdate
    intent: Update a workspace file with a CAS check
    question: Can I overwrite a workspace file only if its revision hasn't changed?
  - id: postV1WorkspaceFilesByPathMove
    intent: Move a workspace file
    question: How do I move a file in my tenant's workspace?
  - id: postV1WorkspaceFilesByPathDelete
    intent: Delete a workspace file
    question: How do I delete a file from my workspace?
  phrasing_ops: 7
  slug: looot-workspace-files-api
artifact_total: 169
common:
- group: agent
  href: https://artifacts.apis.io/looot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/looot/overlays/looot-activation-proposals-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/looot-activation-proposals-api-phrasing-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/looot/finops/looot-finops.yml
  title: ''
  type: FinOps
  url: finops/looot-finops.yml
- group: other
  href: https://artifacts.apis.io/looot/a2a/looot-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/looot-a2a.yml
- group: auth
  href: https://artifacts.apis.io/looot/well-known/looot-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/looot-status-security.txt
- group: auth
  href: https://artifacts.apis.io/looot/well-known/looot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/looot-security.txt
- group: build
  href: https://artifacts.apis.io/looot/integrations/looot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/looot-integration-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.looot.ai/
- group: auth
  href: https://artifacts.apis.io/looot/security/looot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/looot-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/looot/capabilities/looot-capability-edges.yml
  title: looot Business Capability Map
  type: CapabilityMap
  url: capabilities/looot-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/looot/agentic-access/looot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/looot-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/looot/plans/looot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/looot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/looot/rules/looot-rules.yml
  title: ''
  type: Spectral
  url: rules/looot-rules.yml
- group: design
  href: https://artifacts.apis.io/looot/json-ld/looot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/looot-context.jsonld
- group: design
  href: https://artifacts.apis.io/looot/vocabulary/looot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/looot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/looot/data-model/looot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/looot-data-model.yml
- group: build
  href: https://artifacts.apis.io/looot/cli/looot-cli.yml
  title: ''
  type: CLI
  url: cli/looot-cli.yml
- group: operate
  href: https://artifacts.apis.io/looot/changelog/looot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/looot-changelog.yml
- group: design
  href: https://artifacts.apis.io/looot/conventions/looot-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/looot-conventions.yml
- group: design
  href: https://artifacts.apis.io/looot/conventions/looot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/looot-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://looot.ai/security
- group: auth
  href: https://artifacts.apis.io/looot/authentication/looot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/looot-authentication.yml
- group: design
  href: https://artifacts.apis.io/looot/errors/looot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/looot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/looot/conformance/looot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/looot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/looot/llms/looot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/looot-llms.txt
- group: agent
  href: https://artifacts.apis.io/looot/mcp/looot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/looot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/looot/well-known/looot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/looot-well-known.yml
- group: other
  href: https://artifacts.apis.io/looot/hosts/looot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/looot-hosts.yml
- group: other
  href: https://artifacts.apis.io/looot/vendors/looot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/looot-vendors.yml
- group: build
  href: https://artifacts.apis.io/looot/packages/looot-packages.yml
  title: ''
  type: SDKs
  url: packages/looot-packages.yml
- group: build
  href: https://artifacts.apis.io/looot/packages/looot-packages.yml
  title: ''
  type: Packages
  url: packages/looot-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://looot.ai/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://looot.ai/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.looot.ai
- group: auth
  href: https://artifacts.apis.io/looot/security/looot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/looot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/looot/security/looot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/looot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://looot.ai
- group: other
  title: looot APIs.json (provider-hosted)
  type: APIsJSON
  url: https://raw.githubusercontent.com/loootai/looot-mcp/main/apis.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/loootai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.looot.ai
- group: docs
  title: ''
  type: APIReference
  url: https://api.looot.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.looot.ai/get-started/quickstart-web
- group: operate
  title: ''
  type: Support
  url: https://docs.looot.ai/support
- group: company
  title: ''
  type: Blog
  url: https://looot.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://looot.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://looot.ai/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://looot.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://looot.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/looot/terms/looot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/looot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/looot/privacy/looot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/looot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/looot/eligibility/looot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/looot-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/reverse-engineer
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/gtm-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-agent-integrations
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/hermes-looot
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-reveal
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-signals
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-techstack
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-intent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-battlecards
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-score
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-lookalike
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-mentions
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-network
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-python
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-js
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-signal-listener
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/awesome-looot-use-cases
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-cookbook
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loootai/looot-reviews
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://looot.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.looot.ai/.well-known/agent-skills/index.json
created: '2026-10-05'
description: looot is a unified data API marketplace from AY Automate that gives AI agents and developers one account, one key and one prepaid balance across a public catalog of data APIs from many third-party providers, covering work email and phone lookup, company and people enrichment, Google results, web pages, news and SEO data. Agents search the catalog, see the price, then run the call through a remote MCP server at api.looot.ai/mcp (OAuth or bearer token), a REST API described by OpenAPI, a CLI and agent skills; billing is pay per call from a prepaid balance with free starter credits.
finops:
- has_sources: true
  method: derived
  name: looot Finops
  primary_unit: ''
  service_category: ''
  slug: looot-finops
  template: true
image: https://looot.ai/opengraph-image
json_schemas:
- name: ApplyProviderActivationChange
  property_count: 2
  slug: looot-apply-provider-activation-change
- name: AuditPage
  property_count: 3
  slug: looot-audit-page
- name: CatalogOverview
  property_count: 6
  slug: looot-catalog-overview
- name: CatalogOverviewTopic
  property_count: 7
  slug: looot-catalog-overview-topic
- name: ChangeOutputMappingPublication
  property_count: 2
  slug: looot-change-output-mapping-publication
- name: Connection
  property_count: 16
  slug: looot-connection
- name: CreateActivationProposal
  property_count: 1
  slug: looot-create-activation-proposal
- name: CreateCompatibilityDraft
  property_count: 1
  slug: looot-create-compatibility-draft
- name: CreateNormalizedRoute
  property_count: 6
  slug: looot-create-normalized-route
- name: CreateOnboardingJob
  property_count: 3
  slug: looot-create-onboarding-job
- name: CreateOutputMapping
  property_count: 4
  slug: looot-create-output-mapping
- name: CreateProviderActivationBundle
  property_count: 1
  slug: looot-create-provider-activation-bundle
- name: CreateProviderActivationChangeRequest
  property_count: 5
  slug: looot-create-provider-activation-change-request
- name: CreateProviderPackageDraft
  property_count: 1
  slug: looot-create-provider-package-draft
- name: CreateProviderPackageRevision
  property_count: 3
  slug: looot-create-provider-package-revision
- name: CreateWorkflow
  property_count: 2
  slug: looot-create-workflow
- name: DecideCompatibilityGate
  property_count: 2
  slug: looot-decide-compatibility-gate
- name: DecideOnboardingJob
  property_count: 4
  slug: looot-decide-onboarding-job
- name: DecideProviderActivationChange
  property_count: 2
  slug: looot-decide-provider-activation-change
- name: DecideProviderActivationEvidence
  property_count: 2
  slug: looot-decide-provider-activation-evidence
- name: DecideProviderMapping
  property_count: 3
  slug: looot-decide-provider-mapping
- name: DecideQuarantineReview
  property_count: 2
  slug: looot-decide-quarantine-review
- name: DetectCandidateContradictions
  property_count: 1
  slug: looot-detect-candidate-contradictions
- name: ImportCandidates
  property_count: 3
  slug: looot-import-candidates
- name: ImportDirectEndpoints
  property_count: 1
  slug: looot-import-direct-endpoints
- name: ImportMetadataCandidates
  property_count: 6
  slug: looot-import-metadata-candidates
- name: InspectOutput
  property_count: 7
  slug: looot-inspect-output
- name: MintWorkflowToken
  property_count: 1
  slug: looot-mint-workflow-token
- name: PatchPlatformKey
  property_count: 7
  slug: looot-patch-platform-key
- name: PlatformKeyList
  property_count: 1
  slug: looot-platform-key-list
- name: PlatformKey
  property_count: 10
  slug: looot-platform-key
- name: PreviewOutputMapping
  property_count: 3
  slug: looot-preview-output-mapping
- name: PublicCatalogItem
  property_count: 19
  slug: looot-public-catalog-item
- name: PublishProviderRegistry
  property_count: 2
  slug: looot-publish-provider-registry
- name: PublishPublicCatalog
  property_count: 1
  slug: looot-publish-public-catalog
- name: PublishWorkflow
  property_count: 1
  slug: looot-publish-workflow
- name: QuarantineReview
  property_count: 8
  slug: looot-quarantine-review
- name: RegisterDirectEndpoint
  property_count: 4
  slug: looot-register-direct-endpoint
- name: RequestQuarantineReview
  property_count: 3
  slug: looot-request-quarantine-review
- name: ResolveReconciliation
  property_count: 4
  slug: looot-resolve-reconciliation
- name: ResolveWorkflowApproval
  property_count: 3
  slug: looot-resolve-workflow-approval
- name: ResolveWorkflowCallback
  property_count: 1
  slug: looot-resolve-workflow-callback
- name: ReviewCandidate
  property_count: 2
  slug: looot-review-candidate
- name: ReviseOutputMapping
  property_count: 3
  slug: looot-revise-output-mapping
- name: ReviseWorkflow
  property_count: 1
  slug: looot-revise-workflow
- name: RunRequest
  property_count: 6
  slug: looot-run-request
- name: SessionContext
  property_count: 8
  slug: looot-session-context
- name: SetPlatformKey
  property_count: 8
  slug: looot-set-platform-key
- name: StartWorkflow
  property_count: 1
  slug: looot-start-workflow
- name: SubmitCompatibilityGate
  property_count: 3
  slug: looot-submit-compatibility-gate
- name: SubmitProviderActivationEvidence
  property_count: 4
  slug: looot-submit-provider-activation-evidence
- name: ValidateProviderMapping
  property_count: 1
  slug: looot-validate-provider-mapping
- name: WorkspaceDirectoryMutationResult
  property_count: 2
  slug: looot-workspace-directory-mutation-result
- name: WorkspaceDirectoryPage
  property_count: 3
  slug: looot-workspace-directory-page
- name: WorkspaceFile
  property_count: 10
  slug: looot-workspace-file
- name: WorkspaceRead
  property_count: 2
  slug: looot-workspace-read
- name: WorkspaceUsage
  property_count: 4
  slug: looot-workspace-usage
jsonld:
- class_count: 79
  name: Looot Context
  property_count: 220
  slug: looot-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.looot.ai requiring OAuth.
  name: looot MCP Server
  slug: looot-mcp-yml
modified: '2026-12-06'
name: looot
nav: Providers
network: true
overview: 'looot publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 96 APIs, including Activation Proposals API, Admin API, Artifacts API, and 93 more. Tagged areas include Marketplace, Artificial Intelligence, Data, Integration, and Data API.


  The looot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  looot''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 68 more developer resources.'
plans:
- name: looot Plans Pricing
  plan_count: 6
  slug: looot-plans-pricing
- name: looot Price Estimates
  plan_count: 0
  slug: looot-price-estimates
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: looot API Rules
  rule_count: 52
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 11
  slug: looot-rules
score:
  band: exemplar
  composite: 69.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 64.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.5
  coverage:
    artifact_dirs: 43
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 69.2
    discoverability: 85.0
    operational_transparency: 42.9
  previous_composite: 69.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 8.3
      total: 96
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/looot/looot-2026-11-03T135058.png
security:
- kind: authentication
  name: looot Authentication
  slug: looot-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: looot Domain Security
  slug: looot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: looot Vulnerability Disclosure
  slug: looot-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: looot Trust Center
  slug: looot-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: looot-issue-quote
  slug: looot-issue-quote
  url: https://artifacts.apis.io/looot/skills/looot-issue-quote.md
- name: looot-manage-price-versions
  slug: looot-manage-price-versions
  url: https://artifacts.apis.io/looot/skills/looot-manage-price-versions.md
- name: looot-reconcile-pending-cases
  slug: looot-reconcile-pending-cases
  url: https://artifacts.apis.io/looot/skills/looot-reconcile-pending-cases.md
- name: looot-start-and-advance-onboarding-job
  slug: looot-start-and-advance-onboarding-job
  url: https://artifacts.apis.io/looot/skills/looot-start-and-advance-onboarding-job.md
- name: looot-top-ups-create-and-list
  slug: looot-top-ups-create-and-list
  url: https://artifacts.apis.io/looot/skills/looot-top-ups-create-and-list.md
slug: looot
tags:
- Marketplace
- Artificial Intelligence
- Data
- Integration
- Data API
- AI Agents
- Email Lookup
- SEO Tools
- Automation
website: https://looot.ai
---
