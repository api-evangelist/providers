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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: mumo Agentic Access
  operation_count: 11
  slug: mumo-chat-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- baseURL: https://mumo.chat
  baseurl_source: declared
  description: Models available to the caller, wallet balance, and platform defaults.
  name: mumo Account API
  slug: mumo-chat-account-api
- baseURL: https://mumo.chat
  baseurl_source: declared
  description: Create sessions and append rounds — the write surface.
  name: mumo Deliberations API
  slug: mumo-chat-deliberations-api
- baseURL: https://mumo.chat
  baseurl_source: declared
  description: Read session state, rounds, progress, and public share links.
  name: mumo Sessions API
  slug: mumo-chat-sessions-api
- baseURL: https://mumo.chat
  baseurl_source: declared
  description: Unauthenticated service health.
  name: mumo System API
  slug: mumo-chat-system-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/mumo-chat/capabilities/mumo-chat-capability-edges.yml
  title: mumo Business Capability Map
  type: CapabilityMap
  url: capabilities/mumo-chat-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mumo-chat/agentic-access/mumo-chat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mumo-chat-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mumo-chat/plans/mumo-chat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mumo-chat-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mumo-chat/rules/mumo-chat-rules.yml
  title: ''
  type: Spectral
  url: rules/mumo-chat-rules.yml
- group: design
  href: https://artifacts.apis.io/mumo-chat/json-ld/mumo-chat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mumo-chat-context.jsonld
- group: design
  href: https://artifacts.apis.io/mumo-chat/vocabulary/mumo-chat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mumo-chat-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mumo-chat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mumo-chat/data-model/mumo-chat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mumo-chat-data-model.yml
- group: design
  href: https://artifacts.apis.io/mumo-chat/conventions/mumo-chat-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mumo-chat-conventions.yml
- group: design
  href: https://artifacts.apis.io/mumo-chat/conventions/mumo-chat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mumo-chat-conventions.yml
- group: design
  href: https://artifacts.apis.io/mumo-chat/errors/mumo-chat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mumo-chat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mumo-chat/conformance/mumo-chat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mumo-chat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mumo-chat/llms/mumo-chat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mumo-chat-llms.txt
- group: agent
  href: https://artifacts.apis.io/mumo-chat/mcp/mumo-chat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mumo-chat-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mumo-chat/well-known/mumo-chat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mumo-chat-well-known.yml
- group: other
  href: https://artifacts.apis.io/mumo-chat/hosts/mumo-chat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mumo-chat-hosts.yml
- group: other
  href: https://artifacts.apis.io/mumo-chat/vendors/mumo-chat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mumo-chat-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mumo.chat/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mumo.chat/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mumo.chat/pricing
- group: start
  title: ''
  type: Login
  url: https://mumo.chat/login
- group: docs
  title: ''
  type: Documentation
  url: https://mumo.chat/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://mumo.chat/docs/api
- group: auth
  href: https://artifacts.apis.io/mumo-chat/authentication/mumo-chat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mumo-chat-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mumo-chat/security/mumo-chat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mumo-chat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mumo.chat/
created: '2026-11-18'
description: mumo convenes AI models from different labs to answer, challenge, and build on each other's claims — with the disagreement kept on the record. It provides a chat interface where users can query top AI models, see multiple answers, and view where models agree or split, ensuring transparency and second opinions. The platform is free to use and aims to foster collaborative AI decision‑making.
image: https://mumo.chat/opengraph-image-1c1a04?23bc2cb41307277c
json_schemas:
- name: Ack
  property_count: 10
  slug: mumo-chat-ack
- name: CreateDeliberationRequest
  property_count: 12
  slug: mumo-chat-create-deliberation-request
- name: CreditWallet
  property_count: 4
  slug: mumo-chat-credit-wallet
- name: Model
  property_count: 12
  slug: mumo-chat-model
- name: ReplayAck
  property_count: 7
  slug: mumo-chat-replay-ack
- name: Session
  property_count: 23
  slug: mumo-chat-session
jsonld:
- class_count: 37
  name: Mumo Chat Context
  property_count: 141
  slug: mumo-chat-context
layout: provider
mcp_servers:
- description: Remote MCP server at mumo.chat.
  name: mumo MCP Server
  slug: mumo-chat-mcp-yml
modified: '2026-11-18'
name: mumo
nav: Providers
network: true
overview: 'mumo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Deliberations API, Sessions API, and 1 more. Tagged areas include Artificial Intelligence, Chatbots, Multi-Model, Collaboration, and OpenAI.


  The mumo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mumo''s developer surface includes pricing, documentation, API reference, authentication, and 22 more developer resources.'
plans:
- name: mumo Plans Pricing
  plan_count: 2
  slug: mumo-chat-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: mumo API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: mumo-chat-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.33
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 76.3
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.3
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: mumo Authentication
  slug: mumo-chat-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: mumo Domain Security
  slug: mumo-chat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: mumo-chat-create-deliberation-append-round
  slug: mumo-chat-create-deliberation-append-round
  url: https://artifacts.apis.io/mumo-chat/skills/mumo-chat-create-deliberation-append-round.md
- name: mumo-chat-manage-sessions
  slug: mumo-chat-manage-sessions
  url: https://artifacts.apis.io/mumo-chat/skills/mumo-chat-manage-sessions.md
slug: mumo-chat
tags:
- Artificial Intelligence
- Chatbots
- Multi-Model
- Collaboration
- OpenAI
website: https://mumo.chat/
---
