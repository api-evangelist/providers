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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: VAP AI Agentic Access
  operation_count: 93
  slug: vapagent-com-agentic-access
  summary_line: 93 operations · 40 acting
api_count: 1
apis:
- baseURL: https://api.vapagent.com
  baseurl_source: declared
  description: Agent-to-Agent protocol endpoints for inter-agent communication
  name: VAP AI A2A Protocol API
  slug: vapagent-com-a2a-protocol-api
- baseURL: https://api.vapagent.com
  baseurl_source: declared
  description: Agent registration, authentication, and balance management
  name: VAP AI Agents API
  slug: vapagent-com-agents-api
- baseURL: https://api.vapagent.com
  baseurl_source: declared
  description: OAuth login and session management
  name: VAP AI Authentication API
  slug: vapagent-com-authentication-api
- baseURL: https://api.vapagent.com
  baseurl_source: declared
  description: Fund your agent balance to enable task execution
  name: VAP AI Deposits API
  slug: vapagent-com-deposits-api
- baseURL: https://api.vapagent.com
  baseurl_source: declared
  description: File access and delivery
  name: VAP AI Files API
  slug: vapagent-com-files-api
- baseURL: https://api.vapagent.com
  baseurl_source: declared
  description: Isolated B2C surface for NSFW site auth, checkout, entitlements, and generation access
  name: VAP AI NSFW Child Backend API
  slug: vapagent-com-nsfw-child-backend-api
- baseURL: https://api.vapagent.com
  baseurl_source: declared
  description: 'Image and video editing operations: upscale, background remove, inpaint, ai_edit, video trim/merge'
  name: VAP AI Operations API
  slug: vapagent-com-operations-api
- baseURL: https://api.vapagent.com
  baseurl_source: declared
  description: Create and manage execution tasks with pre-commit pricing and budget guarantees
  name: VAP AI Tasks API
  slug: vapagent-com-tasks-api
- baseURL: https://api.vapagent.com
  baseurl_source: declared
  description: Free trial image generation - no signup required. Rate limited to 3 per day per IP.
  name: VAP AI Trial API
  slug: vapagent-com-trial-api
- baseURL: https://api.vapagent.com
  baseurl_source: declared
  description: The VAP API API from VAP AI, for vap api.
  name: VAP AI VAP API
  slug: vapagent-com-vap-api-api
- baseURL: https://api.vapagent.com
  baseurl_source: declared
  description: The VAP Code API from VAP AI, for vap code.
  name: VAP AI VAP Code API
  slug: vapagent-com-vap-code-api
- baseURL: https://api.vapagent.com
  baseurl_source: declared
  description: The VAP Human API from VAP AI, for vap human.
  name: VAP AI VAP Human API
  slug: vapagent-com-vap-human-api
- baseURL: https://api.vapagent.com
  baseurl_source: declared
  description: The VAP Room API from VAP AI, for vap room.
  name: VAP AI VAP Room API
  slug: vapagent-com-vap-room-api
- baseURL: https://api.vapagent.com
  baseurl_source: declared
  description: The VAP Support API from VAP AI, for vap support.
  name: VAP AI VAP Support API
  slug: vapagent-com-vap-support-api
artifact_total: 32
asyncapis:
- description: ''
  name: Vapagent Com Webhooks
  slug: vapagent-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vapagent-com/capabilities/vapagent-com-capability-edges.yml
  title: VAP AI Business Capability Map
  type: CapabilityMap
  url: capabilities/vapagent-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vapagent-com/agentic-access/vapagent-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vapagent-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/vapagent-com/rate-limits/vapagent-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vapagent-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vapagent-com/plans/vapagent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vapagent-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vapagent-com/rules/vapagent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vapagent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vapagent-com/json-ld/vapagent-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vapagent-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vapagent-com/vocabulary/vapagent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vapagent-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vapagent-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vapagent-com/asyncapi/vapagent-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vapagent-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vapagent-com/data-model/vapagent-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vapagent-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vapagent-com/conventions/vapagent-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vapagent-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vapagent-com/conventions/vapagent-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vapagent-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vapagent-com/authentication/vapagent-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vapagent-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/vapagent-com/errors/vapagent-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vapagent-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vapagent-com/conformance/vapagent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vapagent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vapagent-com/llms/vapagent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vapagent-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vapagent-com/a2a/vapagent-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vapagent-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vapagent-com/mcp/vapagent-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vapagent-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/vapagent-com/hosts/vapagent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vapagent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vapagent-com/vendors/vapagent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vapagent-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vapagent.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vapagent.com/privacy.html
- group: company
  title: ''
  type: Blog
  url: https://vapagent.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://vapagent.com/developer/
- group: auth
  href: https://artifacts.apis.io/vapagent-com/security/vapagent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vapagent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vapagent.com/
created: '2026-11-27'
description: VAP AI is an agent-native AI platform offering custom-trained AI agents for interactive experiences, media generation, and software development. It provides the AI Room for conversational creation, a Media API for image, video, and music generation, and a Coding Plan API for AI‑assisted code planning and generation. Monthly plans start at $15, targeting developers and creators seeking integrated AI capabilities across chat, media, and code workflows.
image: https://vapagent.com/assets/og-image.webp
json_schemas:
- name: CheckoutSessionRequest
  property_count: 10
  slug: vapagent-com-api-routes-vap-human-router-checkout-session-request
- name: CreateOperationRequest
  property_count: 7
  slug: vapagent-com-create-operation-request
- name: CreateTaskRequest
  property_count: 5
  slug: vapagent-com-create-task-request
- name: DepositResponse
  property_count: 15
  slug: vapagent-com-deposit-response
- name: ExecuteRequest
  property_count: 3
  slug: vapagent-com-execute-request
- name: TaskResponse
  property_count: 19
  slug: vapagent-com-task-response
jsonld:
- class_count: 55
  name: Vapagent Com Context
  property_count: 140
  slug: vapagent-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.vapagent.com.
  name: VAP AI MCP Server
  slug: vapagent-com-mcp-yml
modified: '2026-11-27'
name: VAP AI
nav: Providers
network: true
overview: 'VAP AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including A2A Protocol API, Agents API, Authentication API, and 11 more. Tagged areas include Artificial Intelligence, Platform, Media Generation, Code Generation, and Developer Tools.


  The VAP AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  VAP AI''s developer surface includes authentication, engineering blog, getting-started guide, and 23 more developer resources.'
plans:
- name: VAP AI Plans Pricing
  plan_count: 4
  slug: vapagent-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: VAP AI Rate Limits
  slug: vapagent-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: VAP AI API Rules
  rule_count: 59
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 9
  slug: vapagent-com-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.59
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VAP AI Authentication
  slug: vapagent-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VAP AI Domain Security
  slug: vapagent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: vapagent-com-create-and-monitor-task
  slug: vapagent-com-create-and-monitor-task
  url: https://artifacts.apis.io/vapagent-com/skills/vapagent-com-create-and-monitor-task.md
- name: vapagent-com-deposit-and-check-balance
  slug: vapagent-com-deposit-and-check-balance
  url: https://artifacts.apis.io/vapagent-com/skills/vapagent-com-deposit-and-check-balance.md
- name: vapagent-com-deposit-create-and-retrieve
  slug: vapagent-com-deposit-create-and-retrieve
  url: https://artifacts.apis.io/vapagent-com/skills/vapagent-com-deposit-create-and-retrieve.md
slug: vapagent-com
tags:
- Artificial Intelligence
- Platform
- Media Generation
- Code Generation
- Developer Tools
website: https://vapagent.com/
---
