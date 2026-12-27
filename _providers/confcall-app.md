---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: confcall Agentic Access
  operation_count: 14
  slug: confcall-app-agentic-access
  summary_line: 14 operations · 5 acting
api_count: 1
apis:
- description: Hosted MCP server (streamable-HTTP) at https://mcp.confcall.app. It is a thin 1:1 facade over the confcall REST control plane and needs the caller's own sk_ API key on every request. It is listed in t
  name: confcall MCP Server
  slug: confcall-mcp-server
- baseURL: https://meet.confcall.app
  baseurl_source: declared
  description: The Artifacts API from confcall — 1 operation(s) for artifacts.
  name: confcall Artifacts API
  slug: confcall-app-artifacts-api
- baseURL: https://meet.confcall.app
  baseurl_source: declared
  description: The Embed API from confcall — 2 operation(s) for embed.
  name: confcall Embed API
  slug: confcall-app-embed-api
- baseURL: https://meet.confcall.app
  baseurl_source: declared
  description: The Recordings API from confcall — 5 operation(s) for recordings.
  name: confcall Recordings API
  slug: confcall-app-recordings-api
- baseURL: https://meet.confcall.app
  baseurl_source: declared
  description: The Rooms API from confcall — 5 operation(s) for rooms.
  name: confcall Rooms API
  slug: confcall-app-rooms-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/confcall-app/capabilities/confcall-app-capability-edges.yml
  title: confcall Business Capability Map
  type: CapabilityMap
  url: capabilities/confcall-app-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/confcall-app/integrations/confcall-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/confcall-app-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/confcall-app/agentic-access/confcall-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/confcall-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/confcall-app/plans/confcall-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/confcall-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/confcall-app/rules/confcall-app-rules.yml
  title: ''
  type: Spectral
  url: rules/confcall-app-rules.yml
- group: design
  href: https://artifacts.apis.io/confcall-app/json-ld/confcall-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/confcall-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/confcall-app/vocabulary/confcall-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/confcall-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/confcall-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/confcall-app/data-model/confcall-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/confcall-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/confcall-app/components/confcall-app-components.yml
  title: ''
  type: Components
  url: components/confcall-app-components.yml
- group: design
  href: https://artifacts.apis.io/confcall-app/conventions/confcall-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/confcall-app-conventions.yml
- group: start
  href: https://artifacts.apis.io/confcall-app/sandbox/confcall-app-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/confcall-app-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/confcall-app/lifecycle/confcall-app-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/confcall-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/confcall-app/lifecycle/confcall-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/confcall-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/confcall-app/errors/confcall-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/confcall-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/confcall-app/conformance/confcall-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/confcall-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/confcall-app/overlays/confcall-app-control-plane-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/confcall-app-control-plane-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/confcall-app/llms/confcall-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/confcall-app-llms.txt
- group: build
  href: https://artifacts.apis.io/confcall-app/mcp/confcall-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/confcall-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/confcall-app/mcp/confcall-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/confcall-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/confcall-app/hosts/confcall-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/confcall-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/confcall-app/packages/confcall-app-packages.yml
  title: ''
  type: SDKs
  url: packages/confcall-app-packages.yml
- group: build
  href: https://artifacts.apis.io/confcall-app/packages/confcall-app-packages.yml
  title: ''
  type: Packages
  url: packages/confcall-app-packages.yml
- group: auth
  href: https://artifacts.apis.io/confcall-app/authentication/confcall-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/confcall-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/confcall-app/scopes/confcall-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/confcall-app-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://confcall.app/
- group: auth
  href: https://artifacts.apis.io/confcall-app/security/confcall-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/confcall-app-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.confcall.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.confcall.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.confcall.app/api-reference.html
- group: commercial
  title: ''
  type: Pricing
  url: https://confcall.app/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://auth.confcall.app/signin?redirect_uri=https%3A%2F%2Fmeet.confcall.app&app_id=confcall&providers=google,microsoft&source=confcall_marketing
- group: start
  title: ''
  type: Login
  url: https://meet.confcall.app/
created: '2026-11-04'
description: confcall is an embeddable, agent-native video and phone room with an AI agent built in. Developers drop the <conference-room> web component into their own product, drive rooms over a REST control plane or an MCP server (create rooms, mint join sessions, invite the AI agent, pull transcripts and recordings with a secret sk_ API key), and receive transcripts, summaries and action items in their own database. Built on LiveKit, it covers web, phone and chat channels, with usage-based pricing per participant-minute and a worked Salesforce Lightning integration example.
image: https://confcall.app/og-image.png
json_schemas:
- name: AiAgentInviteResult
  property_count: 6
  slug: confcall-app-ai-agent-invite-result
- name: AiAgentStatus
  property_count: 3
  slug: confcall-app-ai-agent-status
- name: ArtifactBundle
  property_count: 15
  slug: confcall-app-artifact-bundle
- name: Recording
  property_count: 14
  slug: confcall-app-recording
- name: RoomInfo
  property_count: 10
  slug: confcall-app-room-info
- name: StreamReference
  property_count: 5
  slug: confcall-app-stream-reference
jsonld:
- class_count: 10
  name: Confcall App Context
  property_count: 53
  slug: confcall-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.confcall.app over streamable HTTP requiring an API key; 12 tools listed.
  name: confcall MCP Server
  slug: confcall-mcp-server
modified: '2026-11-04'
name: confcall
nav: Providers
network: true
overview: 'confcall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Artifacts API, Embed API, Recordings API, and 2 more. Tagged areas include Company, Video Conferencing, AI Agents, Embeddable Widgets, and Telephony.


  The confcall catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  confcall''s developer surface includes sandbox, authentication, documentation, API reference, pricing, signup flow, and 27 more developer resources.'
plans:
- name: confcall Plans Pricing
  plan_count: 1
  slug: confcall-app-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: confcall Rate Limits
  slug: confcall-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: confcall API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: confcall-app-rules
scopes:
- name: confcall Scopes
  scope_count: 5
  slug: confcall-app-scopes
  summary_line: 5 scopes · clientCredentials
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 15.1
      score: 19.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.81
  coverage:
    artifact_dirs: 31
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 63.4
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: confcall Authentication
  slug: confcall-app-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: confcall Domain Security
  slug: confcall-app-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: access-recordings
  slug: confcall-app-access-recordings
  url: https://artifacts.apis.io/confcall-app/skills/confcall-app-access-recordings.md
- name: embed-meeting-with-ai-notetaker
  slug: confcall-app-embed-meeting-with-ai-notetaker
  url: https://artifacts.apis.io/confcall-app/skills/confcall-app-embed-meeting-with-ai-notetaker.md
- name: retrieve-meeting-outcomes
  slug: confcall-app-retrieve-meeting-outcomes
  url: https://artifacts.apis.io/confcall-app/skills/confcall-app-retrieve-meeting-outcomes.md
slug: confcall-app
tags:
- Company
- Video Conferencing
- AI Agents
- Embeddable Widgets
- Telephony
- Transcription
- MCP
- Communications
website: https://confcall.app/
---
