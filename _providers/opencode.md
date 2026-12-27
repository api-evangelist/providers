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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 136
  human_in_the_loop: 3
  name: OpenCode Agentic Access
  operation_count: 242
  slug: opencode-agentic-access
  summary_line: 242 operations · 136 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: Model inference for OpenCode Models and OpenCode Go through provider-compatible endpoints under https://opencode.ai/inference, a Responses WebSocket, and a batches API for asynchronous jobs. Not cover
  name: OpenCode Inference API
  slug: opencode-inference-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: The agent API from OpenCode, for agent.
  name: OpenCode Agent API
  slug: opencode-agent-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Budget-only management with budgets:write. Non-budget rules are preserved on update and deletion. Service account keys cannot modify policies covering their own service account.
  name: OpenCode Budget policies API
  slug: opencode-budget-policies-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: 'Service-account operations for member budgets. Retired: only workspaces OpenCode has enabled can call it; others receive 403 and should use /api/v2/budget-policies.'
  name: OpenCode Budgets API
  slug: opencode-budgets-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Experimental command routes.
  name: OpenCode Command API
  slug: opencode-command-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Location-scoped configuration routes.
  name: OpenCode Config API
  slug: opencode-config-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: The credential API from OpenCode, for credential.
  name: OpenCode Credential API
  slug: opencode-credential-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: The debug API from OpenCode, for debug.
  name: OpenCode Debug API
  slug: opencode-debug-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Experimental event stream routes.
  name: OpenCode Event API
  slug: opencode-event-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: The experimental API from OpenCode, for experimental.
  name: OpenCode Experimental API
  slug: opencode-experimental-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Experimental location-scoped filesystem routes.
  name: OpenCode Filesystem API
  slug: opencode-filesystem-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Experimental feature flag routes.
  name: OpenCode Flag API
  slug: opencode-flag-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Location form routes.
  name: OpenCode Form API
  slug: opencode-form-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Experimental one-shot generation routes.
  name: OpenCode Generate API
  slug: opencode-generate-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Integration discovery and authentication routes.
  name: OpenCode Integration API
  slug: opencode-integration-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Inspect the authenticated workspace, credential identity, and resolved scopes, and manage your own personal spend alerts.
  name: OpenCode Introspection API
  slug: opencode-introspection-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: List, create, resend and revoke workspace invitations.
  name: OpenCode Invitations API
  slug: opencode-invitations-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: The location API from OpenCode, for location.
  name: OpenCode Location API
  slug: opencode-location-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: MCP server and resource routes.
  name: OpenCode MCP API
  slug: opencode-mcp-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: 'Simple policy-backed member budgets. Existing v1 integrations can change the URL version without changing their request bodies or existing response fields. Retired: only workspaces OpenCode has enable'
  name: OpenCode Member budgets API
  slug: opencode-member-budgets-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: List, inspect, tag, update roles, and remove workspace members.
  name: OpenCode Members API
  slug: opencode-members-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: The migration API from OpenCode, for migration.
  name: OpenCode Migration API
  slug: opencode-migration-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Experimental model routes.
  name: OpenCode Model API
  slug: opencode-model-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: The models a member, personal API key or service account can use.
  name: OpenCode Models API
  slug: opencode-models-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Experimental permission routes.
  name: OpenCode Permission API
  slug: opencode-permission-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Prototype persistent PTY routes.
  name: OpenCode Persistent Pty API
  slug: opencode-persistentpty-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Experimental plugin routes.
  name: OpenCode Plugin API
  slug: opencode-plugin-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Project routes.
  name: OpenCode Project API
  slug: opencode-project-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Experimental provider routes.
  name: OpenCode Provider API
  slug: opencode-provider-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Experimental location-scoped PTY routes.
  name: OpenCode Pty API
  slug: opencode-pty-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Location-scoped project references.
  name: OpenCode Reference API
  slug: opencode-reference-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Plugin RPC routes.
  name: OpenCode Rpc API
  slug: opencode-rpc-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: The server API from OpenCode, for server.
  name: OpenCode Server API
  slug: opencode-server-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Experimental message routes.
  name: OpenCode Session API
  slug: opencode-session-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Location-scoped shell command routes.
  name: OpenCode Shell API
  slug: opencode-shell-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Experimental skill routes.
  name: OpenCode Skill API
  slug: opencode-skill-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: List workspace tags with display names and member counts, and rename manual tags.
  name: OpenCode Tags API
  slug: opencode-tags-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Location-scoped version control routes.
  name: OpenCode VCS API
  slug: opencode-vcs-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Experimental server-brokered voice session routes.
  name: OpenCode Voice API
  slug: opencode-voice-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Location-scoped web search routes.
  name: OpenCode Websearch API
  slug: opencode-websearch-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Project-based worktree management routes.
  name: OpenCode Worktree API
  slug: opencode-worktree-api
- baseURL: https://opencode.ai/console
  baseurl_source: declared
  description: Daily usage export for workspace admins and service accounts.
  name: OpenCode Usage API
  slug: opencode-usage-api
artifact_total: 62
asyncapis:
- description: ''
  name: Opencode Webhooks
  slug: opencode-webhooks
common:
- group: start
  title: ''
  type: Sandbox
  url: https://opencode.ai/console
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.opencode.ai/
- group: build
  href: https://artifacts.apis.io/opencode/integrations/opencode-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opencode-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/opencode/agentic-access/opencode-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opencode-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/opencode/rate-limits/opencode-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opencode-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opencode/plans/opencode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opencode-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opencode/rules/opencode-rules.yml
  title: ''
  type: Spectral
  url: rules/opencode-rules.yml
- group: design
  href: https://artifacts.apis.io/opencode/json-ld/opencode-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opencode-context.jsonld
- group: design
  href: https://artifacts.apis.io/opencode/vocabulary/opencode-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opencode-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opencode/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opencode/asyncapi/opencode-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/opencode-webhooks.yml
- group: design
  href: https://artifacts.apis.io/opencode/data-model/opencode-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opencode-data-model.yml
- group: build
  href: https://artifacts.apis.io/opencode/cli/opencode-cli.yml
  title: ''
  type: CLI
  url: cli/opencode-cli.yml
- group: operate
  href: https://artifacts.apis.io/opencode/changelog/opencode-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opencode-changelog.yml
- group: design
  href: https://artifacts.apis.io/opencode/conventions/opencode-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/opencode-conventions.yml
- group: design
  href: https://artifacts.apis.io/opencode/conventions/opencode-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opencode-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.opencode.ai/
- group: auth
  title: ''
  type: Security
  url: https://github.com/anomalyco/opencode/security/policy
- group: auth
  href: https://artifacts.apis.io/opencode/scopes/opencode-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/opencode-scopes.yml
- group: operate
  href: https://artifacts.apis.io/opencode/lifecycle/opencode-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/opencode-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opencode/lifecycle/opencode-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opencode-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opencode/errors/opencode-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/opencode-error-codes.yml
- group: design
  href: https://artifacts.apis.io/opencode/errors/opencode-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opencode-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opencode/conformance/opencode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opencode-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opencode/llms/opencode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opencode-llms.txt
- group: agent
  href: https://artifacts.apis.io/opencode/llms/opencode-console-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opencode-console-api-llms.txt
- group: auth
  href: https://artifacts.apis.io/opencode/well-known/opencode-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opencode-security.txt
- group: auth
  href: https://artifacts.apis.io/opencode/well-known/opencode-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opencode-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/opencode/well-known/opencode-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opencode-well-known.yml
- group: other
  href: https://artifacts.apis.io/opencode/hosts/opencode-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opencode-hosts.yml
- group: other
  href: https://artifacts.apis.io/opencode/vendors/opencode-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opencode-vendors.yml
- group: build
  href: https://artifacts.apis.io/opencode/packages/opencode-packages.yml
  title: ''
  type: Packages
  url: packages/opencode-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opencode.ai/
- group: build
  title: ''
  type: SDKs
  url: https://opencode.ai/sdk
- group: auth
  href: https://artifacts.apis.io/opencode/authentication/opencode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opencode-authentication.yml
- group: auth
  href: https://artifacts.apis.io/opencode/security/opencode-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/opencode-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/opencode/security/opencode-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opencode-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opencode/security/opencode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencode-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opencode.ai
- group: docs
  title: ''
  type: Documentation
  url: https://opencode.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://opencode.ai/docs/console/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://opencode.ai/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://opencode.ai/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anomalyco
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/anomalyco/opencode
- group: commercial
  title: ''
  type: Pricing
  url: https://opencode.ai/console/go
- group: start
  title: ''
  type: SignUp
  url: https://opencode.ai/console/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opencode.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opencode.ai/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://opencode.ai/press
- group: other
  title: ''
  type: RefundPolicy
  url: https://opencode.ai/legal/refund-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://opencode.ai/legal/privacy-policy
created: '2026-12-23'
description: 'OpenCode is an open source AI coding agent from Anomaly, available as a terminal UI, desktop app, mobile companion and SDK. Each OpenCode install runs a local HTTP server, described by a published OpenAPI document, that the apps, the @opencode/sdk and @opencode/client libraries drive. OpenCode Console is the hosted side: model inference across OpenCode Models and Go subscriptions, batches, usage export, budget policies and workspace member management, with its own public OpenAPI, an agent llms.txt reference and scoped bearer API keys.'
image: https://opencode.ai/favicon.svg
json_schemas:
- name: Integration.AttemptStatus
  property_count: 0
  slug: opencode-integration-attempt-status
- name: Integration.CommandAttemptStatus
  property_count: 0
  slug: opencode-integration-command-attempt-status
- name: Model.Info
  property_count: 21
  slug: opencode-model-info
- name: PersistentPty.Info
  property_count: 13
  slug: opencode-persistent-pty-info
- name: Session.Info
  property_count: 16
  slug: opencode-session-info
- name: SessionStats.Info
  property_count: 12
  slug: opencode-session-stats-info
jsonld:
- class_count: 120
  name: Opencode Context
  property_count: 187
  slug: opencode-context
layout: provider
modified: '2026-12-23'
name: OpenCode
nav: Providers
network: true
overview: 'OpenCode publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Agent API, Budget policies API, Budgets API, and 39 more. Tagged areas include Company, Artificial Intelligence, Coding Agents, Developer Tools, and Open Source.


  The OpenCode catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OpenCode''s developer surface includes sandbox, CLI, changelog, authentication, documentation, API reference, getting-started guide, and 45 more developer resources.'
plans:
- name: OpenCode Plans Pricing
  plan_count: 2
  slug: opencode-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: OpenCode Rate Limits
  slug: opencode-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: OpenCode API Rules
  rule_count: 53
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 18
  slug: opencode-rules
scopes:
- name: OpenCode Scopes
  scope_count: 10
  slug: opencode-scopes
  summary_line: 10 scopes
score:
  band: exemplar
  composite: 72.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.82
      facet: regulatory
      mean: 15.1
      score: 47.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 67.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.47
  coverage:
    artifact_dirs: 29
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 72.7
    developer_ergonomics: 73.8
    discoverability: 85.7
    operational_transparency: 76.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 22.0
      derived: 0
      marker_coverage: 97.6
      total: 41
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: OpenCode Authentication
  slug: opencode-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: OpenCode Domain Security
  slug: opencode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenCode Vulnerability Disclosure
  slug: opencode-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: OpenCode Trust Center
  slug: opencode-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: audit-console-workspace-access
  slug: opencode-audit-console-workspace-access
  url: https://artifacts.apis.io/opencode/skills/opencode-audit-console-workspace-access.md
- name: invite-console-member
  slug: opencode-invite-console-member
  url: https://artifacts.apis.io/opencode/skills/opencode-invite-console-member.md
- name: run-server-session
  slug: opencode-run-server-session
  url: https://artifacts.apis.io/opencode/skills/opencode-run-server-session.md
slug: opencode
tags:
- Company
- Artificial Intelligence
- Coding Agents
- Developer Tools
- Open Source
- Inference
- CLI
- SDK
website: https://opencode.ai
---
