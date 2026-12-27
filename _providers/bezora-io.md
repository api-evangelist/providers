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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
  score: 49.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://bezora.io/api/v1
  baseurl_source: declared
  description: 'Beta REST API for programmatic image and video generation: a stateless agent chat endpoint that proposes priced actions, free credit estimates, generation jobs started with an Idempotency-Key and poll'
  name: Bezora REST API
  slug: bezora-io-api
- description: 'Remote Streamable HTTP Model Context Protocol server that lets MCP clients such as Claude, ChatGPT developer mode, Claude Code and Cursor generate image and video ads, quote credit costs, follow jobs '
  name: Bezora MCP Server
  slug: bezora-io-mcp
artifact_total: 20
asyncapis:
- description: ''
  name: Bezora Io Webhooks
  slug: bezora-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/bezora-io/rate-limits/bezora-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bezora-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bezora-io/plans/bezora-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bezora-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bezora-io/rules/bezora-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bezora-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bezora-io/json-ld/bezora-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bezora-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/bezora-io/vocabulary/bezora-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bezora-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bezora-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bezora-io/asyncapi/bezora-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bezora-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bezora-io/data-model/bezora-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bezora-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/bezora-io/conventions/bezora-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bezora-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/bezora-io/conventions/bezora-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bezora-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bezora-io/security/bezora-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bezora-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bezora-io/authentication/bezora-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bezora-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bezora-io/scopes/bezora-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bezora-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/bezora-io/lifecycle/bezora-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bezora-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bezora-io/errors/bezora-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bezora-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bezora-io/conformance/bezora-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bezora-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/bezora-io/overlays/bezora-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bezora-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bezora-io/llms/bezora-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bezora-io-llms.txt
- group: build
  href: https://artifacts.apis.io/bezora-io/mcp/bezora-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bezora-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bezora-io/mcp/bezora-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bezora-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/bezora-io/well-known/bezora-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bezora-io-security.txt
- group: agent
  href: https://artifacts.apis.io/bezora-io/well-known/bezora-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bezora-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bezora-io/hosts/bezora-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bezora-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bezora-io/integrations/bezora-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bezora-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bezora-io/vendors/bezora-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bezora-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/bezora-io/packages/bezora-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bezora-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bezora-io/packages/bezora-io-packages.yml
  title: ''
  type: Packages
  url: packages/bezora-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/bezora-io/security/bezora-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bezora-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bezora-io/security/bezora-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bezora-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bezora.io/
- group: docs
  title: ''
  type: Documentation
  url: https://bezora.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://bezora.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://bezora.io/docs
- group: company
  title: ''
  type: Blog
  url: https://bezora.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://bezora.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://bezora.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://bezora.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bezora.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bezora.io/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://bezora.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bezora.io/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://bezora.io/legal/privacy
created: '2026-12-24'
description: Bezora is an all-in-one AI creative workspace whose Bezora Agent creates images, video, audio, 3D objects and ads with leading AI models, metered in credits whose price is shown before every run, with failed generations refunded automatically. Developers reach it through a beta REST API (https://bezora.io/api/v1) with scoped bearer API keys, an agent chat endpoint, generation jobs with Idempotency-Key, signed webhooks, and a remote Streamable HTTP MCP server at https://bezora.io/api/mcp with OAuth sign-in for Claude and ChatGPT, plus beta plugins for Photoshop, Illustrator, Figma, Blender and other creative tools.
image: https://bezora.io/brand/og.png
json_schemas:
- name: GetAssetsAssetidResponse
  property_count: 4
  slug: bezora-io-get-assets-assetid-response
- name: GetGenerationsJobidResponse
  property_count: 6
  slug: bezora-io-get-generations-jobid-response
- name: PostAgentChatResponse
  property_count: 4
  slug: bezora-io-post-agent-chat-response
- name: PostApiV1AgentChatRequest
  property_count: 9
  slug: bezora-io-post-api-v1-agent-chat-request
- name: PostGenerationsRequest
  property_count: 7
  slug: bezora-io-post-generations-request
- name: PostWebhooksResponse
  property_count: 5
  slug: bezora-io-post-webhooks-response
jsonld:
- class_count: 21
  name: Bezora Io Context
  property_count: 44
  slug: bezora-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at bezora.io requiring OAuth; 11 tools listed.
  name: Bezora MCP Server
  slug: bezora-mcp-server
modified: '2026-12-24'
name: Bezora
nav: Providers
network: true
overview: 'Bezora is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Artificial Intelligence, Generative AI, Image Generation, and Video Generation.


  The Bezora catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bezora''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Bezora Plans Pricing
  plan_count: 5
  slug: bezora-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Bezora Rate Limits
  slug: bezora-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Bezora API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: bezora-io-rules
scopes:
- name: Bezora Scopes
  scope_count: 3
  slug: bezora-io-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.96
      facet: regulatory
      mean: 17.9
      score: 44.3
      weight: 0.15
    base: 49.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.01
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.6
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 45.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 44.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Bezora Authentication
  slug: bezora-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Bezora Domain Security
  slug: bezora-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bezora Vulnerability Disclosure
  slug: bezora-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: generate-ad-from-chat
  slug: bezora-io-generate-ad-from-chat
  url: https://artifacts.apis.io/bezora-io/skills/bezora-io-generate-ad-from-chat.md
- name: job-webhooks
  slug: bezora-io-job-webhooks
  url: https://artifacts.apis.io/bezora-io/skills/bezora-io-job-webhooks.md
slug: bezora-io
tags:
- Company
- Artificial Intelligence
- Generative AI
- Image Generation
- Video Generation
- Advertising
- MCP
- Creative Tools
website: https://bezora.io/
---
