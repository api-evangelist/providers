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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 0
  name: E2B Agentic Access
  operation_count: 84
  slug: e2b-dev-agentic-access
  summary_line: 84 operations · 46 acting
api_count: 3
apis:
- description: 'Higher-level SDK on top of the Sandbox API that exposes a Jupyter-style code interpreter for LLM-driven Python and JavaScript execution. Returns structured execution results including stdout, stderr, '
  name: E2B Code Interpreter SDK
  slug: e2b-code-interpreter-api
- description: Sandbox flavor that boots a Linux desktop environment with a noVNC stream and exposes mouse, keyboard, screenshot, and window-management primitives. Built for computer-use agents pairing vision-capabl
  name: E2B Desktop Sandbox SDK
  slug: e2b-desktop-api
- baseURL: https://api.e2b.app
  baseurl_source: declared
  description: The events API from E2B — 2 operation(s) for events.
  name: E2B Events API
  phrasing_intents:
  - id: getEventsSandbox
    intent: List events for one sandbox
    question: What events happened in a specific sandbox?
  - id: listEventsSandboxes
    intent: List events across all team sandboxes
    question: What events have happened across every sandbox in my team?
  phrasing_ops: 2
  slug: e2b-dev-events-api
- baseURL: https://api.e2b.app
  baseurl_source: declared
  description: The sandboxes API from E2B — 13 operation(s) for sandboxes.
  name: E2B Sandboxes API
  slug: e2b-dev-sandboxes-api
- baseURL: https://api.e2b.app
  baseurl_source: declared
  description: The tags API from E2B — 2 operation(s) for tags.
  name: E2B Tags API
  phrasing_intents:
  - id: postTemplatesTags
    intent: Assign tags to a template build
    question: How do I tag a template build so I can find it later?
  - id: deleteTemplatesTags
    intent: Delete tags from templates
    question: How do I remove tags from a template?
  - id: getTemplateTags
    intent: List tags on a template
    question: What tags are assigned to a template?
  phrasing_ops: 3
  slug: e2b-dev-tags-api
- baseURL: https://api.e2b.app
  baseurl_source: declared
  description: The templates API from E2B — 11 operation(s) for templates.
  name: E2B Templates API
  phrasing_intents:
  - id: postTemplatesV3
    intent: Create a template (v3)
    question: How do I create a new template with the v3 endpoint?
  - id: listTemplatesV2
    intent: List templates (v2)
    question: Which templates exist on my team using the v2 list?
  - id: getTemplateFile
    intent: Get a build upload link for a template
    question: Where do I upload the build layer files for a template?
  - id: listTemplates
    intent: List templates (legacy)
    question: What templates exist on my team with the legacy list?
  - id: getTemplate
    intent: List builds for a template
    question: What builds exist for a template?
  - id: deleteTemplate
    intent: Delete a template
    question: How do I delete a template?
  - id: patchTemplate
    intent: Update a template (legacy)
    question: Can I make a template public with the legacy update?
  - id: postTemplateBuildV2
    intent: Start a template build (v2)
    question: How do I start a build of a template with the v2 endpoint?
  phrasing_ops: 12
  slug: e2b-dev-templates-api
- baseURL: https://api.e2b.app
  baseurl_source: declared
  description: The volumes API from E2B — 5 operation(s) for volumes.
  name: E2B Volumes API
  phrasing_intents:
  - id: listVolumes
    intent: List team volumes
    question: Which team volumes do we have?
  - id: postVolumes
    intent: Create a team volume
    question: How do I create a new volume for my team?
  - id: getVolume
    intent: Get a team volume's info
    question: What are the details of one team volume?
  - id: deleteVolume
    intent: Delete a team volume
    question: How do I delete a volume from my team?
  - id: getVolumecontentByVolumeIDPath
    intent: Get a volume path's info
    question: What are the details of a specific path inside a volume?
  - id: patchVolumecontentByVolumeIDPath
    intent: Update a volume path's metadata
    question: How do I change the owner or mode of a path inside a volume?
  - id: deleteVolumecontentByVolumeIDPath
    intent: Delete a path in a volume
    question: How do I delete a file or directory path from a volume?
  - id: getVolumecontentByVolumeIDDir
    intent: List a directory inside a volume
    question: What files and directories are inside a path in a volume?
  phrasing_ops: 11
  slug: e2b-dev-volumes-api
- baseURL: https://api.e2b.app
  baseurl_source: declared
  description: The webhooks API from E2B — 2 operation(s) for webhooks.
  name: E2B Webhooks API
  phrasing_intents:
  - id: postEventsWebhooks
    intent: Register an event webhook
    question: How do I send events to my own endpoint when something happens?
  - id: listEventsWebhooks
    intent: List registered event webhooks
    question: Which webhooks are registered to receive my events?
  - id: getEventsWebhook
    intent: Get a registered webhook
    question: What URL and events does a specific webhook send to?
  - id: patchEventsWebhook
    intent: Update a registered webhook
    question: Can I change the URL an existing webhook posts to?
  - id: deleteEventsWebhook
    intent: Delete a registered webhook
    question: How do I stop a webhook from receiving events for good?
  - id: getEventsWebhookDeliveries
    intent: List a webhook's delivery attempts
    question: Did my webhook receive any event deliveries, and which ones failed?
  - id: getEventsWebhookStats
    intent: Get a webhook's delivery statistics
    question: What are my webhook's delivery success and failure rates?
  phrasing_ops: 7
  slug: e2b-dev-webhooks-api
- baseURL: https://api.e2b.app
  baseurl_source: declared
  description: The E2B Sandbox Events And Webhooks API API from E2B — 0 operation(s) for e2b sandbox events and webhooks api.
  name: E2B Sandbox Events And Webhooks API
  slug: e2b-dev-e2b-sandbox-events-and-webhooks-api-api
- baseURL: https://api.e2b.app
  baseurl_source: declared
  description: The Envd API from E2B — 3 operation(s) for envd.
  name: E2B Envd API
  phrasing_intents:
  - id: getHealth
    intent: Check the health of the sandbox service
    question: Is the sandbox service up and responding?
  - id: getMetrics
    intent: Get service metrics for a sandbox
    question: What service metrics are available for my sandbox?
  - id: getEnvVars
    intent: List environment variables in a sandbox
    question: Which environment variables are set in my sandbox?
  phrasing_ops: 3
  slug: e2b-dev-envd-api
- baseURL: https://api.e2b.app
  baseurl_source: declared
  description: The Filesystem API from E2B — 10 operation(s) for filesystem.
  name: E2B Filesystem API
  phrasing_intents:
  - id: downloadFile
    intent: Download a file from a sandbox
    question: How do I download a file from my sandbox environment?
  - id: uploadFile
    intent: Upload a file to a sandbox
    question: How do I upload a file into a sandbox?
  - id: filesystem.Filesystem.CreateWatcher
    intent: Watch a directory for changes
    question: How do I watch a directory for file changes in a sandbox?
  - id: filesystem.Filesystem.GetWatcherEvents
    intent: Get events from a file watcher
    question: How do I read the events a file watcher produced?
  - id: filesystem.Filesystem.ListDir
    intent: List files in a directory
    question: How do I list the files in a directory of a sandbox?
  - id: filesystem.Filesystem.MakeDir
    intent: Create a directory in a sandbox
    question: How do I create a directory inside a sandbox?
  - id: filesystem.Filesystem.Move
    intent: Move a file or directory
    question: How do I move a file from one location to another in a sandbox?
  - id: filesystem.Filesystem.Remove
    intent: Delete a file or directory
    question: How do I delete a file from a sandbox?
  phrasing_ops: 11
  slug: e2b-dev-filesystem-api
- baseURL: https://api.e2b.app
  baseurl_source: declared
  description: The Process API from E2B — 8 operation(s) for process.
  name: E2B Process API
  phrasing_intents:
  - id: process.Process.CloseStdin
    intent: Close a process's stdin
    question: How do I signal end-of-file to a non-PTY process?
  - id: process.Process.Connect
    intent: Open a streaming connection to a sandbox process
    question: How do I connect to a process in a sandbox over Connect?
  - id: process.Process.List
    intent: List processes in a sandbox
    question: Which commands are running in a sandbox?
  - id: process.Process.SendInput
    intent: Send input to a process
    question: How do I feed input to a process in a sandbox?
  - id: process.Process.SendSignal
    intent: Send a signal to a sandbox process
    question: How do I stop a running command by sending a signal?
  - id: process.Process.Start
    intent: Start a streaming process in a sandbox
    question: How do I start a long-running command in a sandbox?
  - id: process.Process.StreamInput
    intent: Stream input to a sandbox process
    question: How do I send input to a running process over Connect?
  - id: process.Process.Update
    intent: Update a process's settings
    question: How do I change a process's settings in a sandbox?
  phrasing_ops: 8
  slug: e2b-dev-process-api
- baseURL: https://api.e2b.app
  baseurl_source: declared
  description: The Secrets API from E2B — 2 operation(s) for secrets.
  name: E2B Secrets API
  phrasing_intents:
  - id: listSecrets
    intent: List project secrets
    question: Which secrets are stored in my project?
  - id: postSecrets
    intent: Create a secret
    question: How do I store a runtime marker as a secret?
  - id: getSecret
    intent: Get a secret's metadata
    question: What metadata is stored on a secret?
  - id: postSecret
    intent: Rotate a secret's value
    question: How do I rotate a secret to a new runtime marker?
  - id: deleteSecret
    intent: Delete a secret
    question: How do I revoke a secret and clean up its versions?
  phrasing_ops: 5
  slug: e2b-dev-secrets-api
- baseURL: https://api.e2b.app
  baseurl_source: declared
  description: The Teams API from E2B — 2 operation(s) for teams.
  name: E2B Teams API
  phrasing_intents:
  - id: getTeamMetrics
    intent: Get a team's usage metrics
    question: How much has my team used in compute time this month?
  - id: getTeamMetricsMax
    intent: Get a team's maximum metric value
    question: What was the highest CPU usage my team hit in a time window?
  phrasing_ops: 2
  slug: e2b-dev-teams-api
artifact_total: 81
asyncapis:
- description: ''
  name: E2B Dev Webhooks
  slug: e2b-dev-webhooks
collections:
- collection_type: postman
  name: E2B access-tokens API
  slug: postman-e2b-dev-access-tokens-api
- collection_type: postman
  name: E2B access-tokens admin API
  slug: postman-e2b-dev-admin-api
- collection_type: postman
  name: E2B access-tokens api-keys API
  slug: postman-e2b-dev-api-keys-api
- collection_type: postman
  name: E2B access-tokens auth API
  slug: postman-e2b-dev-auth-api
- collection_type: postman
  name: E2B access-tokens events API
  slug: postman-e2b-dev-events-api
- collection_type: postman
  name: E2B access-tokens Health API
  slug: postman-e2b-dev-health-api
- collection_type: postman
  name: E2B access-tokens sandboxes API
  slug: postman-e2b-dev-sandboxes-api
- collection_type: postman
  name: E2B access-tokens snapshots API
  slug: postman-e2b-dev-snapshots-api
- collection_type: postman
  name: E2B access-tokens tags API
  slug: postman-e2b-dev-tags-api
- collection_type: postman
  name: E2B access-tokens templates API
  slug: postman-e2b-dev-templates-api
- collection_type: postman
  name: E2B access-tokens volumes API
  slug: postman-e2b-dev-volumes-api
- collection_type: postman
  name: E2B access-tokens webhooks API
  slug: postman-e2b-dev-webhooks-api
- collection_type: open
  name: E2B API
  slug: open-e2b-api
- collection_type: open
  name: E2B access-tokens API
  slug: open-e2b-dev-access-tokens-api
- collection_type: open
  name: E2B access-tokens admin API
  slug: open-e2b-dev-admin-api
- collection_type: open
  name: E2B access-tokens api-keys API
  slug: open-e2b-dev-api-keys-api
- collection_type: open
  name: E2B access-tokens auth API
  slug: open-e2b-dev-auth-api
- collection_type: open
  name: E2B access-tokens events API
  slug: open-e2b-dev-events-api
- collection_type: open
  name: E2B access-tokens Health API
  slug: open-e2b-dev-health-api
- collection_type: open
  name: E2B access-tokens sandboxes API
  slug: open-e2b-dev-sandboxes-api
- collection_type: open
  name: E2B access-tokens snapshots API
  slug: open-e2b-dev-snapshots-api
- collection_type: open
  name: E2B access-tokens tags API
  slug: open-e2b-dev-tags-api
- collection_type: open
  name: E2B access-tokens templates API
  slug: open-e2b-dev-templates-api
- collection_type: open
  name: E2B access-tokens volumes API
  slug: open-e2b-dev-volumes-api
- collection_type: open
  name: E2B access-tokens webhooks API
  slug: open-e2b-dev-webhooks-api
- collection_type: open
  name: E2B Sandbox Events and Webhooks API
  slug: open-e2b-events
- collection_type: open
  name: E2B API
  slug: open-e2b-volumes
common:
- group: agent
  href: https://artifacts.apis.io/e2b-dev/mcp/e2b-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/e2b-dev-mcp.yml
- group: build
  href: https://artifacts.apis.io/e2b-dev/packages/e2b-dev-packages.yml
  title: ''
  type: Packages
  url: packages/e2b-dev-packages.yml
- group: design
  href: https://artifacts.apis.io/e2b-dev/rules/e2b-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/e2b-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/e2b-dev/rules/e2b-dev-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/e2b-dev-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/e2b-dev/vocabulary/e2b-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/e2b-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/e2b-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/e2b-dev/asyncapi/e2b-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/e2b-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/e2b-dev/data-model/e2b-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/e2b-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/e2b-dev/cli/e2b-dev-cli.yml
  title: ''
  type: CLI
  url: cli/e2b-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/e2b-dev/changelog/e2b-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/e2b-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/e2b-dev/conventions/e2b-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/e2b-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/e2b-dev/conventions/e2b-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/e2b-dev-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://e2b.dev/security
- group: design
  href: https://artifacts.apis.io/e2b-dev/errors/e2b-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/e2b-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/e2b-dev/conformance/e2b-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/e2b-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/e2b-dev/overlays/e2b-dev-envd-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/e2b-dev-envd-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/e2b-dev/llms/e2b-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/e2b-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/e2b-dev/a2a/e2b-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/e2b-dev-a2a.yml
- group: auth
  href: https://artifacts.apis.io/e2b-dev/well-known/e2b-dev-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/e2b-dev-console-security.txt
- group: agent
  href: https://artifacts.apis.io/e2b-dev/well-known/e2b-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/e2b-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/e2b-dev/hosts/e2b-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/e2b-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/e2b-dev/integrations/e2b-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/e2b-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/e2b-dev/vendors/e2b-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/e2b-dev-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.e2b.dev/
- group: start
  title: ''
  type: SignUp
  url: https://console.e2b.dev/sign-up?signup_source=nav
- group: auth
  title: ''
  type: Security
  url: https://e2b.dev/security
- group: auth
  href: https://artifacts.apis.io/e2b-dev/security/e2b-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/e2b-dev-trust-center.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://e2b.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://e2b.dev/resources
- group: company
  title: ''
  type: BlogRSS
  url: https://e2b.dev/rss.xml
- group: other
  href: https://artifacts.apis.io/e2b-dev/capabilities/e2b-dev-capability-edges.yml
  title: E2B Business Capability Map
  type: CapabilityMap
  url: capabilities/e2b-dev-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.e2b.dev/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/e2b/overview
- group: agent
  href: https://artifacts.apis.io/e2b-dev/agentic-access/e2b-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/e2b-dev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/e2b-dev/security/e2b-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/e2b-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/e2b-dev/security/e2b-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/e2b-dev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/e2b-dev/authentication/e2b-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/e2b-dev-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://e2b.dev
- group: docs
  title: ''
  type: Documentation
  url: https://e2b.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://e2b.dev/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://e2b.dev/docs/sdk-reference
- group: auth
  title: ''
  type: Authentication
  url: https://e2b.dev/docs/api-key
- group: docs
  title: E2B CLI
  type: Documentation
  url: https://e2b.dev/docs/cli
- group: start
  title: ''
  type: Portal
  url: https://e2b.dev/dashboard
- group: auth
  title: API Keys
  type: Authentication
  url: https://e2b.dev/dashboard?tab=keys
- group: start
  title: ''
  type: Signup
  url: https://e2b.dev/auth/sign-up
- group: company
  title: ''
  type: Blog
  url: https://e2b.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://e2b.dev/changelog
- group: operate
  title: ''
  type: Support
  url: https://e2b.dev/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://e2b.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://e2b.dev/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://e2b.dev/security
- group: company
  title: ''
  type: Twitter
  url: https://x.com/e2b_dev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/e2b-dev
- group: operate
  title: ''
  type: Forums
  url: https://discord.gg/U7KEcGErtQ
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/e2b-dev
- group: build
  title: E2B Core
  type: GitHubRepository
  url: https://github.com/e2b-dev/E2B
- group: build
  title: E2B Cloud Infrastructure
  type: GitHubRepository
  url: https://github.com/e2b-dev/infra
- group: build
  title: E2B Firecracker Fork
  type: GitHubRepository
  url: https://github.com/e2b-dev/firecracker
- group: build
  title: Code Interpreter SDK
  type: GitHubRepository
  url: https://github.com/e2b-dev/code-interpreter
- group: build
  title: Desktop Sandbox
  type: GitHubRepository
  url: https://github.com/e2b-dev/desktop
- group: build
  title: Surf Computer Use Agent
  type: GitHubRepository
  url: https://github.com/e2b-dev/surf
- group: build
  title: Fragments
  type: GitHubRepository
  url: https://github.com/e2b-dev/fragments
- group: build
  title: AI Analyst
  type: GitHubRepository
  url: https://github.com/e2b-dev/ai-analyst
- group: build
  title: Open Computer Use
  type: GitHubRepository
  url: https://github.com/e2b-dev/open-computer-use
- group: build
  title: E2B Cookbook
  type: CodeExamples
  url: https://github.com/e2b-dev/e2b-cookbook
- group: build
  title: E2B Dashboard
  type: GitHubRepository
  url: https://github.com/e2b-dev/dashboard
- group: build
  title: E2B Documentation
  type: GitHubRepository
  url: https://github.com/e2b-dev/docs
- group: build
  title: Awesome AI Agents
  type: GitHubRepository
  url: https://github.com/e2b-dev/awesome-ai-agents
- group: build
  title: Awesome AI SDKs
  type: GitHubRepository
  url: https://github.com/e2b-dev/awesome-ai-sdks
- group: build
  title: Awesome MCP Gateways
  type: GitHubRepository
  url: https://github.com/e2b-dev/awesome-mcp-gateways
- group: build
  title: e2b npm
  type: SDKs
  url: https://www.npmjs.com/package/e2b
- group: build
  title: '@e2b/code-interpreter npm'
  type: SDKs
  url: https://www.npmjs.com/package/@e2b/code-interpreter
- group: build
  title: e2b PyPI
  type: SDKs
  url: https://pypi.org/project/e2b/
- group: build
  title: e2b-code-interpreter PyPI
  type: SDKs
  url: https://pypi.org/project/e2b-code-interpreter/
- group: build
  title: e2b-desktop PyPI
  type: SDKs
  url: https://pypi.org/project/e2b-desktop/
- group: build
  title: '@e2b/desktop npm'
  type: SDKs
  url: https://www.npmjs.com/package/@e2b/desktop
- group: build
  title: '@e2b/cli'
  type: CLI
  url: https://www.npmjs.com/package/@e2b/cli
- group: commercial
  href: https://artifacts.apis.io/e2b-dev/plans/e2b-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/e2b-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/e2b-dev/rate-limits/e2b-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/e2b-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/e2b-dev/finops/e2b-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/e2b-dev-finops.yml
- group: commercial
  href: https://artifacts.apis.io/e2b-dev/terms/e2b-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/e2b-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/e2b-dev/privacy/e2b-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/e2b-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/e2b-dev/compliance/e2b-dev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/e2b-dev-compliance.yml
- group: other
  href: https://artifacts.apis.io/e2b-dev/eligibility/e2b-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/e2b-dev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/e2b-dev/data-license/e2b-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/e2b-dev-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/e2b-dev/herdr-e2b-sandbox
created: '2026-05-25'
description: E2B (e2b-dev) provides secure, isolated cloud sandboxes for AI agents and AI-generated code, built on a forked Firecracker microVM runtime. The platform ships a REST Sandbox API, JavaScript and Python SDKs, a Code Interpreter SDK, a Desktop Sandbox for computer-use agents, persistent volumes, a custom template build system, and an e2b CLI. The Apache-2.0 licensed core repos — E2B, infra, firecracker, code-interpreter, and desktop — also support self-hosted deployments on AWS, GCP, Azure, or bare Linux. E2B is LLM-agnostic and used by labs and enterprises building code interpreters, deep-research agents, data analysis features, reinforcement-learning environments, and computer-use agents.
examples:
- key_count: 2
  name: E2B Create Sandbox Example
  slug: e2b-create-sandbox-example
- key_count: 2
  name: E2B List Templates Example
  slug: e2b-list-templates-example
features:
- Firecracker microVM sandboxes that cold-start in under 200ms in-region and run up to 24 hours on Pro
- Pause, resume, and snapshot sandboxes to persist agent state across invocations
- Custom sandbox templates built from e2b.toml or programmatic SDK definitions with cached build layers
- Persistent volumes attachable to any sandbox with a separate Volume Content API authenticated by short-lived JWTs
- Up to 100 concurrent sandboxes on Pro (expandable to 1,100 with purchase) and up to 20 on Hobby
- Adjustable per-sandbox CPU and RAM, plus 10-20 GiB of free storage depending on tier
- JavaScript/TypeScript and Python SDKs for the Sandbox, Code Interpreter, and Desktop products
- Code Interpreter SDK returns Jupyter-style outputs (stdout, charts, images, html, markdown, latex)
- Desktop Sandbox boots a Linux desktop with noVNC stream and mouse/keyboard/screenshot primitives for computer-use agents
- MCP Gateway and MCP server integrations that expose sandboxes as tools to Claude, ChatGPT, and other MCP clients
- LLM-agnostic — works with Anthropic, OpenAI, Mistral, Llama, and any custom model
- Built-in integration patterns with LangChain, LlamaIndex, Vercel AI SDK, CrewAI, AutoGen, and Hugging Face
- Open-source CLI (`e2b`) for template init, build, list, deploy, sandbox connect, and logs
- Apache-2.0 licensed core; the platform is buildable from the e2b-dev/infra Go monorepo for self-hosting on AWS, GCP, Azure, or bare Linux
- Enterprise BYOC and on-prem deployments with a forked Firecracker microVM runtime in Rust
- Per-second usage-based pricing on CPU, RAM, and storage with a $100 signup credit
- Used in production by AI labs, agent startups, and Fortune 100 enterprises; 1B+ sandboxes started and 3.5M+ monthly SDK downloads
finops:
- has_sources: true
  method: derived
  name: E2B Finops
  primary_unit: sandbox runtime
  service_category: ''
  slug: e2b-dev-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/e2b-dev.png
json_schemas:
- name: E2B Sandbox
  property_count: 14
  slug: e2b-sandbox
- name: E2B Sandbox Template
  property_count: 9
  slug: e2b-template
jsonld:
- class_count: 20
  name: E2B Dev Context
  property_count: 11
  slug: e2b-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at e2b.dev.
  name: E2B MCP Server
  slug: e2b-dev-mcp-yml
modified: '2026-10-06'
name: E2B
nav: Providers
network: true
overview: 'E2B publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Events API, Sandboxes API, Tags API, and 11 more. Tagged areas include Artificial Intelligence, Agents, Code Execution, Code Interpreter, and Sandbox.


  The E2B catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  E2B''s developer surface includes CLI, changelog, signup flow, pricing, engineering blog, authentication, developer portal, and 80 more developer resources.'
plans:
- name: E2B Plans Pricing
  plan_count: 5
  slug: e2b-dev-plans-pricing
- name: E2B Price Estimates
  plan_count: 0
  slug: e2b-dev-price-estimates
random_paper: 13
rate_limits:
- limit_count: 9
  name: E2B Rate Limits
  slug: e2b-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: E2B — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: e2b-dev-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: E2B API Rules
  rule_count: 60
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 19
  slug: e2b-dev-rules
score:
  band: exemplar
  composite: 80.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 76.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.01
  coverage:
    artifact_dirs: 49
    catalog_earned: 78.8
    catalog_earned_first_party: 12.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 35.6
    contract_quality: 82.4
    developer_ergonomics: 84.3
    discoverability: 81.7
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 80.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 83.3
      total: 12
    mcp: unknown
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
    score: 11.1
screenshot: https://apis.io/screenshots/e2b-dev/e2b-dev-2026-06-20T180353.png
security:
- kind: authentication
  name: E2B Authentication
  slug: e2b-dev-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: E2B Domain Security
  slug: e2b-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: E2B Vulnerability Disclosure
  slug: e2b-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: E2B Trust Center
  slug: e2b-dev-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 5
skills:
- name: e2b-dev-create-and-build-template
  slug: e2b-dev-create-and-build-template
  url: https://artifacts.apis.io/e2b-dev/skills/e2b-dev-create-and-build-template.md
- name: e2b-dev-create-and-connect-sandbox
  slug: e2b-dev-create-and-connect-sandbox
  url: https://artifacts.apis.io/e2b-dev/skills/e2b-dev-create-and-connect-sandbox.md
- name: e2b-dev-create-webhook
  slug: e2b-dev-create-webhook
  url: https://artifacts.apis.io/e2b-dev/skills/e2b-dev-create-webhook.md
- name: e2b-dev-process-run
  slug: e2b-dev-process-run
  url: https://artifacts.apis.io/e2b-dev/skills/e2b-dev-process-run.md
- name: e2b-dev-upload-and-download-file
  slug: e2b-dev-upload-and-download-file
  url: https://artifacts.apis.io/e2b-dev/skills/e2b-dev-upload-and-download-file.md
slug: e2b-dev
tags:
- Artificial Intelligence
- Agents
- Code Execution
- Code Interpreter
- Sandbox
- Firecracker
- MicroVM
- Computer Use
- Desktop Sandbox
- Templates
- MCP
- Open Source
website: https://www.e2b.dev/
---
