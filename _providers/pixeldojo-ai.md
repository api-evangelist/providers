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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: PixelDojo Agentic Access
  operation_count: 18
  slug: pixeldojo-ai-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 1
apis:
- baseURL: https://pixeldojo.ai/api/v1
  baseurl_source: declared
  description: 'Async REST API for AI image and video generation: list models and fetch each model''s canonical request schema, submit generation jobs, poll job status or inspect and replay terminal webhooks, upload i'
  name: PixelDojo API
  slug: pixeldojo-api
- description: 'Hosted Model Context Protocol server exposing PixelDojo image, video, audio, character, workflow and library tools to Claude, Cursor, Codex, ChatGPT and other MCP clients, authenticated by OAuth or a '
  name: PixelDojo MCP Server
  slug: pixeldojo-mcp
artifact_total: 23
common:
- group: design
  href: https://artifacts.apis.io/pixeldojo-ai/conventions/pixeldojo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pixeldojo-ai-conventions.yml
- group: build
  href: https://artifacts.apis.io/pixeldojo-ai/mcp/pixeldojo-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pixeldojo-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pixeldojo-ai/mcp/pixeldojo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pixeldojo-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/pixeldojo-ai/packages/pixeldojo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/pixeldojo-ai-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@pixeldojo/sdk
- group: agent
  href: https://artifacts.apis.io/pixeldojo-ai/agentic-access/pixeldojo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pixeldojo-ai-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/pixeldojo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pixeldojo-ai/errors/pixeldojo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pixeldojo-ai-problem-types.yml
- group: build
  href: https://artifacts.apis.io/pixeldojo-ai/integrations/pixeldojo-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pixeldojo-ai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/pixeldojo-ai/authentication/pixeldojo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pixeldojo-ai-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/pixeldojo-ai/plans/pixeldojo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixeldojo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pixeldojo-ai/rules/pixeldojo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pixeldojo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/pixeldojo-ai/json-ld/pixeldojo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pixeldojo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/pixeldojo-ai/vocabulary/pixeldojo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pixeldojo-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pixeldojo-ai/data-model/pixeldojo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pixeldojo-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/pixeldojo-ai/conformance/pixeldojo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixeldojo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pixeldojo-ai/llms/pixeldojo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixeldojo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/pixeldojo-ai/well-known/pixeldojo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pixeldojo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pixeldojo-ai/hosts/pixeldojo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixeldojo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pixeldojo-ai/vendors/pixeldojo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pixeldojo-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://pixeldojo.ai/trust
- group: company
  title: ''
  type: Newsroom
  url: https://pixeldojo.ai/news
- group: start
  title: ''
  type: Login
  url: https://pixeldojo.ai/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://pixeldojo.ai/changelog
- group: auth
  href: https://artifacts.apis.io/pixeldojo-ai/security/pixeldojo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixeldojo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pixeldojo.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pixeldojo.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pixeldojo.ai/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://pixeldojo.ai/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://pixeldojo.ai/api-docs
- group: docs
  title: ''
  type: Guides
  url: https://pixeldojo.ai/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://pixeldojo.ai/api-platform
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pixeldojo.ai/api-platform
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pixeldojo
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://pixeldojo.ai/.well-known/agent-skills/index.json
created: '2026-11-21'
description: PixelDojo is an AI image, video and audio generation platform with a web studio and an agent-first async REST API that puts top image and video models behind one key. Developers discover a model, fetch its JSON request schema, submit a job and then poll, wait in one call or receive a webhook; API usage is pay-as-you-go from a prepaid balance with no subscription required, and failed runs are not charged. PixelDojo also runs a hosted MCP server at pixeldojo.ai/mcp (OAuth or API key), a local npx MCP install, and a TypeScript SDK on npm.
image: https://pixeldojo.ai/images/pixeldojo-share-card.jpg
json_schemas:
- name: Brand OverlaysRequest
  property_count: 35
  slug: pixeldojo-ai-brand-overlay-request
- name: Flux 2 Dev + LoRARequest
  property_count: 20
  slug: pixeldojo-ai-flux2-dev-lora-request
- name: Flux 2 DevRequest
  property_count: 20
  slug: pixeldojo-ai-flux2-dev-request
- name: Flux 2 Klein 4BRequest
  property_count: 20
  slug: pixeldojo-ai-flux2-klein4b-request
- name: Flux 2 Klein 9BRequest
  property_count: 20
  slug: pixeldojo-ai-flux2-klein9b-request
- name: Flux 2 Klein 9B + LoRARequest
  property_count: 20
  slug: pixeldojo-ai-flux2-lora-request
- name: GetApiV1JobsJobidResponse
  property_count: 5
  slug: pixeldojo-ai-get-api-v1-jobs-jobid-response
- name: GetApiV1ModelsApiidSchemaResponse
  property_count: 4
  slug: pixeldojo-ai-get-api-v1-models-apiid-schema-response
- name: PostApiV1ModelsApiidRunRequest
  property_count: 3
  slug: pixeldojo-ai-post-api-v1-models-apiid-run-request
- name: PostApiV1ModelsApiidRunResponse
  property_count: 5
  slug: pixeldojo-ai-post-api-v1-models-apiid-run-response
- name: PostApiV1ModelsResponse
  property_count: 4
  slug: pixeldojo-ai-post-api-v1-models-response
- name: PostApiV1UploadResponse
  property_count: 2
  slug: pixeldojo-ai-post-api-v1-upload-response
jsonld:
- class_count: 20
  name: Pixeldojo Ai Context
  property_count: 34
  slug: pixeldojo-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at pixeldojo.ai requiring OAuth; 31 tools listed.
  name: PixelDojo MCP Server
  slug: pixeldojo-mcp-server
modified: '2026-12-03'
name: PixelDojo
nav: Providers
network: true
overview: 'PixelDojo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Creative Platform, and Subscription.


  The PixelDojo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PixelDojo''s developer surface includes authentication, changelog, documentation, API reference, pricing, and 30 more developer resources.'
plans:
- name: PixelDojo Plans Pricing
  plan_count: 1
  slug: pixeldojo-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: PixelDojo Rate Limits
  slug: pixeldojo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: PixelDojo API Rules
  rule_count: 54
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 10
  slug: pixeldojo-ai-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 17.9
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 47.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.33
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 49.7
    developer_ergonomics: 45.9
    discoverability: 86.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 50.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: PixelDojo Authentication
  slug: pixeldojo-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PixelDojo Domain Security
  slug: pixeldojo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: pixeldojo-ai-generate-media
  slug: pixeldojo-ai-generate-media
  url: https://artifacts.apis.io/pixeldojo-ai/skills/pixeldojo-ai-generate-media.md
slug: pixeldojo-ai
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Creative Platform
- Subscription
- MCP
- Pay-as-you-go
website: https://pixeldojo.ai/
---
