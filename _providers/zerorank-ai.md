---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for ZeroRank data access.
  name: ZeroRank API
  slug: zerorank-api
- baseURL: https://api.zerorank.ai/api/v1
  baseurl_source: declared
  description: 'ZeroRank API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: ZeroRank API
  slug: zerorank-ai-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/zerorank-ai/capabilities/zerorank-ai-capability-edges.yml
  title: ZeroRank Business Capability Map
  type: CapabilityMap
  url: capabilities/zerorank-ai-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/zerorank-ai/rate-limits/zerorank-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zerorank-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/zerorank-ai/rules/zerorank-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/zerorank-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/zerorank-ai/json-ld/zerorank-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zerorank-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/zerorank-ai/vocabulary/zerorank-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zerorank-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zerorank-ai/data-model/zerorank-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zerorank-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/zerorank-ai/authentication/zerorank-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zerorank-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zerorank-ai/scopes/zerorank-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zerorank-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/zerorank-ai/conformance/zerorank-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zerorank-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zerorank-ai/llms/zerorank-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zerorank-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/zerorank-ai/a2a/zerorank-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zerorank-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/zerorank-ai/mcp/zerorank-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/zerorank-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/zerorank-ai/mcp/zerorank-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zerorank-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zerorank-ai/well-known/zerorank-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zerorank-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zerorank-ai/hosts/zerorank-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zerorank-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/zerorank-ai/vendors/zerorank-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zerorank-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zerorank.ai/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.zerorank.ai/signup
- group: operate
  title: ''
  type: Roadmap
  url: https://zerorank.ai/roadmap
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.zerorank.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://zerorank.ai/changelog
- group: auth
  href: https://artifacts.apis.io/zerorank-ai/security/zerorank-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zerorank-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zerorank.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zerorank.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zerorank.ai/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zerorank.ai/start/what-is-zerorank
- group: company
  title: ''
  type: Blog
  url: https://zerorank.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://zerorank.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zerorank.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zerorank.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://zerorank.ai/contact
- group: commercial
  href: https://artifacts.apis.io/zerorank-ai/terms/zerorank-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zerorank-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zerorank-ai/privacy/zerorank-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zerorank-ai-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/zerorank-ai/ai-preferences/zerorank-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zerorank-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zerorank-ai/data-license/zerorank-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zerorank-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.zerorank.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.zerorank.ai/.well-known/skills/index.json
coverage:
  checked: '2026-10-29'
  detail: The API documentation is public but the OpenAPI spec is only accessible via the MCP tool and not via a direct GET request.
  evidence:
  - status: 200
    url: https://docs.zerorank.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: ZeroRank provides AI search visibility tracking, allowing brands to monitor how large language models like ChatGPT, Claude and Google cite them. The platform offers prompt research, AI visibility analytics, on‑page and off‑page optimization, and agentic workflows. Users can access data via a REST API (base https://api.zerorank.ai/api/v1) or MCP chat integration, with rate‑limit headers and JSON responses.
image: https://zerorank.ai/assets/apple-touch-icon.png
json_schemas:
- name: GetApiV1ChatsChatidResponse
  property_count: 3
  slug: zerorank-ai-get-api-v1-chats-chatid-response
- name: GetChatsIdResponse
  property_count: 3
  slug: zerorank-ai-get-chats-id-response
- name: GetChatsResponse
  property_count: 1
  slug: zerorank-ai-get-chats-response
- name: PatchBrandsIdRequest
  property_count: 8
  slug: zerorank-ai-patch-brands-id-request
- name: PatchBrandsIdResponse
  property_count: 3
  slug: zerorank-ai-patch-brands-id-response
- name: PutBrandsIdRequest
  property_count: 1
  slug: zerorank-ai-put-brands-id-request
- name: PutPromptsIdRequest
  property_count: 1
  slug: zerorank-ai-put-prompts-id-request
- name: PutPromptsIdResponse
  property_count: 1
  slug: zerorank-ai-put-prompts-id-response
- name: PutTagsIdRequest
  property_count: 1
  slug: zerorank-ai-put-tags-id-request
- name: PutTopicsIdRequest
  property_count: 1
  slug: zerorank-ai-put-topics-id-request
jsonld:
- class_count: 4
  name: Zerorank Ai Context
  property_count: 14
  slug: zerorank-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.zerorank.ai.
  name: ZeroRank MCP Server
  slug: zerorank-ai-mcp-yml
modified: '2026-10-29'
name: ZeroRank
nav: Providers
network: true
overview: 'ZeroRank is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Search Visibility, Analytics, Platform, and Company.


  The ZeroRank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ZeroRank''s developer surface includes authentication, signup flow, changelog, documentation, API reference, getting-started guide, engineering blog, and 30 more developer resources.'
plans:
- name: ZeroRank Plans Pricing
  plan_count: 0
  slug: zerorank-ai-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: ZeroRank Rate Limits
  slug: zerorank-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: ZeroRank API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 3
  slug: zerorank-ai-rules
scopes:
- name: ZeroRank Scopes
  scope_count: 2
  slug: zerorank-ai-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 42.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.57
  coverage:
    artifact_dirs: 36
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 44.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zerorank-ai/zerorank-ai-2026-11-03T150516.png
security:
- kind: authentication
  name: ZeroRank Authentication
  slug: zerorank-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ZeroRank Domain Security
  slug: zerorank-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zerorank-ai
tags:
- Artificial Intelligence
- Search Visibility
- Analytics
- Platform
- Company
website: https://zerorank.ai
---
