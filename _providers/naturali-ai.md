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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 239
  human_in_the_loop: 7
  name: Naturali Agentic Access
  operation_count: 437
  slug: naturali-ai-agentic-access
  summary_line: 437 operations · 239 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Read the autonomous-execution activity feed
  name: Naturali Activity API
  slug: naturali-ai-activity-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage actors associated with projects
  name: Naturali Actors API
  slug: naturali-ai-actors-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Agent config history and staged rollout
  name: Naturali Agent Versions API
  slug: naturali-ai-agent-versions-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage AI agents
  name: Naturali Agents API
  slug: naturali-ai-agents-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage AI providers
  name: Naturali AI Providers API
  slug: naturali-ai-ai-providers-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Create, scope, rotate and revoke nat_sk_ API keys.
  name: Naturali API Keys API
  slug: naturali-ai-api-keys-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage the human-decision approval queue
  name: Naturali Approvals API
  slug: naturali-ai-approvals-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Link and revoke the channel identities allowed to operate your naturali account through the Naturali Assistant.
  name: Naturali Assistant API
  slug: naturali-ai-assistant-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Query the append-only audit log
  name: Naturali Audit Log API
  slug: naturali-ai-audit-log-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Sign in, refresh and end interactive human sessions.
  name: Naturali Auth API
  slug: naturali-ai-auth-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Inspect continuation chains and how large they have grown
  name: Naturali Chains API
  slug: naturali-ai-chains-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Connect and manage a project's messaging surfaces (WhatsApp, Discord, X).
  name: Naturali Channels API
  slug: naturali-ai-channels-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Store and query keyed JSON items
  name: Naturali Collections API
  slug: naturali-ai-collections-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage conversations
  name: Naturali Conversations API
  slug: naturali-ai-conversations-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage deciders and request decisions from them
  name: Naturali Deciders API
  slug: naturali-ai-deciders-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage documents
  name: Naturali Documents API
  slug: naturali-ai-documents-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Generate text embeddings
  name: Naturali Embeddings API
  slug: naturali-ai-embeddings-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Datasets, evals, and eval runs
  name: Naturali Evaluations API
  slug: naturali-ai-evaluations-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Triage the failure/anomaly exception queue
  name: Naturali Exceptions API
  slug: naturali-ai-exceptions-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage files
  name: Naturali Files API
  slug: naturali-ai-files-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage declarative formation stacks
  name: Naturali Formations API
  slug: naturali-ai-formations-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Inspect generation records
  name: Naturali Generations API
  slug: naturali-ai-generations-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage guardrails
  name: Naturali Guardrails API
  slug: naturali-ai-guardrails-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Route content types to converter tools or agents during ingestion
  name: Naturali Ingestion Rules API
  slug: naturali-ai-ingestion-rules-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Unified search across documents and knowledge sources
  name: Naturali Knowledge API
  slug: naturali-ai-knowledge-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage individual memories (the knowledge items stored in a memory store)
  name: Naturali Memories API
  slug: naturali-ai-memories-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: What a memory store accepts from completed agent turns
  name: Naturali Memory Rules API
  slug: naturali-ai-memory-rules-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage memory store configurations for document retrieval
  name: Naturali Memory Stores API
  slug: naturali-ai-memorystores-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Declare the structure a resource's metadata must satisfy
  name: Naturali Metadata Schemas API
  slug: naturali-ai-metadata-schemas-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage ordered provider+model failover routes
  name: Naturali Model Routes API
  slug: naturali-ai-model-routes-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Browse the model catalog. The catalog is the same for every project.
  name: Naturali Models API
  slug: naturali-ai-models-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage OAuth clients (your apps at third-party providers)
  name: Naturali Oauth Clients API
  slug: naturali-ai-oauth-clients-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Connect actors to third-party providers
  name: Naturali Oauth Connections API
  slug: naturali-ai-oauth-connections-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage orchestrations and their runs
  name: Naturali Orchestrations API
  slug: naturali-ai-orchestrations-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage playbooks and the cases filled against them
  name: Naturali Playbooks API
  slug: naturali-ai-playbooks-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage policies
  name: Naturali Policies API
  slug: naturali-ai-policies-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Create and manage projects — the per-client / per-environment boundary.
  name: Naturali Projects API
  slug: naturali-ai-projects-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage quotas and rate limits
  name: Naturali Quotas API
  slug: naturali-ai-quotas-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage secrets
  name: Naturali Secrets API
  slug: naturali-ai-secrets-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage agent sessions
  name: Naturali Sessions API
  slug: naturali-ai-sessions-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage tasks and their transitions
  name: Naturali Tasks API
  slug: naturali-ai-tasks-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage tools
  name: Naturali Tools API
  slug: naturali-ai-tools-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Inspect execution traces and trace trees
  name: Naturali Traces API
  slug: naturali-ai-traces-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage triggers and inspect firings
  name: Naturali Triggers API
  slug: naturali-ai-triggers-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Read and edit the authenticated account.
  name: Naturali Users API
  slug: naturali-ai-users-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Subscribe an endpoint to a project's events, and audit what was delivered.
  name: Naturali Webhooks API
  slug: naturali-ai-webhooks-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Manage workflow definitions
  name: Naturali Workflows API
  slug: naturali-ai-workflows-api
- baseURL: https://api.naturali.ai
  baseurl_source: declared
  description: Serve a chosen set of a project's tools as an MCP server.
  name: Naturali MCP Servers API
  slug: naturali-ai-mcp-servers-api
artifact_total: 63
asyncapis:
- description: ''
  name: Naturali Ai Webhooks
  slug: naturali-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/naturali-ai/agentic-access/naturali-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/naturali-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/naturali-ai/rate-limits/naturali-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/naturali-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/naturali-ai/plans/naturali-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/naturali-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/naturali-ai/rules/naturali-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/naturali-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/naturali-ai/json-ld/naturali-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/naturali-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/naturali-ai/vocabulary/naturali-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/naturali-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/naturali-ai/asyncapi/naturali-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/naturali-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/naturali-ai/data-model/naturali-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/naturali-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/naturali-ai/changelog/naturali-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/naturali-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/naturali-ai/conventions/naturali-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/naturali-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/naturali-ai/conventions/naturali-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/naturali-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/naturali-ai/authentication/naturali-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/naturali-ai-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://naturali.ai/docs/getting-started/versioning
- group: design
  href: https://artifacts.apis.io/naturali-ai/lifecycle/naturali-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/naturali-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/naturali-ai/errors/naturali-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/naturali-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/naturali-ai/conformance/naturali-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/naturali-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/naturali-ai/llms/naturali-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naturali-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/naturali-ai/well-known/naturali-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/naturali-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/naturali-ai/hosts/naturali-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/naturali-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/naturali-ai/vendors/naturali-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/naturali-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://naturali.ai/status
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.naturali.ai`
- group: auth
  href: https://artifacts.apis.io/naturali-ai/scopes/naturali-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/naturali-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/naturali-ai/security/naturali-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naturali-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://naturali.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://naturali.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://naturali.ai/docs/openapi-specs
- group: start
  title: ''
  type: GettingStarted
  url: https://naturali.ai/docs/tutorials/first-agent-generation
- group: operate
  title: ''
  type: Support
  url: https://naturali.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/naturali-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://naturali.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://naturali.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://naturali.ai/privacy
created: '2026-11-19'
description: Naturali builds autonomous AI agents that can operate across tools, channels, and knowledge sources. Their platform lets users configure agents with versioned tools, models, and data, offering features like WhatsApp and Discord integration, audit logs, and cost tracing. Founded by Pedro Arantes, Naturali aims to simplify AI agent deployment by handling memory, document access, and tool orchestration, providing a free tier with 2,000 runs per month.
image: https://naturali.ai/images/og.jpg
json_schemas:
- name: Agent
  property_count: 30
  slug: naturali-ai-agent
- name: CreateAgentRequest
  property_count: 25
  slug: naturali-ai-create-agent-request
- name: Generation
  property_count: 38
  slug: naturali-ai-generation
- name: OrchestrationRun
  property_count: 26
  slug: naturali-ai-orchestration-run
- name: Tool
  property_count: 19
  slug: naturali-ai-tool
- name: UpdateAgentRequest
  property_count: 26
  slug: naturali-ai-update-agent-request
jsonld:
- class_count: 120
  name: Naturali Ai Context
  property_count: 286
  slug: naturali-ai-context
layout: provider
modified: '2026-11-19'
name: Naturali
nav: Providers
network: true
overview: 'Naturali publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Activity API, Actors API, Agent Versions API, and 45 more. Tagged areas include AI Agents, Automation, Guardrails, Evaluation, and Managed Models.


  The Naturali catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Naturali''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 26 more developer resources.'
plans:
- name: Naturali Plans Pricing
  plan_count: 4
  slug: naturali-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 6
  name: Naturali Rate Limits
  slug: naturali-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Naturali API Rules
  rule_count: 69
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 12
  slug: naturali-ai-rules
scopes:
- name: Naturali Scopes
  scope_count: 1
  slug: naturali-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 59.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.39
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 48.8
    discoverability: 83.9
    operational_transparency: 76.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 6.3
      total: 48
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Naturali Authentication
  slug: naturali-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Naturali Domain Security
  slug: naturali-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: naturali-ai
tags:
- AI Agents
- Automation
- Guardrails
- Evaluation
- Managed Models
website: https://naturali.ai/
---
