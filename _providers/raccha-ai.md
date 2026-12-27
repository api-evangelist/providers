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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 1
  name: Raccha AI Agentic Access
  operation_count: 71
  slug: raccha-ai-agentic-access
  summary_line: 71 operations · 48 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: Scoped, revocable credentials issued against a role.
  name: Raccha AI Access Keys API
  slug: raccha-ai-access-keys-api
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: Passwordless (magic-link) authentication and session bootstrap.
  name: Raccha AI Auth API
  slug: raccha-ai-auth-api
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: Per-account, namespace-scoped key/value storage.
  name: Raccha AI Kv API
  slug: raccha-ai-kv-api
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: OAuth 2.1 authorization-code + PKCE endpoints for browser-based sign-in.
  name: Raccha AI OAuth API
  slug: raccha-ai-oauth-api
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: The other API from Raccha AI — 11 operation(s) for other.
  name: Raccha AI Other API
  slug: raccha-ai-other-api
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: Per-account, namespace-scoped FIFO queues.
  name: Raccha AI Queue API
  slug: raccha-ai-queue-api
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: OAuth 2.0 Dynamic Client Registration (RFC 7591) — register an MCP/CLI client before starting a device-code sign-in.
  name: Raccha AI Register API
  slug: raccha-ai-register-api
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: Named, reusable permission groupings for access keys.
  name: Raccha AI Roles API
  slug: raccha-ai-roles-api
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: Long-lived outbound Server-Sent-Events stream registration — for subscribers with no stable inbound address (webhook_targets' sibling primitive).
  name: Raccha AI Sse Hooks API
  slug: raccha-ai-sse-hooks-api
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: Account-level usage stats.
  name: Raccha AI Stats API
  slug: raccha-ai-stats-api
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: Telegram bot pairing and inbound webhook.
  name: Raccha AI Telegram API
  slug: raccha-ai-telegram-api
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: Stateless utility tools — no auth, no owner_key required.
  name: Raccha AI Tools API
  slug: raccha-ai-tools-api
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: Per-account, namespace-scoped append-only event topics.
  name: Raccha AI Topic API
  slug: raccha-ai-topic-api
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: Public inbound webhooks — URL path selects the destination queue.
  name: Raccha AI Webhook API
  slug: raccha-ai-webhook-api
- baseURL: https://raccha.ai
  baseurl_source: declared
  description: The webhook-targets API from Raccha AI — 2 operation(s) for webhook-targets.
  name: Raccha AI Webhook Targets API
  slug: raccha-ai-webhook-targets-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/raccha-ai/capabilities/raccha-ai-capability-edges.yml
  title: Raccha AI Business Capability Map
  type: CapabilityMap
  url: capabilities/raccha-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/raccha-ai/agentic-access/raccha-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/raccha-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/raccha-ai/rules/raccha-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/raccha-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/raccha-ai/json-ld/raccha-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/raccha-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/raccha-ai/vocabulary/raccha-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/raccha-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/raccha-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/raccha-ai/data-model/raccha-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/raccha-ai-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://raccha.ai/legal.html
- group: design
  href: https://artifacts.apis.io/raccha-ai/errors/raccha-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/raccha-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/raccha-ai/conformance/raccha-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/raccha-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/raccha-ai/llms/raccha-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raccha-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/raccha-ai/well-known/raccha-ai-ws-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/raccha-ai-ws-security.txt
- group: auth
  href: https://artifacts.apis.io/raccha-ai/well-known/raccha-ai-webservices-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/raccha-ai-webservices-security.txt
- group: auth
  href: https://artifacts.apis.io/raccha-ai/well-known/raccha-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/raccha-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/raccha-ai/well-known/raccha-ai-devportal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/raccha-ai-devportal-security.txt
- group: auth
  href: https://artifacts.apis.io/raccha-ai/well-known/raccha-ai-apidocs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/raccha-ai-apidocs-security.txt
- group: auth
  href: https://artifacts.apis.io/raccha-ai/well-known/raccha-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/raccha-ai-api-security.txt
- group: auth
  href: https://artifacts.apis.io/raccha-ai/well-known/raccha-ai-api-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/raccha-ai-api-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/raccha-ai/well-known/raccha-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raccha-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/raccha-ai/hosts/raccha-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raccha-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/raccha-ai/vendors/raccha-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/raccha-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/raccha-ai/security/raccha-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/raccha-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/raccha-ai/security/raccha-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raccha-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://raccha.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://raccha.ai/connect.html
- group: docs
  title: ''
  type: APIReference
  url: https://raccha.ai/connect.html
- group: start
  title: ''
  type: GettingStarted
  url: https://raccha.ai/connect.html
- group: operate
  title: ''
  type: StatusPage
  url: https://raccha.ai/status.html
created: '2026-11-22'
description: Raccha AI provides MCP-native infrastructure enabling agents to create controlled chaos. It offers storage, messaging, identity, and runtime tools, with a single specification supporting HTTP, MCP, CLI, and generated SDKs. Early access is free, focusing on proof of concept and usage-based pricing.
image: https://raccha.ai/og-image.svg
json_schemas:
- name: CreateOrgBody
  property_count: 1
  slug: raccha-ai-create-org-body
- name: DeviceApproveBody
  property_count: 5
  slug: raccha-ai-device-approve-body
- name: RegisterBody
  property_count: 2
  slug: raccha-ai-register-body
- name: RegisterResp2
  property_count: 6
  slug: raccha-ai-register-resp2
- name: StatsResp
  property_count: 12
  slug: raccha-ai-stats-resp
- name: SystemOverviewResp
  property_count: 8
  slug: raccha-ai-system-overview-resp
jsonld:
- class_count: 107
  name: Raccha Ai Context
  property_count: 137
  slug: raccha-ai-context
layout: provider
modified: '2026-11-22'
name: Raccha AI
nav: Providers
network: true
overview: 'Raccha AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Access Keys API, Auth API, Kv API, and 12 more. Tagged areas include Artificial Intelligence, Infrastructure, MCP, Agents, and chaos.


  The Raccha AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Raccha AI''s developer surface includes documentation, API reference, getting-started guide, and 25 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Raccha AI API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 3
  slug: raccha-ai-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.85
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 62.9
    developer_ergonomics: 34.2
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Raccha AI Domain Security
  slug: raccha-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Raccha AI Vulnerability Disclosure
  slug: raccha-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: kv-store
  slug: raccha-ai-kv
  url: https://artifacts.apis.io/raccha-ai/skills/raccha-ai-kv.md
slug: raccha-ai
tags:
- Artificial Intelligence
- Infrastructure
- MCP
- Agents
- chaos
website: https://raccha.ai/
---
