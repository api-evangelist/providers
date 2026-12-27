---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: 桃源 Agentic Access
  operation_count: 20
  slug: musicsforyou-com-agentic-access
  summary_line: 20 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.musicsforyou.com
  baseurl_source: declared
  description: 额度与用量 / Credits and usage
  name: 桃源 Account API
  slug: musicsforyou-com-account-api
- baseURL: https://api.musicsforyou.com
  baseurl_source: declared
  description: 额度购买 / Buying credits
  name: 桃源 Billing API
  slug: musicsforyou-com-billing-api
- baseURL: https://api.musicsforyou.com
  baseurl_source: declared
  description: 目录 / Presets and capabilities
  name: 桃源 Catalog API
  slug: musicsforyou-com-catalog-api
- baseURL: https://api.musicsforyou.com
  baseurl_source: declared
  description: 编译与修改（免费）/ Compile and revise (free)
  name: 桃源 Compose API
  slug: musicsforyou-com-compose-api
- baseURL: https://api.musicsforyou.com
  baseurl_source: declared
  description: 局部替换与分轨 / Replace a section, stems
  name: 桃源 Edit API
  slug: musicsforyou-com-edit-api
- baseURL: https://api.musicsforyou.com
  baseurl_source: declared
  description: 生成与查询 / Generate and poll
  name: 桃源 Generate API
  slug: musicsforyou-com-generate-api
- baseURL: https://api.musicsforyou.com
  baseurl_source: declared
  description: API Key 管理（仅网站登录）/ Key management (website session only)
  name: 桃源 Keys API
  slug: musicsforyou-com-keys-api
- baseURL: https://api.musicsforyou.com
  baseurl_source: declared
  description: 作品 / Tracks
  name: 桃源 Library API
  slug: musicsforyou-com-library-api
artifact_total: 25
asyncapis:
- description: ''
  name: Musicsforyou Com Webhooks
  slug: musicsforyou-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/musicsforyou-com/capabilities/musicsforyou-com-capability-edges.yml
  title: 桃源 Business Capability Map
  type: CapabilityMap
  url: capabilities/musicsforyou-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/musicsforyou-com/agentic-access/musicsforyou-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/musicsforyou-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/musicsforyou-com/plans/musicsforyou-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/musicsforyou-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/musicsforyou-com/rules/musicsforyou-com-rules.yml
  title: ''
  type: Spectral
  url: rules/musicsforyou-com-rules.yml
- group: design
  href: https://artifacts.apis.io/musicsforyou-com/json-ld/musicsforyou-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/musicsforyou-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/musicsforyou-com/vocabulary/musicsforyou-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/musicsforyou-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/musicsforyou-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/musicsforyou-com/asyncapi/musicsforyou-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/musicsforyou-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/musicsforyou-com/data-model/musicsforyou-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/musicsforyou-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/musicsforyou-com/conventions/musicsforyou-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/musicsforyou-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/musicsforyou-com/conventions/musicsforyou-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/musicsforyou-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/musicsforyou-com/errors/musicsforyou-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/musicsforyou-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/musicsforyou-com/conformance/musicsforyou-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/musicsforyou-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/musicsforyou-com/llms/musicsforyou-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/musicsforyou-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/musicsforyou-com/mcp/musicsforyou-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/musicsforyou-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/musicsforyou-com/well-known/musicsforyou-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/musicsforyou-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/musicsforyou-com/hosts/musicsforyou-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/musicsforyou-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/musicsforyou-com/vendors/musicsforyou-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/musicsforyou-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/musicsforyou-com/scopes/musicsforyou-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/musicsforyou-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/musicsforyou-com/authentication/musicsforyou-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/musicsforyou-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/musicsforyou-com/security/musicsforyou-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/musicsforyou-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.musicsforyou.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.musicsforyou.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.musicsforyou.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api.musicsforyou.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.musicsforyou.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.musicsforyou.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.musicsforyou.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.musicsforyou.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.musicsforyou.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.musicsforyou.com/pricing
created: '2026-11-18'
description: 桃源 (Music for You) is an AI-powered music generation platform that creates personalized songs from a single sentence description. Users can input who the song is for, the occasion, and desired style, and the service generates lyrics, melody, and arrangement using large language and generative audio models. The platform offers free previews of titles and lyrics, with paid options for full audio files, multi‑version selections, and commercial licenses for creators, brands, and podcasters. Founded by serial entrepreneur Jerry Yang, the team blends AI research from Stanford with engineering to deliver a simple, expressive music creation experience.
image: https://www.musicsforyou.com/og-image.jpg
json_schemas:
- name: CompileRequest
  property_count: 9
  slug: musicsforyou-com-compile-request
- name: CreditsResponse
  property_count: 11
  slug: musicsforyou-com-credits-response
- name: GenerateRequest
  property_count: 7
  slug: musicsforyou-com-generate-request
- name: GenerationSpec
  property_count: 14
  slug: musicsforyou-com-generation-spec
- name: ReplaceSectionRequest
  property_count: 6
  slug: musicsforyou-com-replace-section-request
- name: SongRequest
  property_count: 7
  slug: musicsforyou-com-song-request
jsonld:
- class_count: 45
  name: Musicsforyou Com Context
  property_count: 158
  slug: musicsforyou-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.musicsforyou.com requiring an API key.
  name: 桃源 MCP Server
  slug: musicsforyou-com-mcp-yml
modified: '2026-11-18'
name: 桃源
nav: Providers
network: true
overview: '桃源 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Billing API, Catalog API, and 5 more. Tagged areas include Company.


  The 桃源 catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  桃源''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: 桃源 Plans Pricing
  plan_count: 2
  slug: musicsforyou-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: 桃源 API Rules
  rule_count: 73
  severity_counts:
    error: 64
    hint: 0
    info: 5
    warn: 4
  slug: musicsforyou-com-rules
scopes:
- name: 桃源 Scopes
  scope_count: 1
  slug: musicsforyou-com-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.89
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 57.6
    discoverability: 66.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: 桃源 Authentication
  slug: musicsforyou-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: 桃源 Domain Security
  slug: musicsforyou-com-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: musicsforyou-com-compose-music
  slug: musicsforyou-com-compose-music
  url: https://artifacts.apis.io/musicsforyou-com/skills/musicsforyou-com-compose-music.md
- name: musicsforyou-com-manage-keys
  slug: musicsforyou-com-manage-keys
  url: https://artifacts.apis.io/musicsforyou-com/skills/musicsforyou-com-manage-keys.md
slug: musicsforyou-com
tags:
- Company
website: https://www.musicsforyou.com/
---
