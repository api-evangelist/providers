---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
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
    operation_distinctiveness: distinct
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
  score: 42.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Fullmakt API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Fullmakt API
  slug: fullmakt-ai-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/fullmakt-ai/capabilities/fullmakt-ai-capability-edges.yml
  title: Fullmakt Business Capability Map
  type: CapabilityMap
  url: capabilities/fullmakt-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/fullmakt-ai/rules/fullmakt-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fullmakt-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fullmakt-ai/json-ld/fullmakt-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fullmakt-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/fullmakt-ai/vocabulary/fullmakt-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fullmakt-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fullmakt-ai/data-model/fullmakt-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fullmakt-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/fullmakt-ai/conformance/fullmakt-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fullmakt-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fullmakt-ai/llms/fullmakt-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fullmakt-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/fullmakt-ai/a2a/fullmakt-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fullmakt-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fullmakt-ai/mcp/fullmakt-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fullmakt-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fullmakt-ai/well-known/fullmakt-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fullmakt-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fullmakt-ai/hosts/fullmakt-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fullmakt-ai-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://fullmakt.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fullmakt.ai/privacy
- group: auth
  href: https://artifacts.apis.io/fullmakt-ai/security/fullmakt-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fullmakt-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fullmakt.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://fullmakt.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://fullmakt.ai/docs/agents
- group: company
  title: ''
  type: Blog
  url: https://fullmakt.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fullmakt.ai/#pricing
coverage:
  checked: '2026-11-09'
  detail: OpenAPI endpoint returned HTML instead of a machine‑readable spec
  evidence:
  - status: 200
    url: https://api.fullmakt.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Fullmakt is a credential broker for AI agents, issuing scoped, short‑lived credentials, verifying agent access, and providing a tamper‑proof audit of every call. It enables developers to give AI agents controlled API access without exposing long‑lived secrets, supporting OAuth 2.1, OIDC, and MCP integrations, with pay‑as‑you‑go pricing and transparent usage reporting.
image: https://fullmakt.ai/favicon.svg
json_schemas:
- name: PostA2ARequest
  property_count: 4
  slug: fullmakt-ai-post-a2-arequest
- name: PostMcpOauthTokenRequest
  property_count: 4
  slug: fullmakt-ai-post-mcp-oauth-token-request
jsonld:
- class_count: 2
  name: Fullmakt Ai Context
  property_count: 8
  slug: fullmakt-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at fullmakt.ai requiring OAuth.
  name: Fullmakt MCP Server
  slug: fullmakt-ai-mcp-yml
modified: '2026-11-08'
name: Fullmakt
nav: Providers
network: true
overview: 'Fullmakt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Credential Broker, API Management, and Software-as-a-Service.


  The Fullmakt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fullmakt''s developer surface includes signup flow, documentation, API reference, engineering blog, pricing, and 14 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Fullmakt API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: fullmakt-ai-rules
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 15.1
      score: 14.2
      weight: 0.15
    base: 21.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.99
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fullmakt-ai/fullmakt-ai-2026-12-08T211011.png
security:
- kind: domain-security
  name: Fullmakt Domain Security
  slug: fullmakt-ai-domain-security
  summary_line: DNSSEC · DMARC
slug: fullmakt-ai
tags:
- Artificial Intelligence
- Security
- Credential Broker
- API Management
- Software-as-a-Service
website: https://fullmakt.ai/
---
