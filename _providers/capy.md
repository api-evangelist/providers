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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 1
  name: Capy Agentic Access
  operation_count: 78
  slug: capy-agentic-access
  summary_line: 78 operations · 45 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://capy.ai/api/v1/
  baseurl_source: declared
  description: The automations API from Capy — 3 operation(s) for automations.
  name: Capy Automations API
  phrasing_intents:
  - id: automations.listBatches
    intent: List batches of an automation
    question: What batches have run for an automation?
  - id: automations.flushBatch
    intent: Flush a queued automation batch
    question: How do I clear a batch that's waiting in an automation?
  - id: automations.cancelBatch
    intent: Cancel an automation batch
    question: Can I cancel a batch of an automation that hasn't run yet?
  - id: automations.list
    intent: List automations
    question: Which automations exist in my project?
  - id: automations.create
    intent: Create an automation
    question: How do I create an automation that runs on a schedule?
  - id: automations.enable
    intent: Enable an automation
    question: How do I turn an automation back on?
  - id: automations.disable
    intent: Disable an automation
    question: How do I pause an automation without deleting it?
  - id: automations.delete
    intent: Delete an automation
    question: How do I permanently remove an automation?
  phrasing_ops: 15
  slug: capy-automations-api
- baseURL: https://capy.ai/api/v1/
  baseurl_source: declared
  description: The projects API from Capy — 2 operation(s) for projects.
  name: Capy Projects API
  phrasing_intents:
  - id: projects.list
    intent: List projects
    question: Which projects do I have in Capy?
  - id: projects.get
    intent: Get a project
    question: How do I look up one project by its ID?
  - id: projects.listEnvironmentVariables
    intent: List a project's environment variables
    question: Which environment variables are set on a project?
  - id: projects.setEnvironmentVariables
    intent: Set a project's environment variables
    question: How do I overwrite all the environment variables on a project?
  - id: projects.deleteEnvironmentVariables
    intent: Delete environment variables from a project
    question: How do I remove specific environment variables from a project?
  phrasing_ops: 5
  slug: capy-projects-api
- baseURL: https://capy.ai/api/v1/
  baseurl_source: declared
  description: The tasks API from Capy — 2 operation(s) for tasks.
  name: Capy Tasks API
  phrasing_intents:
  - id: tasks.list
    intent: List tasks in a thread
    question: What tasks are in a conversation thread?
  - id: tasks.get
    intent: Get a task
    question: How do I look up one task by its ID?
  - id: tasks.messages
    intent: List messages on a task
    question: What messages have been exchanged on a task?
  phrasing_ops: 3
  slug: capy-tasks-api
- baseURL: https://capy.ai/api/v1/
  baseurl_source: declared
  description: The threads API from Capy — 8 operation(s) for threads.
  name: Capy Threads API
  phrasing_intents:
  - id: threads.list
    intent: List threads in a project
    question: Which threads exist in my project?
  - id: threads.create
    intent: Create a thread
    question: How do I start a new thread with a first message?
  - id: threads.get
    intent: Get a thread
    question: What is the title and state of a thread?
  - id: threads.rename
    intent: Rename a thread
    question: How do I change a thread's title?
  - id: threads.archive
    intent: Archive a thread
    question: How do I archive a thread?
  - id: threads.unarchive
    intent: Unarchive a thread
    question: How do I bring an archived thread back?
  - id: threads.takeover
    intent: Take over a thread
    question: How do I take over a thread that belongs to someone else?
  - id: threads.regenerateTitle
    intent: Regenerate a thread's title
    question: How do I get a thread to suggest a new title?
  phrasing_ops: 16
  slug: capy-threads-api
- baseURL: https://capy.ai/api/v1/
  baseurl_source: declared
  description: The usage API from Capy — 1 operation(s) for usage.
  name: Capy Usage API
  phrasing_intents:
  - id: usage.get
    intent: Get a usage report
    question: How much has my organization used of its credit this month?
  - id: usage.series
    intent: Get hourly or daily usage buckets
    question: How much did each user or thread use, hour by hour?
  - id: usage.balance
    intent: Get the remaining credit balance
    question: How much credit do we have left?
  phrasing_ops: 3
  slug: capy-usage-api
- baseURL: https://capy.ai/api/v1/
  baseurl_source: declared
  description: The captains API from Capy — 4 operation(s) for captains.
  name: Capy Captains API
  phrasing_intents:
  - id: captains.list
    intent: List my AI Captains
    question: Which AI Captains have I created?
  - id: captains.create
    intent: Create an AI Captain
    question: How do I create an AI Captain for a project?
  - id: captains.get
    intent: Get an AI Captain
    question: What model and brief does one Captain have?
  - id: captains.crew
    intent: List a Captain's crew
    question: Which threads are in a Captain's crew?
  - id: captains.addCrew
    intent: Add a thread to a Captain's crew
    question: How do I move a thread into a Captain's crew?
  - id: captains.digest
    intent: Get a Captain's digest
    question: What does a Captain's digest summarize?
  - id: captains.removeCrew
    intent: Remove a thread from a Captain's crew
    question: How do I take a thread out of a Captain's crew?
  phrasing_ops: 7
  slug: capy-captains-api
- baseURL: https://capy.ai/api/v1/
  baseurl_source: declared
  description: The folders API from Capy — 4 operation(s) for folders.
  name: Capy Folders API
  phrasing_intents:
  - id: folders.list
    intent: List folders
    question: What folders have been created in my account?
  - id: folders.threads
    intent: List threads in a folder
    question: Which threads are in a given folder?
  - id: folders.file
    intent: File threads into a folder
    question: How do I file several threads into a folder?
  - id: folders.unfile
    intent: Unfile threads from a folder
    question: How do I remove threads from a folder?
  - id: folders.pin
    intent: Pin threads
    question: How do I pin a thread so it stays at the top?
  - id: folders.unpin
    intent: Unpin threads
    question: How do I unpin a thread?
  phrasing_ops: 6
  slug: capy-folders-api
- baseURL: https://capy.ai/api/v1/
  baseurl_source: declared
  description: The messages API from Capy — 6 operation(s) for messages.
  name: Capy Messages API
  phrasing_intents:
  - id: messages.list
    intent: List messages in a thread
    question: What messages have been sent in a thread?
  - id: messages.send
    intent: Send a message to a thread
    question: How do I send a message to an agent thread?
  - id: messages.versions
    intent: List message versions
    question: Which versions exist for a message in a thread?
  - id: messages.interrupt
    intent: Interrupt a thread
    question: How do I stop an agent thread mid-run?
  - id: messages.cancel
    intent: Cancel a queued message
    question: How do I cancel a message that is waiting to be sent?
  - id: messages.sendNow
    intent: Send a queued message now
    question: How do I send a message that is waiting in the queue?
  phrasing_ops: 6
  slug: capy-messages-api
- baseURL: https://capy.ai/api/v1/
  baseurl_source: declared
  description: The reviewFilters API from Capy — 4 operation(s) for reviewfilters.
  name: Capy Review Filters API
  phrasing_intents:
  - id: reviewFilters.listRules
    intent: List review filter rules
    question: Which review filter rules are configured for my repo?
  - id: reviewFilters.createRule
    intent: Create a review filter rule
    question: How do I block reviews on certain files in a repo?
  - id: reviewFilters.deleteRule
    intent: Delete a review filter rule
    question: How do I remove a review filter rule?
  - id: reviewFilters.updateRule
    intent: Update a review filter rule
    question: Can I change the conditions of an existing review filter rule?
  - id: reviewFilters.listIgnorePaths
    intent: List ignored paths
    question: Which file paths are ignored in reviews?
  - id: reviewFilters.createIgnorePaths
    intent: Add ignored paths
    question: How do I ignore certain file paths in pull request reviews?
  - id: reviewFilters.deleteIgnorePaths
    intent: Delete an ignored path
    question: How do I stop ignoring a file path in reviews?
  - id: reviewFilters.updateIgnorePaths
    intent: Update ignored paths
    question: Can I change the ignored patterns for a repo?
  phrasing_ops: 8
  slug: capy-reviewfilters-api
- baseURL: https://capy.ai/api/v1/
  baseurl_source: declared
  description: The reviewRules API from Capy — 2 operation(s) for reviewrules.
  name: Capy Review Rules API
  phrasing_intents:
  - id: reviewRules.get
    intent: Get a review rule
    question: What does a specific review rule cover?
  - id: reviewRules.remove
    intent: Delete a review rule
    question: How do I remove a review rule?
  - id: reviewRules.update
    intent: Update a review rule
    question: Can I change the status of an existing review rule?
  - id: reviewRules.list
    intent: List review rules
    question: Which review rules exist for a repository?
  - id: reviewRules.create
    intent: Create a review rule
    question: How do I add a new review rule?
  phrasing_ops: 5
  slug: capy-reviewrules-api
- baseURL: https://capy.ai/api/v1/
  baseurl_source: declared
  description: The reviews API from Capy — 8 operation(s) for reviews.
  name: Capy Reviews API
  phrasing_intents:
  - id: reviews.settings
    intent: Get review settings for a repo
    question: What review settings are configured for a given repository?
  - id: reviews.configure
    intent: Configure review settings for a repo
    question: How do I turn on auto-review for a repository?
  - id: reviews.billingTransfer
    intent: Get a review billing transfer
    question: Is there a billing transfer pending for a repository's reviews?
  - id: reviews.offerBillingTransfer
    intent: Offer a review billing transfer
    question: How do I transfer review billing ownership of a repo to another organization?
  - id: reviews.acceptBillingTransfer
    intent: Accept a review billing transfer
    question: How do I accept a review billing transfer offer?
  - id: reviews.cancelBillingTransfer
    intent: Cancel a review billing transfer
    question: How do I cancel a review billing transfer I offered?
  - id: reviews.declineBillingTransfer
    intent: Decline a review billing transfer
    question: How do I decline a review billing transfer offer?
  - id: reviews.start
    intent: Start a review of a pull request
    question: How do I kick off a review of a GitHub pull request?
  phrasing_ops: 11
  slug: capy-reviews-api
- baseURL: https://capy.ai/api/v1/
  baseurl_source: declared
  description: The streams API from Capy — 3 operation(s) for streams.
  name: Capy Streams API
  phrasing_intents:
  - id: streams.thread
    intent: Stream events of a thread
    question: How do I get live updates of a conversation thread?
  - id: streams.subagent
    intent: Stream events of a subagent
    question: How do I get live updates from a subagent?
  - id: streams.task
    intent: Stream a task's events
    question: Can I keep receiving a task's progress events over time?
  phrasing_ops: 3
  slug: capy-streams-api
- baseURL: https://capy.ai/api/v1/
  baseurl_source: declared
  description: The subagents API from Capy — 3 operation(s) for subagents.
  name: Capy Subagents API
  phrasing_intents:
  - id: subagents.list
    intent: List subagents in a thread
    question: Which subagents are running under a thread?
  - id: subagents.get
    intent: Get a subagent
    question: What are the details of one subagent?
  - id: subagents.messages
    intent: List messages from a subagent
    question: What has a subagent said in its conversation?
  phrasing_ops: 3
  slug: capy-subagents-api
- baseURL: https://capy.ai/api/v1/
  baseurl_source: declared
  description: The users API from Capy — 1 operation(s) for users.
  name: Capy Users API
  phrasing_intents:
  - id: users.list
    intent: List users in the organization
    question: Who are the users in my organization?
  phrasing_ops: 1
  slug: capy-users-api
- baseURL: https://api.capy.ai
  baseurl_source: declared
  description: The attachments API from Capy — 2 operation(s) for attachments.
  name: Capy Attachments API
  phrasing_intents:
  - id: attachments.list
    intent: List files attached to a thread
    question: Which files have users or the agent attached to a thread?
  - id: attachments.download
    intent: Get a download link for a thread attachment
    question: How do I download a file the agent sent in a thread?
  phrasing_ops: 2
  slug: capy-attachments-api
- baseURL: https://api.capy.ai
  baseurl_source: declared
  description: The files API from Capy — 1 operation(s) for files.
  name: Capy Files API
  phrasing_intents:
  - id: files.upload
    intent: Upload files for messages and issues
    question: How do I upload files so I can attach them to messages?
  phrasing_ops: 1
  slug: capy-files-api
- baseURL: https://api.capy.ai
  baseurl_source: declared
  description: The issues API from Capy — 14 operation(s) for issues.
  name: Capy Issues API
  phrasing_intents:
  - id: issues.list
    intent: List issues in a project
    question: Which issues in my project are due today?
  - id: issues.create
    intent: Create an issue in a project
    question: How do I open a new issue in a project with a title and assignee?
  - id: issues.get
    intent: Get an issue's details
    question: What is the full detail of one issue, including its description and sub-issues?
  - id: issues.update
    intent: Update an issue
    question: How do I change the title, description or due date of an existing issue?
  - id: issues.comments
    intent: List comments on an issue
    question: Who has commented on an issue and what did they say?
  - id: issues.comment
    intent: Comment on an issue
    question: How do I post a comment on an issue?
  - id: issues.timeline
    intent: View an issue's timeline
    question: What has changed on an issue over time, like its state or assignee?
  - id: issues.relations
    intent: List an issue's blocking and related issues
    question: Which issues block this one or are blocked by it?
  phrasing_ops: 25
  slug: capy-issues-api
- baseURL: https://api.capy.ai
  baseurl_source: declared
  description: The models API from Capy — 1 operation(s) for models.
  name: Capy Models API
  phrasing_intents:
  - id: models.list
    intent: List available models
    question: Which models can my API key access?
  phrasing_ops: 1
  slug: capy-models-api
artifact_total: 102
collections:
- collection_type: open
  name: Capy automations API
  slug: open-capy-automations-api
- collection_type: open
  name: Capy automations browser-snapshots API
  slug: open-capy-browser-snapshots-api
- collection_type: open
  name: Capy automations environment-variables API
  slug: open-capy-environment-variables-api
- collection_type: open
  name: Capy automations models API
  slug: open-capy-models-api
- collection_type: open
  name: Capy automations projects API
  slug: open-capy-projects-api
- collection_type: open
  name: Capy automations sessions API
  slug: open-capy-sessions-api
- collection_type: open
  name: Capy automations setup API
  slug: open-capy-setup-api
- collection_type: open
  name: Capy automations snapshots API
  slug: open-capy-snapshots-api
- collection_type: open
  name: Capy automations tags API
  slug: open-capy-tags-api
- collection_type: open
  name: Capy automations tasks API
  slug: open-capy-tasks-api
- collection_type: open
  name: Capy automations threads API
  slug: open-capy-threads-api
- collection_type: open
  name: Capy automations usage API
  slug: open-capy-usage-api
common:
- group: commercial
  href: https://artifacts.apis.io/capy/finops/capy-finops.yml
  title: ''
  type: FinOps
  url: finops/capy-finops.yml
- group: design
  href: https://artifacts.apis.io/capy/rules/capy-rules.yml
  title: ''
  type: Spectral
  url: rules/capy-rules.yml
- group: design
  href: https://artifacts.apis.io/capy/json-ld/capy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/capy-context.jsonld
- group: design
  href: https://artifacts.apis.io/capy/vocabulary/capy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/capy-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/capy/cli/capy-cli.yml
  title: ''
  type: CLI
  url: cli/capy-cli.yml
- group: design
  href: https://artifacts.apis.io/capy/conventions/capy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/capy-conventions.yml
- group: other
  href: https://artifacts.apis.io/capy/hosts/capy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capy-hosts.yml
- group: other
  href: https://artifacts.apis.io/capy/vendors/capy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/capy-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://capy.ai/changelog
- group: commercial
  href: https://artifacts.apis.io/capy/plans/capy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/capy-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/capy/capabilities/capy-capability-edges.yml
  title: Capy Business Capability Map
  type: CapabilityMap
  url: capabilities/capy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/capy/overlays/capy-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/capy-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://capy.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.capy.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.capy.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.capy.ai/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.capy.ai/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.capy.ai/support
- group: company
  title: ''
  type: Blog
  url: https://capy.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://capy.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://capy.ai/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://capy.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://capy.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/capy/authentication/capy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/capy-authentication.yml
- group: design
  href: https://artifacts.apis.io/capy/conventions/capy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/capy-conventions.yml
- group: design
  href: https://artifacts.apis.io/capy/errors/capy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/capy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/capy/lifecycle/capy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/capy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/capy/data-model/capy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/capy-data-model.yml
- group: design
  href: https://artifacts.apis.io/capy/conformance/capy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/capy-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.capy.ai
- group: agent
  href: https://artifacts.apis.io/capy/mcp/capy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/capy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/capy/llms/capy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capy-llms.txt
- group: agent
  href: https://artifacts.apis.io/capy/agentic-access/capy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/capy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/capy/security/capy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/capy-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://capy.ai/security
- group: auth
  href: https://artifacts.apis.io/capy/security/capy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/capy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/capy/security/capy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/capy/terms/capy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/capy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/capy/privacy/capy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/capy/compliance/capy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/capy-compliance.yml
- group: other
  href: https://artifacts.apis.io/capy/eligibility/capy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/capy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/capy/ai-preferences/capy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/capy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/capy/data-license/capy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/capy-data-license.yml
created: '2026-07-17'
description: Capy is an AI software-engineering platform that orchestrates a fleet of cloud coding agents inside the apps a team already uses (Slack, Linear, GitHub). Each task runs in its own isolated Ubuntu VM where a captain agent plans and build agents execute — writing code, running end-to-end browser tests, migrating codebases, generating docs, triaging and fixing bugs, and opening pull requests for review. Capy supports multiple frontier models (GPT, Claude, Grok, Gemini) and exposes a REST API (bearer capy_ token) plus scheduled and webhook-triggered automations. Backed by CRV; SOC 2 Type II certified.
finops:
- has_sources: true
  method: derived
  name: Capy Finops
  primary_unit: 7 days
  service_category: ''
  slug: capy-finops
  template: false
image: https://capy.ai/_marketing/opengraph-image.png
json_schemas:
- name: AdmitReceiptEncoded
  property_count: 2
  slug: capy-admit-receipt-encoded
- name: AutomationCreatedEncoded
  property_count: 25
  slug: capy-automation-created-encoded
- name: AutomationEncoded
  property_count: 24
  slug: capy-automation-encoded
- name: AutomationPageEncoded
  property_count: 2
  slug: capy-automation-page-encoded
- name: AutomationWebhookBatchEncoded
  property_count: 19
  slug: capy-automation-webhook-batch-encoded
- name: AutomationWebhookBatchPageEncoded
  property_count: 2
  slug: capy-automation-webhook-batch-page-encoded
- name: CancelMessageOutcomeEncoded
  property_count: 1
  slug: capy-cancel-message-outcome-encoded
- name: CaptainDigestEncoded
  property_count: 3
  slug: capy-captain-digest-encoded
- name: CaptainEncoded
  property_count: 31
  slug: capy-captain-encoded
- name: CaptainListEncoded
  property_count: 1
  slug: capy-captain-list-encoded
- name: ConfigureReviewRequest
  property_count: 8
  slug: capy-configure-review-request
- name: CreateAutomationRequest
  property_count: 17
  slug: capy-create-automation-request
- name: CreateCaptainRequest
  property_count: 7
  slug: capy-create-captain-request
- name: CreateReviewFilterRuleRequest
  property_count: 2
  slug: capy-create-review-filter-rule-request
- name: CreateReviewIgnorePathsRequest
  property_count: 2
  slug: capy-create-review-ignore-paths-request
- name: CreateReviewRuleRequest
  property_count: 4
  slug: capy-create-review-rule-request
- name: CreateThreadRequest
  property_count: 12
  slug: capy-create-thread-request
- name: CrewListEncoded
  property_count: 1
  slug: capy-crew-list-encoded
- name: DeleteEnvironmentVariablesRequest
  property_count: 1
  slug: capy-delete-environment-variables-request
- name: EnvironmentVariableListEncoded
  property_count: 1
  slug: capy-environment-variable-list-encoded
- name: FileThreadsRequest
  property_count: 1
  slug: capy-file-threads-request
- name: FileThreadsResultEncoded
  property_count: 1
  slug: capy-file-threads-result-encoded
- name: FolderListEncoded
  property_count: 1
  slug: capy-folder-list-encoded
- name: FolderThreadPage
  property_count: 2
  slug: capy-folder-thread-page
- name: MessagePageEncoded
  property_count: 2
  slug: capy-message-page-encoded
- name: MessageVersionsEncoded
  property_count: 2
  slug: capy-message-versions-encoded
- name: PinThreadsRequest
  property_count: 2
  slug: capy-pin-threads-request
- name: ProjectEncoded
  property_count: 8
  slug: capy-project-encoded
- name: ProjectListEncoded
  property_count: 1
  slug: capy-project-list-encoded
- name: ReadThreadRequest
  property_count: 1
  slug: capy-read-thread-request
- name: RenameThreadRequest
  property_count: 1
  slug: capy-rename-thread-request
- name: ReviewBillingTransferStateEncoded
  property_count: 3
  slug: capy-review-billing-transfer-state-encoded
- name: ReviewFilterRuleEncoded
  property_count: 9
  slug: capy-review-filter-rule-encoded
- name: ReviewIgnorePathsEncoded
  property_count: 9
  slug: capy-review-ignore-paths-encoded
- name: ReviewRoundEncoded
  property_count: 23
  slug: capy-review-round-encoded
- name: ReviewRuleCreatedEncoded
  property_count: 1
  slug: capy-review-rule-created-encoded
- name: ReviewRuleListEncoded
  property_count: 2
  slug: capy-review-rule-list-encoded
- name: ReviewRuleReadEncoded
  property_count: 1
  slug: capy-review-rule-read-encoded
- name: ReviewRuleUpdatedEncoded
  property_count: 3
  slug: capy-review-rule-updated-encoded
- name: ReviewSettingsEncoded
  property_count: 10
  slug: capy-review-settings-encoded
- name: ReviewStartedEncoded
  property_count: 6
  slug: capy-review-started-encoded
- name: SendMessageRequest
  property_count: 7
  slug: capy-send-message-request
- name: SendNowOutcomeEncoded
  property_count: 2
  slug: capy-send-now-outcome-encoded
- name: SetEnvironmentVariablesRequest
  property_count: 1
  slug: capy-set-environment-variables-request
- name: StartReviewRequest
  property_count: 12
  slug: capy-start-review-request
- name: StreamEvent
  property_count: 0
  slug: capy-stream-event
- name: SubagentEncoded
  property_count: 13
  slug: capy-subagent-encoded
- name: SubagentPageEncoded
  property_count: 2
  slug: capy-subagent-page-encoded
- name: TaskEncoded
  property_count: 12
  slug: capy-task-encoded
- name: TaskPageEncoded
  property_count: 2
  slug: capy-task-page-encoded
- name: ThreadArchivedEncoded
  property_count: 29
  slug: capy-thread-archived-encoded
- name: ThreadEncoded
  property_count: 28
  slug: capy-thread-encoded
- name: ThreadPageEncoded
  property_count: 2
  slug: capy-thread-page-encoded
- name: TranscriptPageEncoded
  property_count: 3
  slug: capy-transcript-page-encoded
- name: UpdateReviewFilterRuleRequest
  property_count: 2
  slug: capy-update-review-filter-rule-request
- name: UpdateReviewIgnorePathsRequest
  property_count: 2
  slug: capy-update-review-ignore-paths-request
- name: UpdateReviewRuleRequest
  property_count: 4
  slug: capy-update-review-rule-request
- name: UsageReportEncoded
  property_count: 7
  slug: capy-usage-report-encoded
- name: UserListEncoded
  property_count: 1
  slug: capy-user-list-encoded
jsonld:
- class_count: 120
  name: Capy Context
  property_count: 269
  slug: capy-context
layout: provider
modified: '2026-07-18'
name: Capy
nav: Providers
network: true
overview: 'Capy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Automations API, Projects API, Tasks API, and 15 more. Tagged areas include Company, Artificial Intelligence, AI Coding Agents, Software Engineering, and Developer Tools.


  The Capy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Capy''s developer surface includes CLI, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 36 more developer resources.'
plans:
- name: Capy Plans Pricing
  plan_count: 8
  slug: capy-plans-pricing
- name: Capy Price Estimates
  plan_count: 0
  slug: capy-price-estimates
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Capy API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 9
  slug: capy-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.53
  coverage:
    artifact_dirs: 44
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 75.0
    developer_ergonomics: 65.1
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 66.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/capy/capy-2026-07-25T204458.png
security:
- kind: authentication
  name: Capy Authentication
  slug: capy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Capy Domain Security
  slug: capy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Capy Vulnerability Disclosure
  slug: capy-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Capy Trust Center
  slug: capy-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: inspect-a-capy-task-and-its-diff
  slug: capy-review-task-diff
  url: https://artifacts.apis.io/capy/skills/capy-review-task-diff.md
- name: run-a-capy-coding-thread
  slug: capy-run-coding-thread
  url: https://artifacts.apis.io/capy/skills/capy-run-coding-thread.md
- name: schedule-a-recurring-capy-automation
  slug: capy-schedule-automation
  url: https://artifacts.apis.io/capy/skills/capy-schedule-automation.md
slug: capy
tags:
- Company
- Artificial Intelligence
- AI Coding Agents
- Software Engineering
- Developer Tools
- Automation
- Code Review
- DevOps
website: https://capy.ai/
---
