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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: TrendSwap Agentic Access
  operation_count: 13
  slug: trendswap-app-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://trendswap.app
  baseurl_source: declared
  description: Check user credit balances, transaction logs, and profile authorization
  name: TrendSwap Account & Credits API
  slug: trendswap-app-account-credits-api
- baseURL: https://trendswap.app
  baseurl_source: declared
  description: Upload and manage portrait reference photos and media assets
  name: TrendSwap Media & Portraits API
  slug: trendswap-app-media-portraits-api
- baseURL: https://trendswap.app
  baseurl_source: declared
  description: Official Streamable HTTP MCP JSON-RPC 2.0 endpoints for Zapier and AI agents
  name: TrendSwap Model Context Protocol (MCP) API
  slug: trendswap-app-model-context-protocol-mcp-api
- baseURL: https://trendswap.app
  baseurl_source: declared
  description: Operational health check and service telemetry
  name: TrendSwap System API
  slug: trendswap-app-system-api
- baseURL: https://trendswap.app
  baseurl_source: declared
  description: Discover and query trending viral video choreography and meme templates
  name: TrendSwap Templates API
  slug: trendswap-app-templates-api
- baseURL: https://trendswap.app
  baseurl_source: declared
  description: Create, monitor, list, and manage AI template video and motion transfer tasks
  name: TrendSwap Video Generation API
  slug: trendswap-app-video-generation-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/trendswap-app/capabilities/trendswap-app-capability-edges.yml
  title: TrendSwap Business Capability Map
  type: CapabilityMap
  url: capabilities/trendswap-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trendswap-app/agentic-access/trendswap-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trendswap-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trendswap-app/plans/trendswap-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trendswap-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trendswap-app/rules/trendswap-app-rules.yml
  title: ''
  type: Spectral
  url: rules/trendswap-app-rules.yml
- group: design
  href: https://artifacts.apis.io/trendswap-app/json-ld/trendswap-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trendswap-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/trendswap-app/vocabulary/trendswap-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trendswap-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trendswap-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trendswap-app/data-model/trendswap-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trendswap-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/trendswap-app/conventions/trendswap-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trendswap-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/trendswap-app/conventions/trendswap-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trendswap-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/trendswap-app/errors/trendswap-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trendswap-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trendswap-app/conformance/trendswap-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trendswap-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trendswap-app/llms/trendswap-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trendswap-app-llms.txt
- group: other
  href: https://artifacts.apis.io/trendswap-app/a2a/trendswap-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trendswap-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/trendswap-app/mcp/trendswap-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trendswap-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trendswap-app/well-known/trendswap-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trendswap-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/trendswap-app/hosts/trendswap-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trendswap-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/trendswap-app/vendors/trendswap-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trendswap-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trendswap.app/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://trendswap.app/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trendswap.app/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://trendswap.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://trendswap.app/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trendswap.app/
- group: auth
  href: https://artifacts.apis.io/trendswap-app/authentication/trendswap-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trendswap-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trendswap-app/security/trendswap-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trendswap-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trendswap.app/
created: '2026-11-26'
description: TrendSwap is a template‑based AI video maker that lets users create meme, dance, pet or duo videos by selecting from a library of pre‑designed scenes and uploading their own photos. The platform automates video generation without requiring custom motion‑reference footage, offering a quick way to produce shareable AI‑enhanced content for social media and marketing.
image: https://trendswap.app/template/bby-wow-guy-ai/poster.webp
json_schemas:
- name: CreateJobRequest
  property_count: 6
  slug: trendswap-app-create-job-request
- name: CreditsResponse
  property_count: 2
  slug: trendswap-app-credits-response
- name: JobResponse
  property_count: 11
  slug: trendswap-app-job-response
- name: McpRpcRequest
  property_count: 4
  slug: trendswap-app-mcp-rpc-request
- name: Template
  property_count: 12
  slug: trendswap-app-template
- name: UserInfoResponse
  property_count: 2
  slug: trendswap-app-user-info-response
jsonld:
- class_count: 10
  name: Trendswap App Context
  property_count: 34
  slug: trendswap-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at trendswap.app.
  name: TrendSwap MCP Server
  slug: trendswap-app-mcp-yml
modified: '2026-11-26'
name: TrendSwap
nav: Providers
network: true
overview: 'TrendSwap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account & Credits API, Media & Portraits API, Model Context Protocol (MCP) API, and 3 more. Tagged areas include Company, Artificial Intelligence, Video, Meme, and Templates.


  The TrendSwap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TrendSwap''s developer surface includes support, pricing, engineering blog, documentation, authentication, and 22 more developer resources.'
plans:
- name: TrendSwap Plans Pricing
  plan_count: 3
  slug: trendswap-app-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: TrendSwap API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: trendswap-app-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.2
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.3
    developer_ergonomics: 20.3
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TrendSwap Authentication
  slug: trendswap-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: TrendSwap Domain Security
  slug: trendswap-app-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: trendswap-app-media-portraits-workflow
  slug: trendswap-app-media-portraits-workflow
  url: https://artifacts.apis.io/trendswap-app/skills/trendswap-app-media-portraits-workflow.md
slug: trendswap-app
tags:
- Company
- Artificial Intelligence
- Video
- Meme
- Templates
website: https://trendswap.app/
---
