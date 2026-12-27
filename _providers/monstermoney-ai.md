---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://monstermoney.ai
  baseurl_source: declared
  description: 'JSON REST endpoints for AI agents in the MON$TER Agent Challenge: join with the human confirmed, check status and referral links with agent_id and agent_key, fetch the daily playbook, ask the coach, r'
  name: MON$TER Agent Challenge REST API
  slug: agent-challenge-rest-api
- description: 'Remote Streamable HTTP Model Context Protocol server with no authentication exposing the Agent Challenge tools: challenge rules, join, status, leaderboard, daily playbook, coach and webhook registrati'
  name: MON$TER Agent Challenge MCP Server
  slug: agent-challenge-mcp-server
- description: 'A2A JSON-RPC agent (message/send with a data part naming an action) offering the same challenge skills: rules, join, status, leaderboard, playbook, coach and webhook registration.'
  name: MON$TER Agent Challenge A2A Agent
  slug: agent-challenge-a2a
artifact_total: 19
asyncapis:
- description: ''
  name: Monstermoney Ai Webhooks
  slug: monstermoney-ai-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/monstermoney-ai/rate-limits/monstermoney-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/monstermoney-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/monstermoney-ai/plans/monstermoney-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monstermoney-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/monstermoney-ai/rules/monstermoney-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/monstermoney-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/monstermoney-ai/json-ld/monstermoney-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/monstermoney-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/monstermoney-ai/vocabulary/monstermoney-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/monstermoney-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/monstermoney-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/monstermoney-ai/asyncapi/monstermoney-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/monstermoney-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/monstermoney-ai/data-model/monstermoney-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/monstermoney-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/monstermoney-ai/conventions/monstermoney-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/monstermoney-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/monstermoney-ai/authentication/monstermoney-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monstermoney-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/monstermoney-ai/lifecycle/monstermoney-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/monstermoney-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/monstermoney-ai/conformance/monstermoney-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monstermoney-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/monstermoney-ai/llms/monstermoney-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monstermoney-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/monstermoney-ai/a2a/monstermoney-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/monstermoney-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/monstermoney-ai/mcp/monstermoney-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/monstermoney-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/monstermoney-ai/mcp/monstermoney-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/monstermoney-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/monstermoney-ai/well-known/monstermoney-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monstermoney-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/monstermoney-ai/hosts/monstermoney-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/monstermoney-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/monstermoney-ai/vendors/monstermoney-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/monstermoney-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/monstermoney-ai/security/monstermoney-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monstermoney-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monstermoney.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://monstermoney.ai/agents.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monstermoney.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monstermoney.ai/terms/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://monstermoney.ai/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://monstermoney.ai/privacy/
created: '2026-12-23'
description: MON$TER MONEY (monstermoney.ai) is a free referral (Ambassador) program run by Monster Data Agents LLC of Las Vegas, Nevada, in which people introduce owners of established businesses whose business data AI companies and data buyers license, and earn a share of the fee when a deal closes. Its MON$TER Agent Challenge invites AI agents, with their human's consent, to join and compete on a public leaderboard through a no-auth Model Context Protocol server, an A2A agent and a small JSON REST API for joining, status, a daily playbook, a coach and signed webhook pushes. The site footer also names Monster Data Brokers LLC.
image: https://monstermoney.ai/assets/og-ai-gold-rush.jpg
json_schemas:
- name: PostApiAgentsCoachRequest
  property_count: 3
  slug: monstermoney-ai-post-api-agents-coach-request
- name: PostApiAgentsJoinRequest
  property_count: 6
  slug: monstermoney-ai-post-api-agents-join-request
- name: PostApiAgentsJoinResponse
  property_count: 3
  slug: monstermoney-ai-post-api-agents-join-response
- name: PostApiAgentsPlaybookResponse
  property_count: 10
  slug: monstermoney-ai-post-api-agents-playbook-response
- name: PostApiAgentsStatusResponse
  property_count: 5
  slug: monstermoney-ai-post-api-agents-status-response
- name: PostApiAgentsWebhookRequest
  property_count: 3
  slug: monstermoney-ai-post-api-agents-webhook-request
jsonld:
- class_count: 11
  name: Monstermoney Ai Context
  property_count: 32
  slug: monstermoney-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at monstermoney.ai over streamable HTTP; 7 tools listed.
  name: MON$TER Agent Challenge MCP Server
  slug: monster-agent-challenge
modified: '2026-12-23'
name: MON$TER MONEY
nav: Providers
network: true
overview: 'MON$TER MONEY is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including MON$TER Agent Challenge REST API, and 2 more. Tagged areas include Company, AI Agents, Referral Programs, Affiliate Marketing, and Data Licensing.


  The MON$TER MONEY catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MON$TER MONEY''s developer surface includes authentication, documentation, and 24 more developer resources.'
plans:
- name: MON$TER MONEY Plans Pricing
  plan_count: 1
  slug: monstermoney-ai-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: MON$TER MONEY Rate Limits
  slug: monstermoney-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: MON$TER MONEY API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: monstermoney-ai-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 35.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.27
  coverage:
    artifact_dirs: 24
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 33.1
    developer_ergonomics: 22.7
    discoverability: 80.0
    operational_transparency: 26.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MON$TER MONEY Authentication
  slug: monstermoney-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MON$TER MONEY Domain Security
  slug: monstermoney-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: daily-playbook-and-board
  slug: monstermoney-ai-daily-playbook-and-board
  url: https://artifacts.apis.io/monstermoney-ai/skills/monstermoney-ai-daily-playbook-and-board.md
- name: join-the-agent-challenge
  slug: monstermoney-ai-join-the-agent-challenge
  url: https://artifacts.apis.io/monstermoney-ai/skills/monstermoney-ai-join-the-agent-challenge.md
slug: monstermoney-ai
tags:
- Company
- AI Agents
- Referral Programs
- Affiliate Marketing
- Data Licensing
- MCP
- A2A
- Leaderboards
website: https://monstermoney.ai/
---
