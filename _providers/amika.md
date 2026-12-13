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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 139
  human_in_the_loop: 5
  name: Amika Agentic Access
  operation_count: 242
  slug: amika-agentic-access
  summary_line: 242 operations · 139 acting · 5 human-in-the-loop
api_count: 2
apis:
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The API keys API from Amika — 2 operation(s) for api keys.
  name: Amika API keys API
  slug: amika-api-keys-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The Docker registries API from Amika — 2 operation(s) for docker registries.
  name: Amika Docker registries API
  slug: amika-docker-registries-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The Downloads API from Amika — 1 operation(s) for downloads.
  name: Amika Downloads API
  slug: amika-downloads-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The Git user settings API from Amika — 1 operation(s) for git user settings.
  name: Amika Git user settings API
  slug: amika-git-user-settings-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The Integrations API from Amika — 2 operation(s) for integrations.
  name: Amika Integrations API
  slug: amika-integrations-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The Repositories API from Amika — 5 operation(s) for repositories.
  name: Amika Repositories API
  slug: amika-repositories-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The Sandboxes API from Amika — 16 operation(s) for sandboxes.
  name: Amika Sandboxes API
  slug: amika-sandboxes-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The SandboxSnapshots API from Amika — 3 operation(s) for sandboxsnapshots.
  name: Amika SandboxSnapshots API
  slug: amika-sandboxsnapshots-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The Secrets API from Amika — 11 operation(s) for secrets.
  name: Amika Secrets API
  slug: amika-secrets-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The Services API from Amika — 2 operation(s) for services.
  name: Amika Services API
  slug: amika-services-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The Slack API from Amika — 2 operation(s) for slack.
  name: Amika Slack API
  slug: amika-slack-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The Uploads API from Amika — 2 operation(s) for uploads.
  name: Amika Uploads API
  slug: amika-uploads-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The AgentSessions API from Amika — 4 operation(s) for agentsessions.
  name: Amika Agent Sessions API
  slug: amika-agentsessions-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The Hosts API from Amika — 3 operation(s) for hosts.
  name: Amika Hosts API
  slug: amika-hosts-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The Linear API from Amika — 1 operation(s) for linear.
  name: Amika Linear API
  slug: amika-linear-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The Meta API from Amika — 1 operation(s) for meta.
  name: Amika Meta API
  slug: amika-meta-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The SandboxBindings API from Amika — 3 operation(s) for sandboxbindings.
  name: Amika Sandbox Bindings API
  slug: amika-sandboxbindings-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The SandboxServices API from Amika — 2 operation(s) for sandboxservices.
  name: Amika Sandbox Services API
  slug: amika-sandboxservices-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: A cloud account is the organization's own account with a sandbox provider. Amika stores its API key and never returns it. Each route takes the account's id or name.
  name: Amika Cloud accounts API
  slug: amika-cloud-accounts-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: 'A command run runs one shell command on a rig, and records its output and exit code. Runs in one session on a rig start one at a time, in order. Runs in different sessions run in parallel. If the rig '
  name: Amika Command runs API
  slug: amika-command-runs-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: Act for your own product's end-users. Mint a short-lived principal token for an end-user, and give it to that end-user's client app. Requests with the token act as the end-user, who reaches only its o
  name: Amika IAM API
  slug: amika-iam-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: A job run is one execution of a job. It runs the job's steps in order, one command run per step, and stops at the first step that fails. Start a job run now with `POST /job-runs`.
  name: Amika Job runs API
  slug: amika-job-runs-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: 'A job runs a list of commands on one rig on a cron schedule. Each time the schedule fires, the job starts a job run. Set `enabled: false` to pause a job, and `enabled: true` to resume it. Each route t'
  name: Amika Jobs API
  slug: amika-jobs-api
- baseURL: https://app.amika.dev/api/v0beta1
  baseurl_source: declared
  description: The Rigs (sandboxes) API from Amika, for rigs (sandboxes).
  name: Amika Rigs (sandboxes) API
  slug: amika-rigs-sandboxes-api
artifact_total: 128
collections:
- collection_type: open
  name: Amika API — v0beta1 API keys API
  slug: open-amika-api-keys-api
- collection_type: open
  name: Amika API — v0beta1 API keys Docker registries API
  slug: open-amika-docker-registries-api
- collection_type: open
  name: Amika API — v0beta1 API keys Downloads API
  slug: open-amika-downloads-api
- collection_type: open
  name: Amika API — v0beta1 API keys Git user settings API
  slug: open-amika-git-user-settings-api
- collection_type: open
  name: Amika API — v0beta1 API keys Integrations API
  slug: open-amika-integrations-api
- collection_type: open
  name: Amika API — v0beta1 API keys Repositories API
  slug: open-amika-repositories-api
- collection_type: open
  name: Amika API — v0beta1 API keys Sandboxes API
  slug: open-amika-sandboxes-api
- collection_type: open
  name: Amika API — v0beta1 API keys SandboxSnapshots API
  slug: open-amika-sandboxsnapshots-api
- collection_type: open
  name: Amika API — v0beta1 API keys Secrets API
  slug: open-amika-secrets-api
- collection_type: open
  name: Amika API — v0beta1 API keys Services API
  slug: open-amika-services-api
- collection_type: open
  name: Amika API — v0beta1 API keys Slack API
  slug: open-amika-slack-api
- collection_type: open
  name: Amika API — v0beta1 API keys Uploads API
  slug: open-amika-uploads-api
common:
- group: agent
  href: https://artifacts.apis.io/amika/agentic-access/amika-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amika-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/amika/finops/amika-finops.yml
  title: ''
  type: FinOps
  url: finops/amika-finops.yml
- group: design
  href: https://artifacts.apis.io/amika/rules/amika-rules.yml
  title: ''
  type: Spectral
  url: rules/amika-rules.yml
- group: design
  href: https://artifacts.apis.io/amika/json-ld/amika-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amika-context.jsonld
- group: design
  href: https://artifacts.apis.io/amika/vocabulary/amika-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amika-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amika/conventions/amika-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amika-conventions.yml
- group: operate
  href: https://artifacts.apis.io/amika/lifecycle/amika-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amika-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/amika/a2a/amika-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/amika-a2a.yml
- group: other
  href: https://artifacts.apis.io/amika/hosts/amika-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amika-hosts.yml
- group: build
  href: https://artifacts.apis.io/amika/integrations/amika-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amika-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amika/vendors/amika-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amika-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/amika/plans/amika-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amika-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.amika.dev/blog
- group: other
  href: https://artifacts.apis.io/amika/capabilities/amika-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/amika-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/amika/overlays/amika-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amika-openapi-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/gofixpoint/amika/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/gofixpoint/amika/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/gofixpoint/amika/blob/main/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/gofixpoint/amika/blob/main/LICENSE
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.amika.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.amika.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.amika.dev/reference/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.amika.dev/quickstart
- group: auth
  href: https://artifacts.apis.io/amika/authentication/amika-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amika-authentication.yml
- group: build
  href: https://artifacts.apis.io/amika/packages/amika-packages.yml
  title: ''
  type: SDKs
  url: packages/amika-packages.yml
- group: build
  href: https://artifacts.apis.io/amika/packages/amika-packages.yml
  title: ''
  type: Packages
  url: packages/amika-packages.yml
- group: build
  href: https://artifacts.apis.io/amika/cli/amika-cli.yml
  title: ''
  type: CLI
  url: cli/amika-cli.yml
- group: agent
  href: https://artifacts.apis.io/amika/mcp/amika-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amika-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amika/llms/amika-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amika-llms.txt
- group: design
  href: https://artifacts.apis.io/amika/lifecycle/amika-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amika-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amika/conventions/amika-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amika-conventions.yml
- group: design
  href: https://artifacts.apis.io/amika/errors/amika-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amika-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amika/data-model/amika-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amika-data-model.yml
- group: design
  href: https://artifacts.apis.io/amika/conformance/amika-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amika-conformance.yml
- group: auth
  href: https://artifacts.apis.io/amika/security/amika-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amika-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/amika/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gofixpoint
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/gofixpoint/amika
- group: commercial
  title: ''
  type: Pricing
  url: https://www.amika.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.amika.dev/signup
- group: start
  title: ''
  type: Login
  url: https://app.amika.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amika.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amika.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/xDXk4KjGWg
- group: company
  title: ''
  type: Website
  url: https://www.amika.dev
- group: commercial
  href: https://artifacts.apis.io/amika/terms/amika-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amika-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amika/privacy/amika-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amika-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amika/eligibility/amika-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amika-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/amika/data-license/amika-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amika-data-license.yml
coverage:
  checked: '2026-12-07'
  detail: The provider's documentation is available as markdown but no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://docs.amika.dev/reference/api-reference.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Amika is a Y Combinator-backed infrastructure company for running AI coding agents in isolated cloud sandboxes. Teams spawn agents from Slack, Linear, GitHub, a CLI, a TypeScript SDK, or the hosted HTTP API to understand a codebase, run in a root-access VM, execute programmable checks (tests, linters, type checkers), and open validated pull requests autonomously. The platform exposes a REST API (v0beta1) for managing repositories, sandboxes, snapshots, agent sessions, secrets, services, storage, and Slack integration, with API-key and OAuth device-flow authentication. Core primitives are shipped open source under the gofixpoint GitHub organization, including the amika CLI, the amikalog session-capture tool, and the @amika/sdk TypeScript client.
finops:
- has_sources: true
  method: derived
  name: Amika Finops
  primary_unit: gib hour
  service_category: ''
  slug: amika-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amika.png
json_schemas:
- name: AgentSessionDetail
  property_count: 13
  slug: amika-agent-session-detail
- name: AgentSessionEventFrame
  property_count: 5
  slug: amika-agent-session-event-frame
- name: AgentSessionSendRequest
  property_count: 10
  slug: amika-agent-session-send-request
- name: AgentSessionSendResponse
  property_count: 8
  slug: amika-agent-session-send-response
- name: AgentSessionStreamFrame
  property_count: 0
  slug: amika-agent-session-stream-frame
- name: ApiKeyWithValue
  property_count: 8
  slug: amika-api-key-with-value
- name: CloudAccountRegions
  property_count: 2
  slug: amika-cloud-account-regions
- name: CloudAccount
  property_count: 7
  slug: amika-cloud-account
- name: CloudAccountSizes
  property_count: 2
  slug: amika-cloud-account-sizes
- name: CommandRun
  property_count: 20
  slug: amika-command-run
- name: CreateApiKeyRequest
  property_count: 2
  slug: amika-create-api-key-request
- name: CreateCloudAccountRequest
  property_count: 5
  slug: amika-create-cloud-account-request
- name: CreateCodexCredentialRequest
  property_count: 4
  slug: amika-create-codex-credential-request
- name: CreateCommandRunRequest
  property_count: 15
  slug: amika-create-command-run-request
- name: CreateCredentialRequest
  property_count: 4
  slug: amika-create-credential-request
- name: CreateDockerRegistryRequest
  property_count: 5
  slug: amika-create-docker-registry-request
- name: CreateDownloadRequest
  property_count: 2
  slug: amika-create-download-request
- name: CreateHostRequest
  property_count: 4
  slug: amika-create-host-request
- name: CreateJobRequest
  property_count: 7
  slug: amika-create-job-request
- name: CreateJobRunRequest
  property_count: 3
  slug: amika-create-job-run-request
- name: CreateRepositoryRequest
  property_count: 6
  slug: amika-create-repository-request
- name: CreateSandboxBindingRequest
  property_count: 0
  slug: amika-create-sandbox-binding-request
- name: CreateSandboxRequest
  property_count: 26
  slug: amika-create-sandbox-request
- name: CreateSandboxSnapshotRequest
  property_count: 6
  slug: amika-create-sandbox-snapshot-request
- name: CreateSecretRequest
  property_count: 4
  slug: amika-create-secret-request
- name: CreateUploadBatchRequest
  property_count: 1
  slug: amika-create-upload-batch-request
- name: CreateUploadRequest
  property_count: 2
  slug: amika-create-upload-request
- name: DirectWebSocketSshSessionResponse
  property_count: 7
  slug: amika-direct-web-socket-ssh-session-response
- name: DisabledEndUser
  property_count: 3
  slug: amika-disabled-end-user
- name: DockerRegistry
  property_count: 9
  slug: amika-docker-registry
- name: DownloadResponse
  property_count: 4
  slug: amika-download-response
- name: GitUserSettingsResponse
  property_count: 0
  slug: amika-git-user-settings-response
- name: GitUserSettingsRow
  property_count: 7
  slug: amika-git-user-settings-row
- name: Host
  property_count: 7
  slug: amika-host
- name: JobRun
  property_count: 17
  slug: amika-job-run
- name: Job
  property_count: 11
  slug: amika-job
- name: LinearOrgSettings
  property_count: 6
  slug: amika-linear-org-settings
- name: LinearOrgSettingsUpsert
  property_count: 3
  slug: amika-linear-org-settings-upsert
- name: ListAgentSessionsResponse
  property_count: 2
  slug: amika-list-agent-sessions-response
- name: ListApiKeysResponse
  property_count: 2
  slug: amika-list-api-keys-response
- name: ListCloudAccountRegionsRequest
  property_count: 2
  slug: amika-list-cloud-account-regions-request
- name: ListCommandRunEventsResponse
  property_count: 2
  slug: amika-list-command-run-events-response
- name: ListCommandRunsResponse
  property_count: 1
  slug: amika-list-command-runs-response
- name: ListCredentialsResponse
  property_count: 0
  slug: amika-list-credentials-response
- name: ListDockerRegistriesResponse
  property_count: 0
  slug: amika-list-docker-registries-response
- name: ListDownloadsResponse
  property_count: 5
  slug: amika-list-downloads-response
- name: ListIntegrationCredentialsResponse
  property_count: 0
  slug: amika-list-integration-credentials-response
- name: ListJobRunsResponse
  property_count: 2
  slug: amika-list-job-runs-response
- name: ListJobsResponse
  property_count: 2
  slug: amika-list-jobs-response
- name: ListSandboxBindingsResponse
  property_count: 1
  slug: amika-list-sandbox-bindings-response
- name: ListSandboxServicesResponse
  property_count: 1
  slug: amika-list-sandbox-services-response
- name: ListSandboxSnapshotsResponse
  property_count: 1
  slug: amika-list-sandbox-snapshots-response
- name: MintPrincipalTokenRequest
  property_count: 2
  slug: amika-mint-principal-token-request
- name: PrincipalToken
  property_count: 3
  slug: amika-principal-token
- name: ReplaceHostRequest
  property_count: 4
  slug: amika-replace-host-request
- name: RepoIntegrationsResponse
  property_count: 0
  slug: amika-repo-integrations-response
- name: Repository
  property_count: 11
  slug: amika-repository
- name: RevealHostSecretResponse
  property_count: 1
  slug: amika-reveal-host-secret-response
- name: Rig
  property_count: 42
  slug: amika-rig
- name: Sandbox
  property_count: 38
  slug: amika-sandbox
- name: SandboxScrubPreviewResponse
  property_count: 3
  slug: amika-sandbox-scrub-preview-response
- name: SandboxService
  property_count: 12
  slug: amika-sandbox-service
- name: SandboxSlackMetadataResponse
  property_count: 1
  slug: amika-sandbox-slack-metadata-response
- name: SandboxSnapshot
  property_count: 18
  slug: amika-sandbox-snapshot
- name: SecretSummary
  property_count: 8
  slug: amika-secret-summary
- name: ServiceDefinition
  property_count: 5
  slug: amika-service-definition
- name: SlackChannelSettingsDelete
  property_count: 2
  slug: amika-slack-channel-settings-delete
- name: SlackChannelSettingsList
  property_count: 2
  slug: amika-slack-channel-settings-list
- name: SlackChannelSettings
  property_count: 8
  slug: amika-slack-channel-settings
- name: SlackChannelSettingsUpsert
  property_count: 5
  slug: amika-slack-channel-settings-upsert
- name: SlackConversationResponse
  property_count: 1
  slug: amika-slack-conversation-response
- name: SlackOrgSettings
  property_count: 6
  slug: amika-slack-org-settings
- name: SlackOrgSettingsUpsert
  property_count: 3
  slug: amika-slack-org-settings-upsert
- name: UpdateCloudAccountRequest
  property_count: 3
  slug: amika-update-cloud-account-request
- name: UpdateJobRequest
  property_count: 7
  slug: amika-update-job-request
- name: UploadBatchResponse
  property_count: 3
  slug: amika-upload-batch-response
- name: UploadResponse
  property_count: 5
  slug: amika-upload-response
- name: UpsertGitUserSettingsRequest
  property_count: 2
  slug: amika-upsert-git-user-settings-request
- name: UpsertIntegrationsRequest
  property_count: 1
  slug: amika-upsert-integrations-request
- name: UpsertPiRequest
  property_count: 2
  slug: amika-upsert-pi-request
- name: UpsertWorkflowRequest
  property_count: 3
  slug: amika-upsert-workflow-request
- name: WorkflowResponse
  property_count: 1
  slug: amika-workflow-response
jsonld:
- class_count: 109
  name: Amika Context
  property_count: 264
  slug: amika-context
layout: provider
modified: '2026-10-06'
name: Amika
nav: Providers
network: true
overview: 'Amika publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including API keys API, Docker registries API, Downloads API, and 21 more. Tagged areas include Company, AI Agents, Coding Agents, Developer Tools, and Sandbox.


  The Amika catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Amika''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, CLI, pricing, and 42 more developer resources.'
plans:
- name: Amika Plans Pricing
  plan_count: 3
  slug: amika-plans-pricing
- name: Amika Price Estimates
  plan_count: 0
  slug: amika-price-estimates
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Amika API Rules
  rule_count: 54
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 21
  slug: amika-rules
score:
  band: exemplar
  composite: 68.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: base
      contribution: 2.53
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 59.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.12
  coverage:
    artifact_dirs: 43
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.8
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 66.3
    developer_ergonomics: 78.4
    discoverability: 73.2
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 85.0
  previous_composite: 60.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 50.0
      total: 24
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/amika/amika-2026-07-25T200103.png
security:
- kind: authentication
  name: Amika Authentication
  slug: amika-authentication
  summary_line: http/apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Amika Domain Security
  slug: amika-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: capture-a-sandbox-snapshot-for-fast-boots
  slug: amika-snapshot-for-fast-boot
- name: spin-up-a-sandbox-and-run-a-coding-agent
  slug: amika-spin-up-and-run-agent
slug: amika
tags:
- Company
- AI Agents
- Coding Agents
- Developer Tools
- Sandbox
- Infrastructure
- CI/CD
- Automation
- Software Factory
website: https://www.amika.dev
---
