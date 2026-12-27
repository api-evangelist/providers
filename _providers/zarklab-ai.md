---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.zarklab.ai
  baseurl_source: declared
  description: Zark API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Zark API
  slug: zarklab-ai-api
artifact_total: 15
common:
- group: build
  href: https://artifacts.apis.io/zarklab-ai/integrations/zarklab-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zarklab-ai-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/zarklab-ai/rate-limits/zarklab-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zarklab-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zarklab-ai/plans/zarklab-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zarklab-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zarklab-ai/rules/zarklab-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/zarklab-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/zarklab-ai/json-ld/zarklab-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zarklab-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/zarklab-ai/vocabulary/zarklab-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zarklab-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zarklab-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zarklab-ai/data-model/zarklab-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zarklab-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/zarklab-ai/conventions/zarklab-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zarklab-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/zarklab-ai/conventions/zarklab-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zarklab-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zarklab-ai/authentication/zarklab-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zarklab-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zarklab-ai/scopes/zarklab-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zarklab-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/zarklab-ai/lifecycle/zarklab-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zarklab-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zarklab-ai/errors/zarklab-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zarklab-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zarklab-ai/conformance/zarklab-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zarklab-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/zarklab-ai/overlays/zarklab-ai-zarklab-ai-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zarklab-ai-zarklab-ai-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zarklab-ai/llms/zarklab-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zarklab-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/zarklab-ai/a2a/zarklab-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zarklab-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/zarklab-ai/mcp/zarklab-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/zarklab-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/zarklab-ai/mcp/zarklab-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zarklab-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zarklab-ai/well-known/zarklab-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zarklab-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zarklab-ai/hosts/zarklab-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zarklab-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/zarklab-ai/vendors/zarklab-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zarklab-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zarklab-ai/security/zarklab-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zarklab-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zarklab.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zarklab.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zarklab.ai/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zarklab.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.zarklab.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zarklab.ai/plans
- group: operate
  title: ''
  type: Support
  url: https://www.zarklab.ai/contact
- group: company
  title: ''
  type: About
  url: https://www.zarklab.ai/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zarklab.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zarklab.ai/privacy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@zarklabai
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/zarklab/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@zarklabai
created: '2026-12-24'
description: 'Zark, from Zark Lab, Inc., is an AI learning and creative platform for children, families and teachers: a personal AI tutor (Pom) with courses, storybooks, explainer videos, learning games, films, pictures and music, delivered through iOS and Android apps. For agents and developers, Zark AI Agent handles creative production of animations, cartoons, short films, episodes and stylized media, and is exposed through a remote MCP server and a REST API authenticated with a Zark account or API key, billed in credits with daily spending and hourly request limits.'
image: https://www.zarklab.ai/images/og-image-v4.png
json_schemas:
- name: PostV1AgentRequest
  property_count: 2
  slug: zarklab-ai-post-v1-agent-request
- name: PostV1AgentResponse
  property_count: 10
  slug: zarklab-ai-post-v1-agent-response
- name: PostV1McpRequest
  property_count: 4
  slug: zarklab-ai-post-v1-mcp-request
- name: PostV1RunsMyApple1AnswerRequest
  property_count: 1
  slug: zarklab-ai-post-v1-runs-my-apple1-answer-request
jsonld:
- class_count: 4
  name: Zarklab Ai Context
  property_count: 16
  slug: zarklab-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.zarklab.ai requiring an API key; 23 tools listed.
  name: Zark MCP Server
  slug: zark-lab
modified: '2026-12-24'
name: Zark
nav: Providers
network: true
overview: 'Zark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Education, Generative Media, and Animation.


  The Zark catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zark''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 30 more developer resources.'
plans:
- name: Zark Plans Pricing
  plan_count: 4
  slug: zarklab-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 10
  name: Zark Rate Limits
  slug: zarklab-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Zark API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: zarklab-ai-rules
scopes:
- name: Zark Scopes
  scope_count: 1
  slug: zarklab-ai-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 18.4
      score: 26.0
      weight: 0.15
    base: 41.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.04
  coverage:
    artifact_dirs: 27
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 26.1
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zark Authentication
  slug: zarklab-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zark Domain Security
  slug: zarklab-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: create-media
  slug: zarklab-ai-create-media
  url: https://artifacts.apis.io/zarklab-ai/skills/zarklab-ai-create-media.md
- name: list-files
  slug: zarklab-ai-list-files
  url: https://artifacts.apis.io/zarklab-ai/skills/zarklab-ai-list-files.md
slug: zarklab-ai
tags:
- Company
- Artificial Intelligence
- Education
- Generative Media
- Animation
- Video
- MCP
- AI Agents
website: https://www.zarklab.ai/
---
