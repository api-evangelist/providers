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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: OpsBrain Agentic Access
  operation_count: 19
  slug: opsbrain-io-agentic-access
  summary_line: 19 operations · 4 acting
api_count: 1
apis:
- description: Hosted Model Context Protocol server over Streamable HTTP that gives Claude, Cursor, VS Code and custom agents tools to look up workflows, runs, open flags, insights, team queues and suggestions, and,
  name: OpsBrain MCP Server
  slug: opsbrain-mcp-server
- description: 'Push events from an ERP, WMS, CRM, Zap or n8n flow into OpsBrain so run triggers can create runs in a team''s queue. Per-source bearer tokens (obt_), optional HMAC signatures, a test mode and a sample '
  name: OpsBrain Ingest API
  slug: opsbrain-ingest-api
- description: Signed outbound JSON events (workflow, run, flag, step, suggestion, membership and integration events) delivered to your own HTTPS endpoint with HMAC-SHA256 signatures, retries with backoff and a deli
  name: OpsBrain Webhooks
  slug: opsbrain-webhooks
- baseURL: https://app.opsbrain.io/api/v1
  baseurl_source: declared
  description: The key and organization behind a request.
  name: OpsBrain Account API
  slug: opsbrain-io-account-api
- baseURL: https://app.opsbrain.io/api/v1
  baseurl_source: declared
  description: Flags workers raised on steps.
  name: OpsBrain Flags API
  slug: opsbrain-io-flags-api
- baseURL: https://app.opsbrain.io/api/v1
  baseurl_source: declared
  description: Health and performance from the nightly snapshots.
  name: OpsBrain Insights API
  slug: opsbrain-io-insights-api
- baseURL: https://app.opsbrain.io/api/v1
  baseurl_source: declared
  description: People in the organization.
  name: OpsBrain Members API
  slug: opsbrain-io-members-api
- baseURL: https://app.opsbrain.io/api/v1
  baseurl_source: declared
  description: Runs and their audit trail, and queueing new runs.
  name: OpsBrain Runs API
  slug: opsbrain-io-runs-api
- baseURL: https://app.opsbrain.io/api/v1
  baseurl_source: declared
  description: Suggestions for improving workflows.
  name: OpsBrain Suggestions API
  slug: opsbrain-io-suggestions-api
- baseURL: https://app.opsbrain.io/api/v1
  baseurl_source: declared
  description: Teams and their queues.
  name: OpsBrain Teams API
  slug: opsbrain-io-teams-api
- baseURL: https://app.opsbrain.io/api/v1
  baseurl_source: declared
  description: Workflows, their versions and steps, and drafts started from text.
  name: OpsBrain Workflows API
  slug: opsbrain-io-workflows-api
artifact_total: 29
asyncapis:
- description: ''
  name: Opsbrain Io Webhooks
  slug: opsbrain-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/opsbrain-io/agentic-access/opsbrain-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opsbrain-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/opsbrain-io/rate-limits/opsbrain-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opsbrain-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opsbrain-io/plans/opsbrain-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opsbrain-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opsbrain-io/rules/opsbrain-io-rules.yml
  title: ''
  type: Spectral
  url: rules/opsbrain-io-rules.yml
- group: design
  href: https://artifacts.apis.io/opsbrain-io/json-ld/opsbrain-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opsbrain-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/opsbrain-io/vocabulary/opsbrain-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opsbrain-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opsbrain-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opsbrain-io/data-model/opsbrain-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opsbrain-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/opsbrain-io/conventions/opsbrain-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/opsbrain-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/opsbrain-io/conventions/opsbrain-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opsbrain-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/opsbrain-io/sandbox/opsbrain-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/opsbrain-io-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://app.opsbrain.io/docs/api-overview
- group: design
  href: https://artifacts.apis.io/opsbrain-io/lifecycle/opsbrain-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opsbrain-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opsbrain-io/errors/opsbrain-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opsbrain-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opsbrain-io/conformance/opsbrain-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opsbrain-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/opsbrain-io/overlays/opsbrain-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opsbrain-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/opsbrain-io/llms/opsbrain-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opsbrain-io-llms.txt
- group: other
  href: https://artifacts.apis.io/opsbrain-io/hosts/opsbrain-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opsbrain-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/opsbrain-io/integrations/opsbrain-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opsbrain-io-integration-edges.yml
- group: design
  title: ''
  type: Webhooks
  url: https://opsbrain.io/integrations/webhooks
- group: auth
  href: https://artifacts.apis.io/opsbrain-io/authentication/opsbrain-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opsbrain-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/opsbrain-io/security/opsbrain-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opsbrain-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opsbrain.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://opsbrain.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://app.opsbrain.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.opsbrain.io/docs/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://opsbrain.io/developers/getting-started
- group: operate
  title: ''
  type: Support
  url: https://opsbrain.io/help
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpsBrainIO
- group: commercial
  title: ''
  type: Pricing
  url: https://opsbrain.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.opsbrain.io/register
- group: start
  title: ''
  type: Login
  url: https://app.opsbrain.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opsbrain.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opsbrain.io/privacy
- group: build
  title: ''
  type: Integrations
  url: https://opsbrain.io/integrations
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@opsbrainhq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://opsbrain.io/privacy
created: '2026-12-25'
description: OpsBrain is an operational execution platform from OpsBrain, Inc. that turns documents, videos and screen recordings into step-by-step workflows (SOPs) that frontline teams in logistics, manufacturing, food production and retail run on their phones, with flags, skipped-step tracking, insights and AI improvement suggestions. Developers get a REST API (OpenAPI 3.1) to read workflows, runs, flags, teams and insights and to queue runs, a hosted MCP server for AI assistants, signed outbound webhooks, Zapier triggers and an Ingest API that lets ERP, WMS and CRM systems create runs.
image: https://opsbrain.io/images/og/opsbrain.png
json_schemas:
- name: CreateDraftWorkflowRequest
  property_count: 3
  slug: opsbrain-io-create-draft-workflow-request
- name: MemberList
  property_count: 2
  slug: opsbrain-io-member-list
- name: QueueRunRequest
  property_count: 7
  slug: opsbrain-io-queue-run-request
- name: SuggestionList
  property_count: 2
  slug: opsbrain-io-suggestion-list
- name: VersionList
  property_count: 2
  slug: opsbrain-io-version-list
- name: WorkflowList
  property_count: 2
  slug: opsbrain-io-workflow-list
jsonld:
- class_count: 45
  name: Opsbrain Io Context
  property_count: 107
  slug: opsbrain-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.opsbrain.io over streamable HTTP requiring an API key; 12 tools listed.
  name: OpsBrain MCP Server
  slug: io-opsbrain-mcp
modified: '2026-12-25'
name: OpsBrain
nav: Providers
network: true
overview: 'OpsBrain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Flags API, Insights API, and 8 more. Tagged areas include Company, SOP, Workflows, Frontline Work, and MCP.


  The OpsBrain catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OpsBrain''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, pricing, and 30 more developer resources.'
plans:
- name: OpsBrain Plans Pricing
  plan_count: 4
  slug: opsbrain-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 6
  name: OpsBrain Rate Limits
  slug: opsbrain-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: OpsBrain API Rules
  rule_count: 60
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 4
  slug: opsbrain-io-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.25
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.7
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpsBrain Authentication
  slug: opsbrain-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpsBrain Domain Security
  slug: opsbrain-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: queue-a-run
  slug: opsbrain-io-queue-a-run
  url: https://artifacts.apis.io/opsbrain-io/skills/opsbrain-io-queue-a-run.md
- name: triage-open-flags
  slug: opsbrain-io-triage-open-flags
  url: https://artifacts.apis.io/opsbrain-io/skills/opsbrain-io-triage-open-flags.md
- name: workflow-health-review
  slug: opsbrain-io-workflow-health-review
  url: https://artifacts.apis.io/opsbrain-io/skills/opsbrain-io-workflow-health-review.md
slug: opsbrain-io
tags:
- Company
- SOP
- Workflows
- Frontline Work
- MCP
- Webhook
- Logistics
- Manufacturing
website: https://opsbrain.io/
---
