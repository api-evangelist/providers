---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Inngest Agentic Access
  operation_count: 56
  slug: inngest-agentic-access
  summary_line: 56 operations · 22 acting
api_count: 1
apis:
- baseURL: https://api.inngest.com
  baseurl_source: declared
  description: Account-level details for the authenticated user.
  name: Inngest Account API
  phrasing_intents:
  - id: V2_FetchAccount
    intent: Get my Inngest account
    question: Which Inngest account is my API key authenticated against?
  phrasing_ops: 1
  slug: inngest-account-api
- baseURL: https://api.inngest.com
  baseurl_source: declared
  description: Sync app endpoints exposing Inngest functions.
  name: Inngest Apps API
  phrasing_intents:
  - id: V2_GetApps
    intent: List active Inngest apps
    question: Which Inngest apps are active in my environment?
  - id: V2_GetApp
    intent: Get an Inngest app
    question: How do I see the details of one Inngest app?
  - id: V2_SyncApp
    intent: Sync an Inngest app
    question: How do I sync an Inngest app with a new endpoint URL?
  phrasing_ops: 3
  slug: inngest-apps-api
- baseURL: https://api.inngest.com
  baseurl_source: declared
  description: Manage production and branch environments for an account.
  name: Inngest Environments API
  phrasing_intents:
  - id: V2_FetchAccountEnvs
    intent: List custom environments
    question: Which custom environments exist in my Inngest account?
  - id: V2_CreateEnv
    intent: Create a custom environment
    question: How do I create a new custom environment?
  - id: V2_PatchEnv
    intent: Archive or unarchive an environment
    question: How do I archive an environment so it's no longer used?
  phrasing_ops: 3
  slug: inngest-environments-api
- baseURL: https://api.inngest.com
  baseurl_source: declared
  description: Send and inspect events that trigger Inngest functions.
  name: Inngest Events API
  phrasing_intents:
  - id: V2_SendEvent
    intent: Send a test event
    question: How do I send a test event to Inngest for debugging?
  phrasing_ops: 1
  slug: inngest-events-api
- baseURL: https://api.inngest.com
  baseurl_source: declared
  description: List and invoke deployed Inngest functions.
  name: Inngest Functions API
  phrasing_intents:
  - id: V2_GetFunctions
    intent: List an app's functions
    question: Which functions are configured in my Inngest app?
  - id: V2_GetFunction
    intent: Get a function's config and status
    question: What is the configuration and status of one function in my app?
  - id: V2_InvokeFunction
    intent: Invoke a function
    question: How do I trigger a function in my app?
  phrasing_ops: 3
  slug: inngest-functions-api
- baseURL: https://api.inngest.com
  baseurl_source: declared
  description: Manage event keys and signing keys per environment.
  name: Inngest Keys API
  phrasing_intents:
  - id: V2_FetchAccountEventKeys
    intent: List an account's event keys
    question: Which event keys does my Inngest account have?
  - id: V2_FetchAccountSigningKeys
    intent: List an account's signing keys
    question: What signing keys are configured for my account?
  phrasing_ops: 2
  slug: inngest-keys-api
- baseURL: https://api.inngest.com
  baseurl_source: declared
  description: Fetch the status, jobs, and trace trees of function runs.
  name: Inngest Runs API
  phrasing_intents:
  - id: V2_ListFunctionRuns
    intent: List runs of one function
    question: Which runs of a single function succeeded or failed?
  - id: V2_GetEventRuns
    intent: List runs triggered by an event
    question: Which functions ran in response to a specific event?
  - id: V2_ListRuns
    intent: List all function runs
    question: What runs have happened across my whole app?
  - id: V2_GetFunctionRun
    intent: Get a function run
    question: What happened in one specific function run?
  - id: V2_CancelRun
    intent: Cancel an in-progress function run
    question: Can I stop a function run that is still running?
  - id: V2_Rerun
    intent: Rerun a function run
    question: Can I replay a failed function run with the same event data?
  - id: V2_CreateScore
    intent: Score a function run
    question: Can I submit scores for a function run to help experiments?
  - id: V2_GetFunctionTrace
    intent: Get the trace of a function run
    question: What steps did a function run take and in what order?
  phrasing_ops: 8
  slug: inngest-runs-api
- baseURL: https://api.inngest.com
  baseurl_source: declared
  description: Manage inbound webhooks that translate third-party payloads into Inngest events.
  name: Inngest Webhooks API
  phrasing_intents:
  - id: V2_ListWebhooks
    intent: List webhooks in an environment
    question: Which webhooks are configured in my staging environment?
  - id: V2_CreateWebhook
    intent: Create a webhook for events
    question: How do I receive events at a URL I provide?
  phrasing_ops: 2
  slug: inngest-webhooks-api
- baseURL: https://api.inngest.com
  baseurl_source: declared
  description: Inspect experiment variants and aggregates
  name: Inngest Experiments API
  phrasing_intents:
  - id: V2_ListExperiments2
    intent: List A/B experiments on a function
    question: Which A/B experiments have been run on a function in my app?
  - id: V2_GetExperiment
    intent: Get an experiment's variant results
    question: How did each variant of an A/B experiment perform?
  - id: V2_ListExperiments
    intent: List observed function experiments
    question: How do I see the experiment runs of a function in Inngest?
  phrasing_ops: 3
  slug: inngest-experiments-api
- baseURL: https://api.inngest.com
  baseurl_source: declared
  description: Query event and function data
  name: Inngest Insights API
  phrasing_intents:
  - id: V2_ListInsightsEventSchemas
    intent: List event type schemas
    question: What event type schemas are available to query?
  - id: V2_QueryInsights
    intent: Run an Insights SQL query
    question: Can I run a SQL query against Inngest Insights?
  - id: V2_QueryInsightsPrompt
    intent: Turn a prompt into an Insights SQL query
    question: Can I write an Insights query in plain English?
  - id: V2_ListInsightsTables
    intent: List tables available to Insights
    question: Which tables can I query with the Insights query endpoint?
  phrasing_ops: 4
  slug: inngest-insights-api
- baseURL: https://api.inngest.com
  baseurl_source: declared
  description: Partner account management
  name: Inngest Partner API
  phrasing_intents:
  - id: V2_FetchPartnerAccounts
    intent: List partner sub-accounts
    question: Which sub-accounts have I created as a partner?
  - id: V2_CreatePartnerAccount
    intent: Create a partner sub-account
    question: How do I create a sub-account for a customer?
  phrasing_ops: 2
  slug: inngest-partner-api-api
- baseURL: https://api.inngest.com
  baseurl_source: declared
  description: Create and manage isolated compute sandboxes
  name: Inngest Sandboxes API
  slug: inngest-sandboxes-api
- baseURL: https://api.inngest.com
  baseurl_source: declared
  description: Inspect session-grouped runs
  name: Inngest Sessions API
  phrasing_intents:
  - id: V2_ListSessionKeys
    intent: List session keys
    question: Which session keys have been observed in my environment?
  - id: V2_ListSessions
    intent: List sessions for a session key
    question: What sessions exist for a given session key?
  - id: V2_ListSessionRuns
    intent: List runs of a session
    question: Which runs belong to a particular session?
  phrasing_ops: 3
  slug: inngest-sessions-api
artifact_total: 85
asyncapis:
- description: ''
  name: Inngest Webhooks
  slug: inngest-webhooks
collections:
- collection_type: postman
  name: Inngest REST Account API
  slug: postman-inngest-account-api
- collection_type: postman
  name: Inngest REST Account Apps API
  slug: postman-inngest-apps-api
- collection_type: postman
  name: Inngest REST Account Environments API
  slug: postman-inngest-environments-api
- collection_type: postman
  name: Inngest REST Account Events API
  slug: postman-inngest-events-api
- collection_type: postman
  name: Inngest REST Account Functions API
  slug: postman-inngest-functions-api
- collection_type: postman
  name: Inngest REST Account Keys API
  slug: postman-inngest-keys-api
- collection_type: postman
  name: Inngest REST Account Runs API
  slug: postman-inngest-runs-api
- collection_type: postman
  name: Inngest REST Account Webhooks API
  slug: postman-inngest-webhooks-api
- collection_type: open
  name: Inngest REST Account API
  slug: open-inngest-account-api
- collection_type: open
  name: Inngest REST Account Apps API
  slug: open-inngest-apps-api
- collection_type: open
  name: Inngest REST Account Environments API
  slug: open-inngest-environments-api
- collection_type: open
  name: Inngest REST Account Events API
  slug: open-inngest-events-api
- collection_type: open
  name: Inngest REST Account Functions API
  slug: open-inngest-functions-api
- collection_type: open
  name: Inngest REST Account Keys API
  slug: open-inngest-keys-api
- collection_type: open
  name: Inngest REST Account Runs API
  slug: open-inngest-runs-api
- collection_type: open
  name: Inngest REST Account Webhooks API
  slug: open-inngest-webhooks-api
- collection_type: open
  name: Inngest REST API
  slug: open-inngest
common:
- group: design
  href: https://artifacts.apis.io/inngest/asyncapi/inngest-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/inngest-webhooks.yml
- group: build
  href: https://artifacts.apis.io/inngest/mcp/inngest-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/inngest-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/inngest/mcp/inngest-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/inngest-mcp.yml
- group: design
  href: https://artifacts.apis.io/inngest/rules/inngest-rules.yml
  title: ''
  type: Spectral
  url: rules/inngest-rules.yml
- group: design
  href: https://artifacts.apis.io/inngest/rules/inngest-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/inngest-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/inngest/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/inngest/data-model/inngest-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inngest-data-model.yml
- group: design
  href: https://artifacts.apis.io/inngest/conventions/inngest-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/inngest-conventions.yml
- group: design
  href: https://artifacts.apis.io/inngest/conventions/inngest-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inngest-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.inngest.com/security
- group: design
  href: https://artifacts.apis.io/inngest/errors/inngest-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inngest-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inngest/conformance/inngest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inngest-conformance.yml
- group: other
  href: https://artifacts.apis.io/inngest/overlays/inngest-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/inngest-account-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/inngest/llms/inngest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inngest-llms.txt
- group: agent
  href: https://artifacts.apis.io/inngest/well-known/inngest-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inngest-well-known.yml
- group: other
  href: https://artifacts.apis.io/inngest/hosts/inngest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inngest-hosts.yml
- group: build
  href: https://artifacts.apis.io/inngest/integrations/inngest-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/inngest-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/inngest/vendors/inngest-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inngest-vendors.yml
- group: build
  href: https://artifacts.apis.io/inngest/packages/inngest-packages.yml
  title: ''
  type: Packages
  url: packages/inngest-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.inngest.com/uses/webhooks
- group: company
  title: ''
  type: Newsroom
  url: https://www.inngest.com/press
- group: commercial
  href: https://artifacts.apis.io/inngest/plans/inngest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inngest-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/inngest/rate-limits/inngest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inngest-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inngest/finops/inngest-finops.yml
  title: ''
  type: FinOps
  url: finops/inngest-finops.yml
- group: other
  href: https://artifacts.apis.io/inngest/capabilities/inngest-capability-edges.yml
  title: Inngest Business Capability Map
  type: CapabilityMap
  url: capabilities/inngest-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.inngest.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/inngest/inngest/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/inngest/inngest/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/inngest/inngest/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/inngest/inngest/blob/main/docs/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/inngest/overview
- group: agent
  href: https://artifacts.apis.io/inngest/agentic-access/inngest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inngest-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/inngest/security/inngest-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inngest-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inngest/security/inngest-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inngest-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inngest/security/inngest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inngest-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/inngest/authentication/inngest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inngest-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/inngest-inc
- group: start
  title: ''
  type: Portal
  url: https://www.inngest.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.inngest.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.inngest.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.inngest.com/docs/getting-started/nextjs-quick-start
- group: company
  title: ''
  type: Blog
  url: https://www.inngest.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.inngest.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.inngest.com/pricing
- group: company
  title: ''
  type: About
  url: https://www.inngest.com/about
- group: start
  title: ''
  type: Signup
  url: https://app.inngest.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.inngest.com
- group: operate
  title: ''
  type: Support
  url: https://app.inngest.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inngest.com
- group: operate
  title: ''
  type: RoadMap
  url: https://roadmap.inngest.com/roadmap
- group: operate
  title: ''
  type: FAQ
  url: https://www.inngest.com/docs/faq
- group: commercial
  title: ''
  type: Privacy
  url: https://www.inngest.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inngest.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.inngest.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.inngest.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.inngest.com/contact
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/inngest
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/inngest/inngest
- group: operate
  title: ''
  type: Discord
  url: https://www.inngest.com/discord
- group: other
  title: ''
  type: X
  url: https://x.com/inngest
- group: company
  title: ''
  type: Bluesky
  url: https://bsky.app/profile/inngest.com
- group: other
  title: ''
  type: SelfHosting
  url: https://www.inngest.com/docs/self-hosting
- group: other
  title: ''
  type: DockerImage
  url: https://hub.docker.com/r/inngest/inngest
- group: other
  title: ''
  type: HelmChart
  url: https://github.com/inngest/inngest-helm
- group: build
  title: ''
  type: CLI
  url: https://cli.inngest.com/install.sh
- group: other
  title: ''
  type: DevServer
  url: https://www.inngest.com/docs/dev-server
- group: build
  title: ''
  type: SDKs
  url: https://www.inngest.com/docs/sdk/overview
- group: build
  title: ''
  type: TypeScriptSDK
  url: https://github.com/inngest/inngest-js
- group: build
  title: ''
  type: PythonSDK
  url: https://github.com/inngest/inngest-py
- group: build
  title: ''
  type: GoSDK
  url: https://github.com/inngest/inngestgo
- group: build
  title: ''
  type: KotlinSDK
  url: https://github.com/inngest/inngest-kt
- group: build
  title: ''
  type: RustSDK
  url: https://github.com/inngest/inngest-rs
- group: build
  title: ''
  type: BrowserSDK
  url: https://github.com/inngest/inngest-browser
- group: build
  title: ''
  type: DenoSDK
  url: https://github.com/inngest/inngest-deno
- group: other
  title: ''
  type: AgentKit
  url: https://agentkit.inngest.com
- group: build
  title: ''
  type: AgentKitGitHubRepo
  url: https://github.com/inngest/agent-kit
- group: design
  title: ''
  type: WorkflowKit
  url: https://github.com/inngest/workflow-kit
- group: docs
  title: ''
  type: EventSchemas
  url: https://github.com/inngest/event-schemas
- group: build
  title: ''
  type: GitHubAction
  url: https://github.com/inngest/setup-inngest
- group: build
  title: ''
  type: GitHubAction
  url: https://github.com/inngest/action-deploy-functions
- group: build
  title: ''
  type: GitHubAction
  url: https://github.com/inngest/action-test-functions
- group: build
  title: ''
  type: Sample
  url: https://github.com/inngest/inngest-demo
- group: build
  title: ''
  type: Sample
  url: https://github.com/inngest/inngest-demo-app
- group: build
  title: ''
  type: Sample
  url: https://github.com/inngest/multi-tenant-rag-example
- group: build
  title: ''
  type: Sample
  url: https://github.com/inngest/Context-Engineering-with-Inngest
- group: build
  title: ''
  type: NetlifyPlugin
  url: https://github.com/inngest/netlify-plugin-inngest
- group: docs
  title: ''
  type: AsyncAPIGenerator
  url: https://github.com/inngest/inngest-asyncapi
- group: other
  title: ''
  type: HomebrewTap
  url: https://github.com/inngest/homebrew-tap
- group: agent
  title: ''
  type: LlmsText
  url: https://api-docs.inngest.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/inngest/terms/inngest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inngest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inngest/privacy/inngest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inngest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/inngest/compliance/inngest-compliance.yml
  title: ''
  type: Attestations
  url: compliance/inngest-compliance.yml
- group: other
  href: https://artifacts.apis.io/inngest/eligibility/inngest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inngest-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/inngest/ai-preferences/inngest-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/inngest-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/inngest/data-license/inngest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inngest-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inngest/inngest-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inngest/inngest-codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inngest/inngest-claude-code-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inngest/agents-sdk-demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inngest/inngest-grok-plugin
coverage:
  checked: '2026-12-09'
  detail: Inngest documentation pages are HTML rendered via Gitbook with no OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://www.inngest.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-03'
description: Inngest is an event-driven durable execution platform for background jobs, step functions, scheduled workflows, and AI agent orchestration. It exposes a v1 event ingestion and run inspection API, a v2 management API (accounts, environments, apps, webhooks, keys, function invocation, runs, traces), official SDKs for TypeScript, Python, Go, and Kotlin, AgentKit for multi-agent systems, Connect for persistent worker connections, Realtime streaming, Signals, Durable Endpoints, Insights (SQL over events and runs), and a heavily-marketed local Dev Server CLI.
examples:
- key_count: 2
  name: Inngest Create Webhook Example
  slug: inngest-create-webhook-example
- key_count: 2
  name: Inngest Get Run Example
  slug: inngest-get-run-example
- key_count: 2
  name: Inngest Get Trace Example
  slug: inngest-get-trace-example
- key_count: 2
  name: Inngest Invoke Function Example
  slug: inngest-invoke-function-example
- key_count: 2
  name: Inngest List Environments Example
  slug: inngest-list-environments-example
- key_count: 2
  name: Inngest List Functions Example
  slug: inngest-list-functions-example
- key_count: 2
  name: Inngest Send Event Example
  slug: inngest-send-event-example
finops:
- has_sources: true
  method: derived
  name: Inngest Finops
  primary_unit: second per vcpu
  service_category: ''
  slug: inngest-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/inngest.png
json_schemas:
- name: apiHttpBody
  property_count: 3
  slug: inngest-api-http-body
- name: InngestEnvironment
  property_count: 4
  slug: inngest-environment
- name: InngestEvent
  property_count: 6
  slug: inngest-event
- name: InngestFunction
  property_count: 4
  slug: inngest-function
- name: InngestRun
  property_count: 8
  slug: inngest-run
- name: InngestTraceSpan
  property_count: 9
  slug: inngest-trace-span
- name: v2CreateAccountRequest
  property_count: 2
  slug: inngest-v2-create-account-request
- name: v2CreateAccountResponse
  property_count: 2
  slug: inngest-v2-create-account-response
- name: v2CreateSandboxRequest
  property_count: 6
  slug: inngest-v2-create-sandbox-request
- name: V2ExecSandboxBody
  property_count: 4
  slug: inngest-v2-exec-sandbox-body
- name: v2FetchAccountsResponse
  property_count: 3
  slug: inngest-v2-fetch-accounts-response
- name: v2GetExperimentResponse
  property_count: 2
  slug: inngest-v2-get-experiment-response
- name: v2ListExperimentsResponse
  property_count: 3
  slug: inngest-v2-list-experiments-response
- name: v2ListInsightsEventSchemasResponse
  property_count: 3
  slug: inngest-v2-list-insights-event-schemas-response
- name: v2ListInsightsTablesResponse
  property_count: 2
  slug: inngest-v2-list-insights-tables-response
- name: v2ListSandboxProcessesResponse
  property_count: 3
  slug: inngest-v2-list-sandbox-processes-response
- name: v2ListSandboxSnapshotsResponse
  property_count: 3
  slug: inngest-v2-list-sandbox-snapshots-response
- name: v2ListSandboxesResponse
  property_count: 3
  slug: inngest-v2-list-sandboxes-response
- name: v2ListSessionKeysResponse
  property_count: 3
  slug: inngest-v2-list-session-keys-response
- name: v2ListSessionRunsResponse
  property_count: 3
  slug: inngest-v2-list-session-runs-response
- name: v2ListSessionsResponse
  property_count: 3
  slug: inngest-v2-list-sessions-response
- name: v2QueryInsightsPromptRequest
  property_count: 1
  slug: inngest-v2-query-insights-prompt-request
- name: v2QueryInsightsPromptResponse
  property_count: 2
  slug: inngest-v2-query-insights-prompt-response
- name: v2QueryInsightsRequest
  property_count: 1
  slug: inngest-v2-query-insights-request
- name: v2QueryInsightsResponse
  property_count: 2
  slug: inngest-v2-query-insights-response
- name: InngestWebhook
  property_count: 4
  slug: inngest-webhook
json_structures:
- name: Inngest Event Structure
  property_count: 0
  slug: inngest-event-structure
- name: Inngest Run Structure
  property_count: 0
  slug: inngest-run-structure
- name: Inngest Trace Structure
  property_count: 0
  slug: inngest-trace-structure
jsonld:
- class_count: 17
  name: Inngest Context
  property_count: 32
  slug: inngest-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.inngest.com requiring OAuth.
  name: Inngest MCP Server
  slug: inngest-mcp-yml
modified: '2026-05-22'
name: Inngest
nav: Providers
network: true
overview: 'Inngest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Apps API, Environments API, and 10 more. Tagged areas include AI Agents, Agent Kit, Background Jobs, Connect, and Cron Jobs.


  The Inngest catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Inngest''s developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, engineering blog, changelog, and 93 more developer resources.'
plans:
- name: Inngest Plans Pricing
  plan_count: 7
  slug: inngest-plans-pricing
- name: Inngest Price Estimates
  plan_count: 0
  slug: inngest-price-estimates
random_paper: 0
rate_limits:
- limit_count: 8
  name: Inngest Rate Limits
  slug: inngest-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Inngest — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: inngest-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Inngest API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: inngest-rules
score:
  band: exemplar
  composite: 73.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.47
  coverage:
    artifact_dirs: 49
    catalog_earned: 82.8
    catalog_earned_first_party: 12.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 28.0
    contract_quality: 76.7
    developer_ergonomics: 75.0
    discoverability: 76.7
    operational_transparency: 61.9
  previous_composite: 73.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inngest/inngest-2026-06-20T183358.png
security:
- kind: authentication
  name: Inngest Authentication
  slug: inngest-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Inngest Domain Security
  slug: inngest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Inngest Vulnerability Disclosure
  slug: inngest-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Inngest Trust Center
  slug: inngest-trust-center
  summary_line: SOC 2
skill_count: 5
skills:
- name: inngest-cancel-run
  slug: inngest-cancel-run
  url: https://artifacts.apis.io/inngest/skills/inngest-cancel-run.md
- name: inngest-create-exec-destroy-sandbox
  slug: inngest-create-exec-destroy-sandbox
  url: https://artifacts.apis.io/inngest/skills/inngest-create-exec-destroy-sandbox.md
- name: inngest-invoke-function
  slug: inngest-invoke-function
  url: https://artifacts.apis.io/inngest/skills/inngest-invoke-function.md
- name: inngest-sync-app
  slug: inngest-sync-app
  url: https://artifacts.apis.io/inngest/skills/inngest-sync-app.md
- name: inngest-webhooks-create-and-list
  slug: inngest-webhooks-create-and-list
  url: https://artifacts.apis.io/inngest/skills/inngest-webhooks-create-and-list.md
slug: inngest
tags:
- AI Agents
- Agent Kit
- Background Jobs
- Connect
- Cron Jobs
- Dev Server
- Durable Endpoints
- Durable Execution
- Event-Driven
- Insights
- Orchestration
- Queues
- Real-Time
- Self-Hosting
- Serverless
- Signals
- Step Functions
- Webhook
- Workflows
website: https://www.inngest.com/
---
