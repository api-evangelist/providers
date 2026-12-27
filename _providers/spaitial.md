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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: SpAItial Agentic Access
  operation_count: 18
  slug: spaitial-agentic-access
  summary_line: 18 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.spaitial.ai
  baseurl_source: declared
  description: File upload endpoints
  name: SpAItial Files API
  phrasing_intents:
  - id: V1Files_listFiles
    intent: List files uploaded by this key
    question: Which files have I uploaded with this API key?
  - id: V1Files_uploadFile
    intent: Upload a file for world generation
    question: How do I upload an image to use in world generation?
  phrasing_ops: 2
  slug: spaitial-files-api
- baseURL: https://api.spaitial.ai
  baseurl_source: declared
  description: Model discovery endpoints
  name: SpAItial Models API
  phrasing_intents:
  - id: V1Models_listModels
    intent: List available 3D model generation models
    question: Which AI models can I use to generate 3D worlds?
  phrasing_ops: 1
  slug: spaitial-models-api
- baseURL: https://api.spaitial.ai
  baseurl_source: declared
  description: The panoramas API from SpAItial — 4 operation(s) for panoramas.
  name: SpAItial Panoramas API
  phrasing_intents:
  - id: V1Panoramas_editPanorama
    intent: Edit a panorama with a prompt
    question: How do I improve a panorama with a text prompt and reference images?
  - id: V1Panoramas_listPanoramas
    intent: List my panoramas
    question: Which panoramas have I created with this API key?
  - id: V1Panoramas_getPanorama
    intent: Get a panorama
    question: What are the details of one of my panoramas?
  - id: V1Panoramas_downloadPanorama
    intent: Download a panorama image
    question: How do I download the image of a panorama?
  phrasing_ops: 4
  slug: spaitial-panoramas-api
- baseURL: https://api.spaitial.ai
  baseurl_source: declared
  description: World generation endpoints
  name: SpAItial Worlds API
  phrasing_intents:
  - id: V1Worlds_createJob
    intent: Generate a 3D world
    question: How do I generate a 3D world from a prompt?
  - id: V1Worlds_listJobs
    intent: List my world generation jobs
    question: Which world generation jobs have I created with this API key?
  - id: V1Worlds_getJobStatus
    intent: Check a world generation job's status
    question: Has my world generation job finished yet?
  - id: V1Worlds_getJobResult
    intent: Get the full result of a world job
    question: Where do I get the finished world file after generation?
  - id: V1Worlds_updateWorld
    intent: Change a world's title or visibility
    question: Can I make a generated world public or private?
  - id: V1Worlds_cancelJob
    intent: Cancel a world generation job
    question: Can I stop a world generation job that's still running?
  - id: V1Worlds_createExport
    intent: Start or retrieve a world export
    question: How do I export the collision mesh of a completed world?
  - id: V1Worlds_getExport
    intent: Check a world export's status
    question: Is my world export ready to download?
  phrasing_ops: 11
  slug: spaitial-worlds-api
artifact_total: 21
asyncapis:
- description: Webhook event surface for the SpAItial Developer API. Set webhook.url on POST /v1/worlds to receive an HTTPS callback when a world-generation job (or a mesh export) reaches a terminal state. Deliverie
  name: SpAItial Developer API Webhooks
  slug: spaitial-webhooks-asyncapi
collections:
- collection_type: open
  name: SpAItial Developer files API
  slug: open-spaitial-files-api
- collection_type: open
  name: SpAItial Developer files models API
  slug: open-spaitial-models-api
- collection_type: open
  name: SpAItial Developer files panoramas API
  slug: open-spaitial-panoramas-api
- collection_type: open
  name: SpAItial Developer files worlds API
  slug: open-spaitial-worlds-api
common:
- group: commercial
  href: https://artifacts.apis.io/spaitial/plans/spaitial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spaitial-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.spaitial.ai/
- group: other
  href: https://artifacts.apis.io/spaitial/overlays/spaitial-developer-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spaitial-developer-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/spaitial/agentic-access/spaitial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spaitial-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spaitial/security/spaitial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spaitial-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spaitial/authentication/spaitial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spaitial-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spaitial/scopes/spaitial-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spaitial-scopes.yml
- group: design
  href: https://artifacts.apis.io/spaitial/conventions/spaitial-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spaitial-conventions.yml
- group: design
  href: https://artifacts.apis.io/spaitial/conventions/spaitial-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spaitial-conventions.yml
- group: design
  href: https://artifacts.apis.io/spaitial/errors/spaitial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spaitial-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spaitial/lifecycle/spaitial-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spaitial-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/spaitial/changelog/spaitial-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spaitial-changelog.yml
- group: start
  href: https://artifacts.apis.io/spaitial/sandbox/spaitial-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/spaitial-sandbox.yml
- group: design
  href: https://artifacts.apis.io/spaitial/data-model/spaitial-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spaitial-data-model.yml
- group: design
  href: https://artifacts.apis.io/spaitial/conformance/spaitial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spaitial-conformance.yml
- group: build
  href: https://artifacts.apis.io/spaitial/packages/spaitial-packages.yml
  title: ''
  type: Packages
  url: packages/spaitial-packages.yml
- group: agent
  href: https://artifacts.apis.io/spaitial/well-known/spaitial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spaitial-well-known.yml
- group: agent
  href: https://artifacts.apis.io/spaitial/llms/spaitial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spaitial-llms.txt
- group: docs
  href: https://artifacts.apis.io/spaitial/asyncapi/spaitial-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/spaitial-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/spaitial/asyncapi/spaitial-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/spaitial-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/spaitial/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: SpAItial MCP Server
  type: MCPServer
  url: https://mcp.spaitial.ai/mcp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.spaitial.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spaitial.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spaitial.ai/api/reference/spaitial-developer-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spaitial.ai/api/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.spaitial.ai/api/credits-billing
- group: company
  title: ''
  type: Blog
  url: https://spaitial.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://developers.spaitial.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spaitial.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spaitial.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spaitial-ai
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.spaitial.ai/overview/release-notes
- group: commercial
  href: https://artifacts.apis.io/spaitial/terms/spaitial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spaitial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spaitial/privacy/spaitial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spaitial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spaitial/eligibility/spaitial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spaitial-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spaitial/ai-preferences/spaitial-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spaitial-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spaitial/data-license/spaitial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spaitial-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.spaitial.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://spaitial.ai/.well-known/agent-skills/index.json
created: '2026-07-17'
description: SpAItial (SpAItial Ltd, London) is a frontier spatial-AI lab building Echo, a world-model family that turns text prompts, images, and 360-degree panoramas into persistent, explorable 3D Gaussian Splat worlds (SPZ/SOG, plus mesh exports). SpAItial ships a public REST Developer API at api.spaitial.ai for programmatic world generation, panorama editing, file upload, and mesh export, an official hosted Model Context Protocol (MCP) server for AI agents, and an installable Agent Skill for coding assistants. It is a portfolio company of Speedinvest. This profile was enriched from the live OpenAPI spec, docs, llms.txt, and MCP server card.
finops:
- has_sources: true
  method: derived
  name: SpAItial Finops
  primary_unit: credits
  service_category: ''
  slug: spaitial-finops
  template: false
image: https://spaitial.ai/og-image-default.png
layout: provider
mcp_servers:
- description: Official hosted, remote streamable-HTTP MCP server; 15 tools mapping 1:1 to the Developer API, BYOK (bearer or oauth2). Detail in mcp/spaitial-mcp.yml.
  name: SpAItial MCP Server
  slug: spaitial-mcp-server
modified: '2026-07-21'
name: SpAItial
nav: Providers
network: true
overview: 'SpAItial publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Files API, Models API, Panoramas API, and 1 more. Tagged areas include Company, Spatial AI, World Models, 3D, and Gaussian Splatting.


  The SpAItial catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SpAItial''s developer surface includes authentication, changelog, sandbox, documentation, API reference, getting-started guide, pricing, and 33 more developer resources.'
plans:
- name: SpAItial Plans Pricing
  plan_count: 4
  slug: spaitial-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: SpAItial API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 2
  slug: spaitial-rules
scopes:
- name: SpAItial Scopes
  scope_count: 5
  slug: spaitial-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 17.9
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.84
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 50.3
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spaitial/spaitial-2026-08-17T125348.png
security:
- kind: authentication
  name: SpAItial Authentication
  slug: spaitial-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SpAItial Domain Security
  slug: spaitial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: spaitial-create-world-from-image
  slug: spaitial-create-world-from-image
  url: https://artifacts.apis.io/spaitial/skills/spaitial-create-world-from-image.md
- name: spaitial-create-world-from-text
  slug: spaitial-create-world-from-text
  url: https://artifacts.apis.io/spaitial/skills/spaitial-create-world-from-text.md
- name: spaitial-edit-panorama-loop
  slug: spaitial-edit-panorama-loop
  url: https://artifacts.apis.io/spaitial/skills/spaitial-edit-panorama-loop.md
- name: spaitial-export-mesh
  slug: spaitial-export-mesh
  url: https://artifacts.apis.io/spaitial/skills/spaitial-export-mesh.md
slug: spaitial
tags:
- Company
- Spatial AI
- World Models
- 3D
- Gaussian Splatting
- Generative AI
- Developer API
- MCP
website: https://www.spaitial.ai/
---
