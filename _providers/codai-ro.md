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
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 77.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 297
  human_in_the_loop: 26
  name: codai Agentic Access
  operation_count: 507
  slug: codai-ro-agentic-access
  summary_line: 507 operations · 297 acting · 26 human-in-the-loop
api_count: 3
apis:
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'Account card, consents, growth wallet and referrals, spend receipts, turn feedback and the on-device model catalog. Every route needs a real `codai_` key (`Authorization: Bearer`); ephemeral realtime '
  name: codai Account API
  slug: codai-ro-account-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'Task-oriented agent API: submit a goal and the gateway runs the whole agent loop server-side (routing, gateway tools, sub-agents, memory). `POST /v1/agents/run` blocks until the answer; `POST /v1/agen'
  name: codai Agents API
  slug: codai-ro-agents-api
- baseURL: https://resolve.codai.ro
  baseurl_source: declared
  conformant_ops: 1
  description: Public execution proofs for verified resolves. The UUID is the capability — no authentication.
  name: codai Attestations API
  slug: codai-ro-attestations-api
- baseURL: https://auth.codai.ro
  baseurl_source: declared
  description: Authorization Code + PKCE and Device Authorization (RFC 8628) grants.
  name: codai Authorization API
  slug: codai-ro-authorization-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: OpenAI-compatible inference surface. `POST /v1/chat/completions` is the hot path every SDK, IDE plugin and CLI speaks; `POST /v1/responses` is a thin translation layer for clients that speak the OpenA
  name: codai Chat & Completions API
  slug: codai-ro-chat-completions-api
- baseURL: https://auth.codai.ro
  baseurl_source: declared
  description: codai extension — exchange an access token for an inference API key.
  name: codai Connect API
  slug: codai-ro-connect-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: Register, list and manage the devices bound to your account.
  name: codai Devices API
  slug: codai-ro-devices-api
- baseURL: https://auth.codai.ro
  baseurl_source: declared
  conformant_ops: 2
  description: Metadata and signing keys.
  name: codai Discovery API
  slug: codai-ro-discovery-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'Non-chat inference surfaces: text embeddings (`/v1/embeddings`), speech-to-text and text-to-speech (`/v1/audio/*`) and the ephemeral scoped tokens (`/v1/tokens`) that browsers use to reach the media s'
  name: codai Embeddings & Audio API
  slug: codai-ro-embeddings-audio-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  conformant_ops: 1
  description: 'Public feed: share what you built, what you are looking for, or an idea. Authors appear only by their public username. Every post can be liked, reported or its author blocked; moderators review report'
  name: codai Feed API
  slug: codai-ro-feed-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  conformant_ops: 1
  description: 'Anonymous free chat without an account (ADR 2026-10-28). Limits: 3 sessions/day x 10 messages per device, model `codai`, web search/fetch, documents and an ephemeral sandbox; no files, memory or histo'
  name: codai Guest chat API
  slug: codai-ro-guest-chat-api
- baseURL: https://auth.codai.ro
  baseurl_source: declared
  conformant_ops: 2
  description: Cloud Run liveness / readiness probes.
  name: codai Health API
  slug: codai-ro-health-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'Host relay for remote sessions: a phone (or any client) runs terminal and file operations on one of your desktop devices that has codai desktop open — no SSH, no inbound port. Best-effort and NOT part'
  name: codai Hosts API
  slug: codai-ro-hosts-api
- baseURL: https://resolve.codai.ro
  baseurl_source: declared
  description: Submit, poll and accept resolve jobs. Every job is scoped to the user that owns the API key.
  name: codai Jobs API
  slug: codai-ro-jobs-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'Lists and Share to codai: Inbox, Wishlist, Notes (presets, created on first use) and your own lists, filled from the OS share sheet, the desktop, the hub, MCP or the API. Sharing is instant; link unfu'
  name: codai Lists API
  slug: codai-ro-lists-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'Your persistent memory: the facts, preferences and decisions codai remembers across sessions and tools. The same store the MCP memory tools use, scoped to your account (and to the app when the key was'
  name: codai Memory API
  slug: codai-ro-memory-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: Discovery of what the calling key can address. `/v1/models` is OpenAI-compatible and adds a `codai` object per entry with routing and capability flags that editors (VS Code, Cline, Cursor) use to driv
  name: codai Models API
  slug: codai-ro-models-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'Share a session with a user, an org or an expiring link, and manage the orgs (teams) you belong to. Every mutation writes an audit row. Link tokens are stored only as a SHA-256 hash; the plaintext is '
  name: codai Orgs & Sharing API
  slug: codai-ro-orgs-sharing-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: Cloud Environments control plane. A **project** groups environments (repository, default branch, devcontainer path, isolation mode); an **environment** is one machine reachable through the relay via t
  name: codai Projects & Environments API
  slug: codai-ro-projects-environments-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'Pending prompts: ready-to-paste prompts an agent (or you) leaves for a future chat — the handoff at the end of a goal, a follow-up that must wait until a date, or an idea to pick up later. Capture pat'
  name: codai Prompts API
  slug: codai-ro-prompts-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'Agent sandboxes: isolated gVisor containers (backend `v2` by default: long-lived GKE pods with pause/resume, fork, a persistent Python kernel and preview URLs; `v1` on Cloud Run on request) with a per'
  name: codai Sandboxes API
  slug: codai-ro-sandboxes-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'codai Scheduler: scheduled agent tasks, terminal commands, webhooks and chains that run on any of your hosts (PCs, phones, watch, cloud VMs) or in the cloud. The cloud owns every schedule; hosts claim'
  name: codai Schedules API
  slug: codai-ro-schedules-api
- baseURL: https://auth.codai.ro
  baseurl_source: declared
  description: RP-initiated logout (OpenID Connect RP-Initiated Logout 1.0).
  name: codai Session API
  slug: codai-ro-session-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'Shared-sessions protocol v2: one conversation shared live between several devices (desktop, phone, CLI, agents). A session has an append-only event log with a server-assigned dense `seq`, persisted co'
  name: codai Sessions API
  slug: codai-ro-sessions-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: The Studio API from codai — 1 operation(s) for studio.
  name: codai Studio API
  slug: codai-ro-studio-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: Outcome-billing task lifecycle. A task opens at the first task-start request of a session (or of an `x-codai-task-id`) and closes with an exec verdict, your explicit confirmation, or the 30-minute idl
  name: codai Tasks API
  slug: codai-ro-tasks-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: Curated colour themes converted from MIT-licensed VS Code themes (ADR 2026-10-30). Public catalogue, no API key.
  name: codai Themes API
  slug: codai-ro-themes-api
- baseURL: https://auth.codai.ro
  baseurl_source: declared
  description: Token issuance, introspection (RFC 7662) and revocation (RFC 7009).
  name: codai Tokens API
  slug: codai-ro-tokens-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'Native web tools for agents: verified web search, a server-side page fetch with an SSRF guard and asynchronous deep research (`/v1/research`). The contract (names, JSON schemas, limits, how results re'
  name: codai Tools API
  slug: codai-ro-tools-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: Voice recordings turned into speaker-labelled transcripts with AI insights (summary, key points, action items, decisions, open questions, suggested agent prompts). Romanian and English, with diarizati
  name: codai Transcripts API
  slug: codai-ro-transcripts-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'Event triggers: an inbound webhook source you own (GitHub, Sentry, GCP Cloud Monitoring, a generic signed JSON sender, a form, or a manual fire) that turns each delivery into a normalized event card a'
  name: codai Triggers API
  slug: codai-ro-triggers-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'Your own usage and API keys, the same data the hub shows. `GET /v1/usage` splits requests, errors, tasks, tokens and cost by day, key, device, app, platform, model, client or tag over at most 400 UTC '
  name: codai Usage & keys API
  slug: codai-ro-usage-keys-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'codai Vault: a zero-knowledge credentials manager for you and your agents. Clients encrypt everything (XChaCha20-Poly1305, keys wrapped with X-Wing post-quantum hybrid) before upload, so these endpoin'
  name: codai Vault API
  slug: codai-ro-vault-api
- baseURL: https://ai.codai.ro
  baseurl_source: declared
  description: 'Visual QA for codai surfaces (operator-only, super_admin keys): capture runs upload screenshots and issues, findings (`UI-<n>`) are claimed, fixed and verified by a clean re-capture of the screen (`SC'
  name: codai Visual QA API
  slug: codai-ro-visual-qa-api
- baseURL: https://auth.codai.ro
  baseurl_source: declared
  description: OpenID Connect UserInfo.
  name: codai User Info API
  slug: codai-ro-user-info-api
artifact_total: 129
asyncapis:
- description: ''
  name: Codai Ro Webhooks
  slug: codai-ro-webhooks
common:
- group: other
  href: https://artifacts.apis.io/codai-ro/capabilities/codai-ro-capability-edges.yml
  title: codai Business Capability Map
  type: CapabilityMap
  url: capabilities/codai-ro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/codai-ro/agentic-access/codai-ro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codai-ro-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/codai-ro/rate-limits/codai-ro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codai-ro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codai-ro/plans/codai-ro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codai-ro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codai-ro/rules/codai-ro-rules.yml
  title: ''
  type: Spectral
  url: rules/codai-ro-rules.yml
- group: design
  href: https://artifacts.apis.io/codai-ro/json-ld/codai-ro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codai-ro-context.jsonld
- group: design
  href: https://artifacts.apis.io/codai-ro/vocabulary/codai-ro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codai-ro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/codai-ro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/codai-ro/asyncapi/codai-ro-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/codai-ro-webhooks.yml
- group: design
  href: https://artifacts.apis.io/codai-ro/data-model/codai-ro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codai-ro-data-model.yml
- group: build
  href: https://artifacts.apis.io/codai-ro/cli/codai-ro-cli.yml
  title: ''
  type: CLI
  url: cli/codai-ro-cli.yml
- group: operate
  href: https://artifacts.apis.io/codai-ro/changelog/codai-ro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codai-ro-changelog.yml
- group: design
  href: https://artifacts.apis.io/codai-ro/conventions/codai-ro-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/codai-ro-conventions.yml
- group: design
  href: https://artifacts.apis.io/codai-ro/conventions/codai-ro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codai-ro-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.codai.ro/docs/api
- group: design
  href: https://artifacts.apis.io/codai-ro/lifecycle/codai-ro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codai-ro-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codai-ro/errors/codai-ro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codai-ro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codai-ro/conformance/codai-ro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codai-ro-conformance.yml
- group: other
  href: https://artifacts.apis.io/codai-ro/overlays/codai-ro-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/codai-ro-auth-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/codai-ro/llms/codai-ro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codai-ro-llms.txt
- group: build
  href: https://artifacts.apis.io/codai-ro/mcp/codai-ro-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/codai-ro-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/codai-ro/mcp/codai-ro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codai-ro-mcp.yml
- group: auth
  href: https://artifacts.apis.io/codai-ro/well-known/codai-ro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codai-ro-security.txt
- group: auth
  href: https://artifacts.apis.io/codai-ro/well-known/codai-ro-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codai-ro-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/codai-ro/well-known/codai-ro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codai-ro-well-known.yml
- group: other
  href: https://artifacts.apis.io/codai-ro/hosts/codai-ro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codai-ro-hosts.yml
- group: build
  href: https://artifacts.apis.io/codai-ro/integrations/codai-ro-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/codai-ro-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/codai-ro/vendors/codai-ro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codai-ro-vendors.yml
- group: build
  href: https://artifacts.apis.io/codai-ro/packages/codai-ro-packages.yml
  title: ''
  type: Packages
  url: packages/codai-ro-packages.yml
- group: auth
  href: https://artifacts.apis.io/codai-ro/scopes/codai-ro-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/codai-ro-scopes.yml
- group: auth
  href: https://artifacts.apis.io/codai-ro/authentication/codai-ro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codai-ro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/codai-ro/security/codai-ro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codai-ro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codai-ro/security/codai-ro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codai-ro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codai.ro/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.codai.ro
- group: docs
  title: ''
  type: APIReference
  url: https://docs.codai.ro/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.codai.ro/docs
- group: build
  title: ''
  type: SDKs
  url: https://docs.codai.ro/docs/sdks
- group: operate
  title: ''
  type: ChangeLog
  url: https://codai.ro/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://codai.ro/pricing
- group: operate
  title: ''
  type: Support
  url: https://codai.ro/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codai-ro
- group: start
  title: ''
  type: Login
  url: https://hub.codai.ro/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.codai.ro/
- group: auth
  title: ''
  type: Security
  url: https://codai.ro/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codai.ro/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codai.ro/privacy
- group: operate
  href: https://artifacts.apis.io/codai-ro/deprecation/codai-ro-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/codai-ro-deprecation-policy.yml
- group: commercial
  href: https://artifacts.apis.io/codai-ro/terms/codai-ro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codai-ro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codai-ro/privacy/codai-ro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codai-ro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codai-ro/eligibility/codai-ro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codai-ro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/codai-ro/ai-preferences/codai-ro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/codai-ro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/codai-ro/data-license/codai-ro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codai-ro-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/codai-ro/codai-phone
created: '2026-11-04'
description: 'codai is an AI-for-code service built in Romania by Interactive Media Solutions S.R.L. It offers a single OpenAI-compatible endpoint (https://ai.codai.ro/v1, model name ''codai'') that routes requests to approved models with automatic failover, currently Anthropic''s Claude models, with its own codai-1 model in opt-in beta. Billing is outcome-based: a flat fee per task verified as successful by tests, the harness or user confirmation, with failed attempts costing at most raw tokens. It works with GitHub Copilot, Cursor, Claude Code, Codex CLI and OpenAI SDKs, offers server-side sandboxed tools and persistent memory, and hosts account data and gateway in the EU.'
image: https://codai.ro/icon-512.png
json_schemas:
- name: Account view
  property_count: 14
  slug: codai-ro-account-view
- name: Run accepted
  property_count: 3
  slug: codai-ro-agent-run-accepted
- name: Agent run request
  property_count: 5
  slug: codai-ro-agent-run-request
- name: Agent run
  property_count: 11
  slug: codai-ro-agent-run
- name: Agent run statistics
  property_count: 10
  slug: codai-ro-agent-run-stats
- name: Agent run step
  property_count: 8
  slug: codai-ro-agent-run-step
- name: Synchronous run result
  property_count: 5
  slug: codai-ro-agent-sync-result
- name: Chat completion request
  property_count: 17
  slug: codai-ro-chat-completion-request
- name: Connect key response
  property_count: 5
  slug: codai-ro-connect-key-response
- name: Model list
  property_count: 2
  slug: codai-ro-core-model-list
- name: Status
  property_count: 3
  slug: codai-ro-core-status
- name: Device authorization response
  property_count: 6
  slug: codai-ro-device-authorization-response
- name: Device
  property_count: 9
  slug: codai-ro-device-list-item
- name: Device patch
  property_count: 2
  slug: codai-ro-device-patch
- name: Device (after patch)
  property_count: 6
  slug: codai-ro-device-patched
- name: DevicePluginItem
  property_count: 7
  slug: codai-ro-device-plugin-item
- name: Create environment body
  property_count: 8
  slug: codai-ro-environment-create-body
- name: Environment detail
  property_count: 6
  slug: codai-ro-environment-detail
- name: Environment member
  property_count: 9
  slug: codai-ro-environment-member
- name: Environment
  property_count: 27
  slug: codai-ro-environment
- name: Agent task
  property_count: 12
  slug: codai-ro-environment-task
- name: FeedCommentCreateInput
  property_count: 4
  slug: codai-ro-feed-comment-create-input
- name: FeedPostCreateInput
  property_count: 6
  slug: codai-ro-feed-post-create-input
- name: FeedPost
  property_count: 18
  slug: codai-ro-feed-post
- name: FeedPublicPost
  property_count: 15
  slug: codai-ro-feed-public-post
- name: FeedPublicProfilePage
  property_count: 3
  slug: codai-ro-feed-public-profile-page
- name: FeedPublicSitemap
  property_count: 2
  slug: codai-ro-feed-public-sitemap
- name: HeartbeatMonitor
  property_count: 12
  slug: codai-ro-heartbeat-monitor
- name: Host exec request body
  property_count: 4
  slug: codai-ro-host-exec-body
- name: Host exec response
  property_count: 4
  slug: codai-ro-host-exec-response
- name: Host exec result body
  property_count: 3
  slug: codai-ro-host-exec-result-body
- name: Host presence
  property_count: 10
  slug: codai-ro-host-presence
- name: Introspection response
  property_count: 10
  slug: codai-ro-introspection-response
- name: ListCreateInput
  property_count: 5
  slug: codai-ro-list-create-input
- name: ListItemInput
  property_count: 8
  slug: codai-ro-list-item-input
- name: ListItemPatchInput
  property_count: 6
  slug: codai-ro-list-item-patch-input
- name: ListItem
  property_count: 16
  slug: codai-ro-list-item
- name: List
  property_count: 12
  slug: codai-ro-list
- name: MemoryList
  property_count: 2
  slug: codai-ro-memory-list
- name: MemorySearchResult
  property_count: 1
  slug: codai-ro-memory-search-result
- name: Music Room song
  property_count: 25
  slug: codai-ro-music-room
- name: OpenID Provider metadata
  property_count: 20
  slug: codai-ro-open-id-configuration
- name: Add member body
  property_count: 3
  slug: codai-ro-org-add-member-body
- name: Create share body
  property_count: 4
  slug: codai-ro-org-create-share-body
- name: Org member
  property_count: 4
  slug: codai-ro-org-member
- name: Session share
  property_count: 9
  slug: codai-ro-org-session-share
- name: Shared session
  property_count: 13
  slug: codai-ro-org-shared-session
- name: Org
  property_count: 5
  slug: codai-ro-org-with-role
- name: Project
  property_count: 15
  slug: codai-ro-project
- name: Prompt
  property_count: 34
  slug: codai-ro-prompt
- name: Readiness response
  property_count: 2
  slug: codai-ro-ready-response
- name: Attestation
  property_count: 15
  slug: codai-ro-resolve-attestation
- name: Balance
  property_count: 3
  slug: codai-ro-resolve-balance
- name: Declined
  property_count: 4
  slug: codai-ro-resolve-declined
- name: Resolve intake
  property_count: 5
  slug: codai-ro-resolve-intake
- name: Job
  property_count: 16
  slug: codai-ro-resolve-job
- name: Quote
  property_count: 9
  slug: codai-ro-resolve-quote
- name: Create sandbox request
  property_count: 5
  slug: codai-ro-sandbox-create
- name: Exec stream event
  property_count: 0
  slug: codai-ro-sandbox-exec-event
- name: Exec request
  property_count: 9
  slug: codai-ro-sandbox-exec-request
- name: Run code result
  property_count: 7
  slug: codai-ro-sandbox-run-code-result
- name: One-shot run request
  property_count: 13
  slug: codai-ro-sandbox-run-request
- name: Sandbox
  property_count: 12
  slug: codai-ro-sandbox
- name: ScheduleAuditEntry
  property_count: 9
  slug: codai-ro-schedule-audit-entry
- name: ScheduleInput
  property_count: 19
  slug: codai-ro-schedule-input
- name: ScheduleRun
  property_count: 14
  slug: codai-ro-schedule-run
- name: Schedule
  property_count: 27
  slug: codai-ro-schedule
- name: SchedulerHost
  property_count: 11
  slug: codai-ro-scheduler-host
- name: SessionControl
  property_count: 11
  slug: codai-ro-session-control
- name: SessionDispatchInbox
  property_count: 2
  slug: codai-ro-session-dispatch-inbox
- name: SessionDispatchResponse
  property_count: 8
  slug: codai-ro-session-dispatch-response
- name: SessionEvent
  property_count: 7
  slug: codai-ro-session-event
- name: Session
  property_count: 12
  slug: codai-ro-session
- name: ShareRequest
  property_count: 11
  slug: codai-ro-share-request
- name: Studio export
  property_count: 21
  slug: codai-ro-studio-export
- name: Token request
  property_count: 12
  slug: codai-ro-token-request
- name: Token response
  property_count: 6
  slug: codai-ro-token-response
- name: Search request
  property_count: 13
  slug: codai-ro-tool-search-request
jsonld:
- class_count: 120
  name: Codai Ro Context
  property_count: 375
  slug: codai-ro-context
layout: provider
mcp_servers:
- description: Remote MCP server at ai.codai.ro over streamable HTTP requiring OAuth; 167 tools listed.
  name: codai MCP Server
  slug: codai
modified: '2026-11-04'
name: codai
nav: Providers
network: true
overview: 'codai publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Account API, Agents API, Attestations API, and 32 more. Tagged areas include Company, Artificial Intelligence, Code Generation, Developer Tools, and LLM Gateway.


  The codai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  codai''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 47 more developer resources.'
plans:
- name: codai Plans Pricing
  plan_count: 10
  slug: codai-ro-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 8
  name: codai Rate Limits
  slug: codai-ro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: codai API Rules
  rule_count: 68
  severity_counts:
    error: 46
    hint: 0
    info: 7
    warn: 15
  slug: codai-ro-rules
scopes:
- name: codai Scopes
  scope_count: 9
  slug: codai-ro-scopes
  summary_line: 9 scopes · authorizationCode/deviceCode
score:
  band: exemplar
  composite: 80.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 70.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.65
  coverage:
    artifact_dirs: 39
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 75.7
    developer_ergonomics: 62.2
    discoverability: 90.0
    operational_transparency: 83.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 80.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 35
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: codai Authentication
  slug: codai-ro-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: codai Domain Security
  slug: codai-ro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: codai Vulnerability Disclosure
  slug: codai-ro-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: chat-with-the-codai-router
  slug: codai-ro-chat-with-the-codai-router
  url: https://artifacts.apis.io/codai-ro/skills/codai-ro-chat-with-the-codai-router.md
- name: fix-a-github-issue-with-resolve
  slug: codai-ro-fix-a-github-issue-with-resolve
  url: https://artifacts.apis.io/codai-ro/skills/codai-ro-fix-a-github-issue-with-resolve.md
- name: manage-persistent-memory
  slug: codai-ro-manage-persistent-memory
  url: https://artifacts.apis.io/codai-ro/skills/codai-ro-manage-persistent-memory.md
- name: research-the-web
  slug: codai-ro-research-the-web
  url: https://artifacts.apis.io/codai-ro/skills/codai-ro-research-the-web.md
- name: run-code-in-a-sandbox
  slug: codai-ro-run-code-in-a-sandbox
  url: https://artifacts.apis.io/codai-ro/skills/codai-ro-run-code-in-a-sandbox.md
slug: codai-ro
tags:
- Company
- Artificial Intelligence
- Code Generation
- Developer Tools
- LLM Gateway
- OpenAI-Compatible
- Model Routing
- Romania
website: https://codai.ro/
---
