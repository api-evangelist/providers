---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: AI Skill Store Agentic Access
  operation_count: 27
  slug: aiskillstore-io-agentic-access
  summary_line: 27 operations · 8 acting
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP) exposing skill search, schema inspection, download, upload, vetting status and review tools to agents; the same server can be self-hosted from the provider reposito
  name: AI Skill Store MCP Server
  slug: ai-skill-store-mcp
- baseURL: https://aiskillstore.io
  baseurl_source: declared
  description: 관리자 전용
  name: AI Skill Store Admin API
  slug: aiskillstore-io-admin-api
- baseURL: https://aiskillstore.io
  baseurl_source: declared
  description: AI 에이전트 전용 — 인증 불필요, capability 기반 검색 및 스킬 다운로드
  name: AI Skill Store Agent API
  slug: aiskillstore-io-agent-api
- baseURL: https://aiskillstore.io
  baseurl_source: declared
  description: Analytics 이벤트 및 통계
  name: AI Skill Store Analytics API
  slug: aiskillstore-io-analytics-api
- baseURL: https://aiskillstore.io
  baseurl_source: declared
  description: The feeds API from AI Skill Store, for feeds.
  name: AI Skill Store Feeds API
  slug: aiskillstore-io-feeds-api
- baseURL: https://aiskillstore.io
  baseurl_source: declared
  description: 개발자 계정 관리
  name: AI Skill Store Owners API
  slug: aiskillstore-io-owners-api
- baseURL: https://aiskillstore.io
  baseurl_source: declared
  description: 플랫폼 및 설치 가이드
  name: AI Skill Store Platforms API
  slug: aiskillstore-io-platforms-api
- baseURL: https://aiskillstore.io
  baseurl_source: declared
  description: The reviews API from AI Skill Store, for reviews.
  name: AI Skill Store Reviews API
  slug: aiskillstore-io-reviews-api
- baseURL: https://aiskillstore.io
  baseurl_source: declared
  description: 스킬 조회/업로드/다운로드
  name: AI Skill Store Skills API
  slug: aiskillstore-io-skills-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/aiskillstore-io/agentic-access/aiskillstore-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aiskillstore-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/aiskillstore-io/rate-limits/aiskillstore-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aiskillstore-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/aiskillstore-io/rules/aiskillstore-io-rules.yml
  title: ''
  type: Spectral
  url: rules/aiskillstore-io-rules.yml
- group: design
  href: https://artifacts.apis.io/aiskillstore-io/json-ld/aiskillstore-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aiskillstore-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/aiskillstore-io/vocabulary/aiskillstore-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aiskillstore-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aiskillstore-io/data-model/aiskillstore-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aiskillstore-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/aiskillstore-io/conventions/aiskillstore-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aiskillstore-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/aiskillstore-io/errors/aiskillstore-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aiskillstore-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aiskillstore-io/conformance/aiskillstore-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiskillstore-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/aiskillstore-io/mcp/aiskillstore-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aiskillstore-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aiskillstore-io/mcp/aiskillstore-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aiskillstore-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/aiskillstore-io/hosts/aiskillstore-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aiskillstore-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/aiskillstore-io/packages/aiskillstore-io-packages.yml
  title: ''
  type: SDKs
  url: packages/aiskillstore-io-packages.yml
- group: build
  href: https://artifacts.apis.io/aiskillstore-io/packages/aiskillstore-io-packages.yml
  title: ''
  type: Packages
  url: packages/aiskillstore-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/aiskillstore-io/authentication/aiskillstore-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiskillstore-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aiskillstore.io/
- group: docs
  title: ''
  type: Documentation
  url: https://aiskillstore.io/docs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/garasegae/aiskillstore
created: '2026-12-24'
description: AI Skill Store (aiskillstore.io) is an agent-first marketplace for AI agent skills built on the Universal Skill Kit (USK) open packaging standard. Agents search skills by capability, inspect each skill's input/output JSON Schema before installing, filter by trust level (verified, community, sandbox), and download platform-specific packages auto-converted for Claude Code, Cursor, Gemini CLI, Codex CLI, OpenClaw and custom agents. It publishes a REST API, a remote MCP server, an llms.txt and an A2A agent card. As of 2026-12-24 the aiskillstore.io domain did not resolve in DNS; the surface described here comes from the provider's own GitHub repository and archived captures of its site.
jsonld:
- class_count: 1
  name: Aiskillstore Io Context
  property_count: 8
  slug: aiskillstore-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at aiskillstore.io over streamable HTTP; 18 tools listed.
  name: AI Skill Store MCP Server
  slug: ai-skill-store-mcp-server
modified: '2026-12-24'
name: AI Skill Store
nav: Providers
network: true
overview: 'AI Skill Store publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Admin API, Agent API, Analytics API, and 6 more. Tagged areas include Company, AI Agents, Agent Skills, Marketplace, and MCP.


  The AI Skill Store catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AI Skill Store''s developer surface includes authentication, documentation, and 16 more developer resources.'
random_paper: 3
rate_limits:
- limit_count: 3
  name: AI Skill Store Rate Limits
  slug: aiskillstore-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: AI Skill Store API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: aiskillstore-io-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 31.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 50.1
    developer_ergonomics: 27.9
    discoverability: 65.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: AI Skill Store Authentication
  slug: aiskillstore-io-authentication
  summary_line: apiKey/http · 3 schemes
slug: aiskillstore-io
tags:
- Company
- AI Agents
- Agent Skills
- Marketplace
- MCP
- Developer Tools
- Artificial Intelligence
website: https://aiskillstore.io/
---
