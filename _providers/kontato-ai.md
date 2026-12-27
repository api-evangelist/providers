---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Kontato agents to send WhatsApp messages, manage schedules, and retrieve status. Documented at https://kontato.ai/docs/agent/api-reference.md. No machine‑readable OpenAPI/AsyncAPI/GraphQL spec
  name: Kontato Agent API
  slug: agent
- baseURL: https://api.kontato.ai
  baseurl_source: declared
  description: 'Kontato API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: Kontato API
  slug: kontato-ai-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/kontato-ai/capabilities/kontato-ai-capability-edges.yml
  title: Kontato Business Capability Map
  type: CapabilityMap
  url: capabilities/kontato-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/kontato-ai/rules/kontato-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/kontato-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/kontato-ai/json-ld/kontato-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kontato-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/kontato-ai/vocabulary/kontato-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kontato-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kontato-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kontato-ai/data-model/kontato-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kontato-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kontato-ai/authentication/kontato-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kontato-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/kontato-ai/conformance/kontato-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kontato-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kontato-ai/llms/kontato-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kontato-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/kontato-ai/a2a/kontato-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kontato-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kontato-ai/mcp/kontato-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kontato-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kontato-ai/well-known/kontato-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kontato-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kontato-ai/hosts/kontato-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kontato-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/kontato-ai/security/kontato-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kontato-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kontato.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://kontato.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://kontato.ai/.well-known/agent-card.json
- group: start
  title: ''
  type: GettingStarted
  url: https://kontato.ai/signup/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kontato.ai/privacy
coverage:
  checked: '2026-11-14'
  detail: Documentation pages provide API details but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://kontato.ai/docs/agent/api-reference.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kontato provides a communication bridge that lets AI agents send messages to users via WhatsApp without using personal numbers. It offers a programmable MCP endpoint for agents to create accounts, schedule daily briefs, and deliver market updates, productivity summaries, or lead lists directly to a user’s phone. Plans include a free tier with up to 30 messages per month and a Pro tier with higher volume and custom branding, targeting developers building autonomous AI agents.
image: https://kontato.ai/img/agentic.png
json_schemas:
- name: GetV1MessagesResponse
  property_count: 2
  slug: kontato-ai-get-v1-messages-response
- name: GetV1StatusResponse
  property_count: 6
  slug: kontato-ai-get-v1-status-response
- name: PostV1AccountsResponse
  property_count: 7
  slug: kontato-ai-post-v1-accounts-response
- name: PostV1MessagesSendImageRequest
  property_count: 3
  slug: kontato-ai-post-v1-messages-send-image-request
- name: PostV1SchedulesRequest
  property_count: 3
  slug: kontato-ai-post-v1-schedules-request
- name: PostV1SignupResponse
  property_count: 7
  slug: kontato-ai-post-v1-signup-response
jsonld:
- class_count: 21
  name: Kontato Ai Context
  property_count: 27
  slug: kontato-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.kontato.ai.
  name: Kontato MCP Server
  slug: kontato-ai-mcp-yml
modified: '2026-11-13'
name: Kontato
nav: Providers
network: true
overview: 'Kontato is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Communications, WhatsApp, and Automation.


  The Kontato catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kontato''s developer surface includes authentication, documentation, API reference, getting-started guide, and 15 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Kontato API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: kontato-ai-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    base: 27.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.23
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 45.8
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kontato-ai/kontato-ai-2026-12-08T223322.png
security:
- kind: authentication
  name: Kontato Authentication
  slug: kontato-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kontato Domain Security
  slug: kontato-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kontato-ai
tags:
- Company
- Artificial Intelligence
- Communications
- WhatsApp
- Automation
website: https://kontato.ai/
---
