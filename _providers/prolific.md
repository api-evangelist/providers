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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The aiTaskBuilder API from Prolific — 24 operation(s) for aitaskbuilder.
  name: Prolific aiTaskBuilder API
  phrasing_intents:
  - id: get-task-builder-batches
    intent: List AI Task Builder batches
    question: Which AI Task Builder batches exist in my workspace?
  - id: create-task-builder-batch
    intent: Create an AI Task Builder batch
    question: How do I create a batch to collect AI model responses?
  - id: get-task-builder-batch
    intent: Get an AI Task Builder batch
    question: What are the details of one AI Task Builder batch?
  - id: update-task-builder-batch
    intent: Update an AI Task Builder batch
    question: How do I change the instructions in an existing batch?
  - id: sync-task-builder-batch
    intent: Sync an AI Task Builder batch
    question: How do I generate tasks for datapoints appended to a batch's dataset?
  - id: get-batch-sync-status
    intent: Check an AI Task Builder batch sync
    question: Has my batch sync finished yet?
  - id: get-task-builder-batch-status
    intent: Get an AI Task Builder batch status
    question: Is my AI Task Builder batch ready to use?
  - id: setup-task-builder-batch
    intent: Set up an AI Task Builder batch
    question: How do I create the actual tasks in a batch?
  phrasing_ops: 31
  slug: prolific-aitaskbuilder-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The bonuses API from Prolific — 2 operation(s) for bonuses.
  name: Prolific Bonuses API
  phrasing_intents:
  - id: create-bonus-payments
    intent: Set up bonus payments to participants
    question: How do I pay participants a bonus for a study?
  - id: pay-bonus-payments
    intent: Pay a batch of bonus payments
    question: How do I actually pay the bonuses I set up?
  phrasing_ops: 2
  slug: prolific-bonuses-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The credentials API from Prolific — 2 operation(s) for credentials.
  name: Prolific Credentials API
  phrasing_intents:
  - id: list-credential-pools
    intent: List credential pools in a workspace
    question: Which credential pools exist in my workspace?
  - id: create-credential-pool
    intent: Create a credential pool
    question: How do I give participants pre-provisioned login credentials for a third-party site?
  - id: update-credential-pool
    intent: Add credentials to an existing pool
    question: Can I add more credentials to a pool I already created?
  phrasing_ops: 3
  slug: prolific-credentials-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  conformant_ops: 0
  description: The filters API from Prolific — 3 operation(s) for filters.
  name: Prolific Filters API
  phrasing_intents:
  - id: get-filters
    intent: List filters available for studies
    question: Which filters can I apply to a study or filterset?
  - id: get-filter-distribution
    intent: Get participant distribution for a filter
    question: How many participants fall into each category of a custom group filter?
  - id: get-eligible-count
    intent: Count participants passing filters
    question: How many participants pass every filter I apply?
  phrasing_ops: 3
  slug: prolific-filters-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The invitations API from Prolific — 1 operation(s) for invitations.
  name: Prolific Invitations API
  phrasing_intents:
  - id: create-invitation
    intent: Invite users to a workspace
    question: How do I invite new researchers to my workspace?
  phrasing_ops: 1
  slug: prolific-invitations-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The messages API from Prolific — 4 operation(s) for messages.
  name: Prolific Messages API
  phrasing_intents:
  - id: get-messages
    intent: List messages with a participant
    question: How do I read the messages I've had with a participant?
  - id: send-message
    intent: Message a participant
    question: How do I send a participant a message?
  - id: bulk-message-participants
    intent: Message several participants at once
    question: Can I message all participants in a study at once?
  - id: send-message-to-participant-group
    intent: Message a participant group
    question: How do I message a whole participant group?
  - id: get-unread-messages
    intent: List my unread messages
    question: Which messages have I not read yet?
  phrasing_ops: 5
  slug: prolific-messages-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The participantGroups API from Prolific — 3 operation(s) for participantgroups.
  name: Prolific Participant Groups API
  phrasing_intents:
  - id: get-participant-groups
    intent: List participant groups
    question: Which participant groups exist in my project?
  - id: create-participant-group
    intent: Create a participant group
    question: How do I create a group of participants for a study?
  - id: get-participant-group
    intent: Get a participant group
    question: What are the details of one participant group?
  - id: delete-participant-group
    intent: Delete a participant group
    question: How do I delete a participant group?
  - id: update-participant-group
    intent: Update a participant group
    question: Can I rename an existing participant group?
  - id: get-participant-group-participants
    intent: List participants in a group
    question: Who is in a particular participant group?
  - id: add-to-participant-group
    intent: Add participants to a group
    question: How do I add more participants to an existing group?
  - id: remove-from-participant-group
    intent: Remove participants from a group
    question: Can I take participants out of a group?
  phrasing_ops: 8
  slug: prolific-participantgroups-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The projects API from Prolific — 2 operation(s) for projects.
  name: Prolific Projects API
  phrasing_intents:
  - id: get-projects
    intent: List projects in a workspace
    question: Which studies are set up in my workspace?
  - id: create-project
    intent: Create a project
    question: How do I add a new study project to my workspace?
  - id: get-project
    intent: Get a project's details
    question: What are the details of one project?
  - id: update-project
    intent: Update a project
    question: How do I rename a project or change its description?
  phrasing_ops: 4
  slug: prolific-projects-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The rewardRecommendations API from Prolific — 1 operation(s) for rewardrecommendations.
  name: Prolific Reward Recommendations API
  phrasing_intents:
  - id: calculate-reward-recommendations
    intent: Calculate recommended participant reward rates
    question: What reward rate should I pay participants in my study?
  phrasing_ops: 1
  slug: prolific-rewardrecommendations-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The studies API from Prolific — 18 operation(s) for studies.
  name: Prolific Studies API
  phrasing_intents:
  - id: get-studies
    intent: List all studies
    question: Which studies do I have in my workspace?
  - id: create-study
    intent: Create a draft study
    question: How do I create a new study before publishing it?
  - id: get-project-studies
    intent: List a project's studies
    question: What studies are in one of my projects?
  - id: delete-project-study
    intent: Delete a study from a project
    question: Can I remove a draft study from a project?
  - id: get-study
    intent: Retrieve a study
    question: What are the details of a specific study?
  - id: delete-study
    intent: Delete a draft study
    question: Can I delete a draft study that hasn't been published yet?
  - id: update-study
    intent: Update a draft study
    question: Can I change the reward or estimated time on a draft study?
  - id: publish-study
    intent: Publish a draft study
    question: How do I publish a draft study so participants can take part?
  phrasing_ops: 21
  slug: prolific-studies-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The submissionFeedbackUpload API from Prolific — 1 operation(s) for submissionfeedbackupload.
  name: Prolific Submission Feedback Upload API
  phrasing_intents:
  - id: get-submission-feedback-upload-url
    intent: Get a URL to upload participant feedback
    question: How do I upload participant feedback after a study?
  phrasing_ops: 1
  slug: prolific-submissionfeedbackupload-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The submissions API from Prolific — 5 operation(s) for submissions.
  name: Prolific Submissions API
  phrasing_intents:
  - id: get-submissions
    intent: List submissions for a study
    question: Which participants have completed a study and what reward did they get?
  - id: get-submission
    intent: Get a submission
    question: What is the status and start time of one submission?
  - id: transition-submission
    intent: Approve or reject a submission
    question: How do I approve a participant's submission?
  - id: request-submission-return
    intent: Ask a participant to return their submission
    question: Can I ask a participant to return their submission?
  - id: bulk-approve-submissions
    intent: Pay participants by bulk approving submissions
    question: Can I pay many participants at once after they complete my study?
  phrasing_ops: 5
  slug: prolific-submissions-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The surveys API from Prolific — 5 operation(s) for surveys.
  name: Prolific Surveys API
  phrasing_intents:
  - id: get-surveys
    intent: List a researcher's surveys
    question: Which surveys have I created as a researcher?
  - id: create-survey
    intent: Create a survey
    question: How do I create a survey with questions?
  - id: get-survey
    intent: Get a survey
    question: What questions does one of my surveys contain?
  - id: delete-survey
    intent: Delete a survey
    question: How do I delete a survey I no longer need?
  - id: get-responses
    intent: List all responses to a survey
    question: How do I get every completed response to a survey?
  - id: create-response
    intent: Submit a participant's survey responses
    question: How do I record a participant's answers to a survey?
  - id: delete-responses
    intent: Delete all responses to a survey
    question: How do I clear every response from a survey?
  - id: get-summary
    intent: Summarize survey responses
    question: What do the aggregated responses to my survey look like?
  phrasing_ops: 10
  slug: prolific-surveys-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The users API from Prolific — 2 operation(s) for users.
  name: Prolific Users API
  phrasing_intents:
  - id: get-user
    intent: Check my Prolific account details
    question: How do I test my Prolific API token?
  - id: create-test-participant-for-researcher
    intent: Create a test participant for a researcher
    question: Can I create a test participant that skips fraud checks and onboarding?
  phrasing_ops: 2
  slug: prolific-users-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The webhooks API from Prolific — 5 operation(s) for webhooks.
  name: Prolific Webhooks API
  phrasing_intents:
  - id: get-event-types
    intent: List webhook event types
    question: Which event types can I subscribe to for webhooks?
  - id: get-secrets
    intent: List webhook secrets
    question: What webhook secrets do I have for a workspace?
  - id: create-secret
    intent: Generate a webhook signing secret
    question: How do I get a secret to verify webhook payloads?
  - id: get-subscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions have I created?
  - id: create-subscription
    intent: Create a webhook subscription
    question: How do I get notified at my URL when an event happens?
  - id: get-subscription
    intent: Get a webhook subscription
    question: What URL and event type does a webhook subscription use?
  - id: confirm-subscription
    intent: Confirm a webhook subscription
    question: How do I confirm a webhook subscription with its secret?
  - id: delete-subscription
    intent: Delete a webhook subscription
    question: How do I stop a webhook subscription permanently?
  phrasing_ops: 10
  slug: prolific-webhooks-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  conformant_ops: 1
  description: The wellKnownEndpoints API from Prolific — 1 operation(s) for wellknownendpoints.
  name: Prolific Well Known Endpoints API
  phrasing_intents:
  - id: get-study-jwks
    intent: Get the JWKS for verifying study JWTs
    question: Where do I get the public keys to verify JWTs signed by Prolific?
  phrasing_ops: 1
  slug: prolific-wellknownendpoints-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The workspaces API from Prolific — 3 operation(s) for workspaces.
  name: Prolific Workspaces API
  phrasing_intents:
  - id: get-workspaces
    intent: List my workspaces
    question: Which research workspaces do I belong to?
  - id: create-workspace
    intent: Create a workspace
    question: How do I create a new research workspace?
  - id: get-workspace
    intent: Get a workspace's details
    question: What are the details of one workspace?
  - id: update-workspace
    intent: Update a workspace
    question: How do I rename an existing workspace?
  - id: get-workspace-balance
    intent: Check a workspace's balance
    question: How much money is left in a workspace?
  phrasing_ops: 5
  slug: prolific-workspaces-api
- baseURL: https://api.prolific.com
  baseurl_source: declared
  description: The Filter Sets API from Prolific — 5 operation(s) for filter sets.
  name: Prolific Filter Sets API
  phrasing_intents:
  - id: get-filter-sets
    intent: List filter sets in a workspace
    question: Which filter sets are available in my workspace?
  - id: create-filter-set
    intent: Create a filter set from filters
    question: How do I save a list of filters as a reusable filter set?
  - id: get-filter-set
    intent: Get a filter set's details
    question: What filters are in a particular filter set?
  - id: delete-filter-set
    intent: Delete a filter set
    question: How do I permanently remove a filter set?
  - id: update-filter-set
    intent: Update a filter set's filters
    question: Can I change the filters inside an existing filter set?
  - id: clone-filter-set
    intent: Copy a filter set
    question: How do I make a copy of a filter set?
  - id: lock-filter-set
    intent: Lock a filter set for editing
    question: How do I prevent others from editing a filter set?
  - id: unlock-filter-set
    intent: Unlock a filter set for editing
    question: How do I allow editing on a locked filter set?
  phrasing_ops: 8
  slug: prolific-filter-sets-api
artifact_total: 47
asyncapis:
- description: ''
  name: Prolific Webhooks
  slug: prolific-webhooks
collections:
- collection_type: open
  name: API Reference aiTaskBuilder API
  slug: open-prolific-aitaskbuilder-api
- collection_type: open
  name: API Reference aiTaskBuilder bonuses API
  slug: open-prolific-bonuses-api
- collection_type: open
  name: API Reference aiTaskBuilder credentials API
  slug: open-prolific-credentials-api
- collection_type: open
  name: API Reference aiTaskBuilder filters API
  slug: open-prolific-filters-api
- collection_type: open
  name: API Reference aiTaskBuilder filterSets API
  slug: open-prolific-filtersets-api
- collection_type: open
  name: API Reference aiTaskBuilder invitations API
  slug: open-prolific-invitations-api
- collection_type: open
  name: API Reference aiTaskBuilder messages API
  slug: open-prolific-messages-api
- collection_type: open
  name: API Reference aiTaskBuilder participantGroups API
  slug: open-prolific-participantgroups-api
- collection_type: open
  name: API Reference aiTaskBuilder projects API
  slug: open-prolific-projects-api
- collection_type: open
  name: API Reference aiTaskBuilder rewardRecommendations API
  slug: open-prolific-rewardrecommendations-api
- collection_type: open
  name: API Reference aiTaskBuilder studies API
  slug: open-prolific-studies-api
- collection_type: open
  name: API Reference aiTaskBuilder submissionFeedbackUpload API
  slug: open-prolific-submissionfeedbackupload-api
- collection_type: open
  name: API Reference aiTaskBuilder submissions API
  slug: open-prolific-submissions-api
- collection_type: open
  name: API Reference aiTaskBuilder surveys API
  slug: open-prolific-surveys-api
- collection_type: open
  name: API Reference aiTaskBuilder users API
  slug: open-prolific-users-api
- collection_type: open
  name: API Reference aiTaskBuilder webhooks API
  slug: open-prolific-webhooks-api
- collection_type: open
  name: API Reference aiTaskBuilder wellKnownEndpoints API
  slug: open-prolific-wellknownendpoints-api
- collection_type: open
  name: API Reference aiTaskBuilder workspaces API
  slug: open-prolific-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/prolific/plans/prolific-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prolific-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/prolific/capabilities/prolific-capability-edges.yml
  title: Prolific Business Capability Map
  type: CapabilityMap
  url: capabilities/prolific-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.prolific.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.prolific.com/documentation/get-started/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prolific.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.prolific.com/api-reference.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.prolific.com/documentation/get-started/your-first-data-collection
- group: operate
  title: ''
  type: Support
  url: https://researcher-help.prolific.com/en
- group: company
  title: ''
  type: Blog
  url: https://www.prolific.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prolific-oss
- group: commercial
  title: ''
  type: Pricing
  url: https://www.prolific.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.prolific.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prolific.com/privacy-and-legal
- group: auth
  title: ''
  type: Security
  url: https://www.prolific.com/prolific-security-overview
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prolific.com
- group: docs
  href: https://artifacts.apis.io/prolific/openapi/_original/prolific-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/prolific-openapi-original.yml
- group: auth
  href: https://artifacts.apis.io/prolific/authentication/prolific-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prolific-authentication.yml
- group: agent
  href: https://artifacts.apis.io/prolific/llms/prolific-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prolific-llms.txt
- group: build
  href: https://artifacts.apis.io/prolific/packages/prolific-packages.yml
  title: ''
  type: Packages
  url: packages/prolific-packages.yml
- group: build
  href: https://artifacts.apis.io/prolific/packages/prolific-packages.yml
  title: ''
  type: SDKs
  url: packages/prolific-packages.yml
- group: build
  href: https://artifacts.apis.io/prolific/cli/prolific-cli.yml
  title: ''
  type: CLI
  url: cli/prolific-cli.yml
- group: agent
  href: https://artifacts.apis.io/prolific/mcp/prolific-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prolific-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prolific/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/prolific/well-known/prolific-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prolific-well-known.yml
- group: design
  href: https://artifacts.apis.io/prolific/asyncapi/prolific-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/prolific-webhooks.yml
- group: design
  href: https://artifacts.apis.io/prolific/conventions/prolific-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prolific-conventions.yml
- group: design
  href: https://artifacts.apis.io/prolific/conventions/prolific-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/prolific-conventions.yml
- group: design
  href: https://artifacts.apis.io/prolific/errors/prolific-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prolific-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prolific/lifecycle/prolific-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prolific-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prolific/conformance/prolific-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prolific-conformance.yml
- group: design
  href: https://artifacts.apis.io/prolific/data-model/prolific-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prolific-data-model.yml
- group: start
  href: https://artifacts.apis.io/prolific/sandbox/prolific-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/prolific-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/prolific/security/prolific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prolific-domain-security.yml
- group: other
  href: https://artifacts.apis.io/prolific/overlays/prolific-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/prolific-openapi-overlay.yaml
- group: company
  title: ''
  type: Blog
  url: https://www.prolific.com/resources/blog
created: '2026-07-17'
description: 'Prolific is a platform for high-quality human data collection, connecting researchers and AI/ML teams with a vetted pool of verified participants for online studies, surveys, and human-feedback tasks (preference tuning, safety evals, benchmarks, RLHF). Its public REST API (api.prolific.com, OpenAPI 3.1) automates the full workflow: create and cost studies, target participants with demographic filters and filter sets, launch and monitor recruitment, review and approve submissions, pay rewards and bonuses, message participants, run AI Task Builder batches, and receive HMAC-signed webhooks. Prolific also ships a Go CLI and an official Model Context Protocol server for agent-driven study workflows. Trusted by Google, Hugging Face, and academic and government researchers.'
finops:
- has_sources: true
  method: derived
  name: Prolific Finops
  primary_unit: platform fee on participant reward
  service_category: ''
  slug: prolific-finops
  template: false
image: https://www.prolific.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at registry.modelcontextprotocol.io.
  name: Prolific MCP Server
  slug: prolific-mcp-yml
modified: '2026-07-20'
name: Prolific
nav: Providers
network: true
overview: 'Prolific publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including aiTaskBuilder API, Bonuses API, Credentials API, and 15 more. Tagged areas include Company, Artificial Intelligence, Human Data, Research, and Participant Recruitment.


  The Prolific catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Prolific''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: Prolific Plans Pricing
  plan_count: 4
  slug: prolific-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Prolific API Rules
  rule_count: 55
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 9
  slug: prolific-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.09
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 65.3
    developer_ergonomics: 80.8
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 57.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prolific/prolific-2026-08-17T081352.png
security:
- kind: authentication
  name: Prolific Authentication
  slug: prolific-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Prolific Domain Security
  slug: prolific-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: Create, cost, and launch a Prolific study
  slug: prolific-launch-study
  url: https://artifacts.apis.io/prolific/skills/prolific-launch-study.md
- name: Review submissions and pay bonuses
  slug: prolific-review-submissions
  url: https://artifacts.apis.io/prolific/skills/prolific-review-submissions.md
- name: Subscribe to and verify Prolific webhooks
  slug: prolific-subscribe-webhooks
  url: https://artifacts.apis.io/prolific/skills/prolific-subscribe-webhooks.md
- name: Target participants with filters and filter sets
  slug: prolific-target-participants
  url: https://artifacts.apis.io/prolific/skills/prolific-target-participants.md
slug: prolific
tags:
- Company
- Artificial Intelligence
- Human Data
- Research
- Participant Recruitment
- Surveys
- Human Feedback
- RLHF
- Data Collection
website: https://www.prolific.com/
---
