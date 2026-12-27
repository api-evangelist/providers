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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 1
  name: Korely Agentic Access
  operation_count: 123
  slug: korely-ai-agentic-access
  summary_line: 123 operations · 63 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: The account API from Korely — 2 operation(s) for account.
  name: Korely Account API
  slug: korely-ai-account-api
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: 'The administration API: projects, keys, webhooks, the requests and the usage of the account, its audit trail and its model settings. The dashboard calls it with its session, and a program with a key i'
  name: Korely Admin API
  slug: korely-ai-admin-api
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: The Agents API from Korely — 2 operation(s) for agents.
  name: Korely Agents API
  slug: korely-ai-agents-api
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: The Audit API from Korely — 1 operation(s) for audit.
  name: Korely Audit API
  slug: korely-ai-audit-api
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: The Batch API from Korely — 2 operation(s) for batch.
  name: Korely Batch API
  slug: korely-ai-batch-api
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: The Context API from Korely — 1 operation(s) for context.
  name: Korely Context API
  slug: korely-ai-context-api
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: The Events API from Korely — 1 operation(s) for events.
  name: Korely Events API
  slug: korely-ai-events-api
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: The Facts API from Korely — 3 operation(s) for facts.
  name: Korely Facts API
  slug: korely-ai-facts-api
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: The hosted API from Korely — 14 operation(s) for hosted.
  name: Korely Hosted API
  slug: korely-ai-hosted-api
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: The Memories API from Korely — 4 operation(s) for memories.
  name: Korely Memories API
  slug: korely-ai-memories-api
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: The oauth API from Korely — 3 operation(s) for oauth.
  name: Korely OAuth API
  slug: korely-ai-oauth-api
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: The ops API from Korely — 1 operation(s) for ops.
  name: Korely Ops API
  slug: korely-ai-ops-api
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: The Ping API from Korely — 1 operation(s) for ping.
  name: Korely Ping API
  slug: korely-ai-ping-api
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: The Profile API from Korely — 1 operation(s) for profile.
  name: Korely Profile API
  slug: korely-ai-profile-api
- baseURL: https://api.korely.ai
  baseurl_source: declared
  description: The Users API from Korely — 3 operation(s) for users.
  name: Korely Users API
  slug: korely-ai-users-api
artifact_total: 34
asyncapis:
- description: ''
  name: Korely Ai Webhooks
  slug: korely-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/korely-ai/capabilities/korely-ai-capability-edges.yml
  title: Korely Business Capability Map
  type: CapabilityMap
  url: capabilities/korely-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/korely-ai/agentic-access/korely-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/korely-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/korely-ai/plans/korely-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/korely-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/korely-ai/rules/korely-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/korely-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/korely-ai/json-ld/korely-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/korely-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/korely-ai/vocabulary/korely-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/korely-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/korely-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/korely-ai/asyncapi/korely-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/korely-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/korely-ai/data-model/korely-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/korely-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/korely-ai/cli/korely-ai-cli.yml
  title: ''
  type: CLI
  url: cli/korely-ai-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://korely.ai/legal/privacy-policy.html
- group: design
  href: https://artifacts.apis.io/korely-ai/errors/korely-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/korely-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/korely-ai/conformance/korely-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/korely-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/korely-ai/llms/korely-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/korely-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/korely-ai/mcp/korely-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/korely-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/korely-ai/well-known/korely-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/korely-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/korely-ai/well-known/korely-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/korely-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/korely-ai/hosts/korely-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/korely-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/korely-ai/vendors/korely-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/korely-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/korely-ai/packages/korely-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/korely-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/korely-ai/packages/korely-ai-packages.yml
  title: ''
  type: Packages
  url: packages/korely-ai-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.korely.ai</code
- group: auth
  href: https://artifacts.apis.io/korely-ai/authentication/korely-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/korely-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/korely-ai/security/korely-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/korely-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/korely-ai/security/korely-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/korely-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://korely.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://korely.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://korely.ai/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://korely.ai/docs/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://korely.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://korely.ai/blog/
- group: operate
  title: ''
  type: Changelog
  url: https://korely.ai/changelog/
- group: operate
  title: ''
  type: Support
  url: https://korely.ai/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://korely.ai/legal/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://korely.ai/legal/privacy-policy.html
created: '2026-11-14'
description: Korely provides a cloud API that stores bi‑temporal facts for AI agents, allowing memory that knows what is still true and resolves contradictions over time. Agents can add, update, and query facts, with support for as‑of queries, SDKs in Python and Node.js, a CLI, and REST endpoints. The service runs in Helsinki with EU‑compliant data handling and integrates with LangGraph, Vercel AI SDK, and n8n.
image: https://korely.ai/images/og-image-agents.png
json_schemas:
- name: AddBody
  property_count: 7
  slug: korely-ai-add-body
- name: ContextResponse
  property_count: 10
  slug: korely-ai-context-response
- name: FactBody
  property_count: 11
  slug: korely-ai-fact-body
- name: InitResult
  property_count: 10
  slug: korely-ai-init-result
- name: MemoryWithFacts
  property_count: 12
  slug: korely-ai-memory-with-facts
- name: SearchBody
  property_count: 10
  slug: korely-ai-search-body
jsonld:
- class_count: 75
  name: Korely Ai Context
  property_count: 168
  slug: korely-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.korely.ai requiring an API key.
  name: Korely MCP Server
  slug: korely-ai-mcp-yml
modified: '2026-11-14'
name: Korely
nav: Providers
network: true
overview: 'Korely publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Admin API, Agents API, and 12 more. Tagged areas include Artificial Intelligence, Memory, Bi-temporal, and Agents.


  The Korely catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Korely''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 28 more developer resources.'
plans:
- name: Korely Plans Pricing
  plan_count: 4
  slug: korely-ai-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Korely API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 7
    warn: 8
  slug: korely-ai-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 55.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.43
  coverage:
    artifact_dirs: 29
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 69.2
    discoverability: 76.7
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 73.3
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/korely-ai/korely-ai-2026-12-08T223353.png
security:
- kind: authentication
  name: Korely Authentication
  slug: korely-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Korely Domain Security
  slug: korely-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Korely Vulnerability Disclosure
  slug: korely-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: korely-ai-account-create-and-delete
  slug: korely-ai-account-create-and-delete
  url: https://artifacts.apis.io/korely-ai/skills/korely-ai-account-create-and-delete.md
- name: korely-ai-add-and-list-memories
  slug: korely-ai-add-and-list-memories
  url: https://artifacts.apis.io/korely-ai/skills/korely-ai-add-and-list-memories.md
- name: korely-ai-admin-create-project
  slug: korely-ai-admin-create-project
  url: https://artifacts.apis.io/korely-ai/skills/korely-ai-admin-create-project.md
- name: korely-ai-hosted-signin-flow
  slug: korely-ai-hosted-signin-flow
  url: https://artifacts.apis.io/korely-ai/skills/korely-ai-hosted-signin-flow.md
slug: korely-ai
tags:
- Artificial Intelligence
- Memory
- Bi-temporal
- Agents
website: https://korely.ai/
---
