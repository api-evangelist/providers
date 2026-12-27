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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Flux AI Agentic Access
  operation_count: 9
  slug: fluxaipro-art-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- description: Flux AI API provides model discovery, credit estimation, and media generation tasks.
  name: Flux AI API
  slug: flux-ai-api
- baseURL: http://localhost:3001
  baseurl_source: spec
  description: The Agent Integration API from Flux AI — 1 operation(s) for agent integration.
  name: Flux AI Agent Integration API
  slug: fluxaipro-art-agent-integration-api
- baseURL: http://localhost:3001
  baseurl_source: spec
  description: The AI Generations API from Flux AI — 5 operation(s) for ai generations.
  name: Flux AI AI Generations API
  slug: fluxaipro-art-ai-generations-api
- baseURL: http://localhost:3001
  baseurl_source: spec
  description: The Models API from Flux AI — 2 operation(s) for models.
  name: Flux AI Models API
  slug: fluxaipro-art-models-api
- description: 'Official hosted Model Context Protocol server (Streamable HTTP, OAuth via Clerk or API key) exposing Flux AI image, video and music generation, model discovery, credit estimates and generation status '
  name: Flux AI MCP Server
  slug: fluxaipro-art-mcp-server
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/fluxaipro-art/capabilities/fluxaipro-art-capability-edges.yml
  title: Flux AI Business Capability Map
  type: CapabilityMap
  url: capabilities/fluxaipro-art-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/fluxaipro-art/integrations/fluxaipro-art-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fluxaipro-art-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/fluxaipro-art/agentic-access/fluxaipro-art-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fluxaipro-art-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fluxaipro-art/plans/fluxaipro-art-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluxaipro-art-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fluxaipro-art/rules/fluxaipro-art-rules.yml
  title: ''
  type: Spectral
  url: rules/fluxaipro-art-rules.yml
- group: design
  href: https://artifacts.apis.io/fluxaipro-art/json-ld/fluxaipro-art-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fluxaipro-art-context.jsonld
- group: design
  href: https://artifacts.apis.io/fluxaipro-art/vocabulary/fluxaipro-art-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fluxaipro-art-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fluxaipro-art/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fluxaipro-art/data-model/fluxaipro-art-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fluxaipro-art-data-model.yml
- group: design
  href: https://artifacts.apis.io/fluxaipro-art/conventions/fluxaipro-art-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fluxaipro-art-conventions.yml
- group: design
  href: https://artifacts.apis.io/fluxaipro-art/conventions/fluxaipro-art-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fluxaipro-art-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fluxaipro-art/authentication/fluxaipro-art-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fluxaipro-art-authentication.yml
- group: design
  href: https://artifacts.apis.io/fluxaipro-art/errors/fluxaipro-art-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fluxaipro-art-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fluxaipro-art/conformance/fluxaipro-art-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fluxaipro-art-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fluxaipro-art/llms/fluxaipro-art-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fluxaipro-art-llms.txt
- group: agent
  href: https://artifacts.apis.io/fluxaipro-art/well-known/fluxaipro-art-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fluxaipro-art-well-known.yml
- group: other
  href: https://artifacts.apis.io/fluxaipro-art/hosts/fluxaipro-art-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluxaipro-art-hosts.yml
- group: other
  href: https://artifacts.apis.io/fluxaipro-art/vendors/fluxaipro-art-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fluxaipro-art-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fluxaipro.art/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fluxaipro.art/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://fluxaipro.art/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://fluxaipro.art/docs
- group: company
  title: ''
  type: Blog
  url: https://fluxaipro.art/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.fluxaipro.art/docs/mcp/setup
- group: docs
  title: ''
  type: APIReference
  url: https://fluxaipro.art/developers
- group: auth
  href: https://artifacts.apis.io/fluxaipro-art/security/fluxaipro-art-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluxaipro-art-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluxaipro.art/
created: '2026-11-08'
description: Flux AI (FluxAIPro) provides a high‑signal AI image generation platform that curates and showcases proven prompts for creators. The website features a fast masonry feed where users can browse curated prompts, view multi‑image details, and directly launch the Flux AI prompt box without leaving the page. It emphasizes creative tools, prompt engineering, and inspiration for artists, designers, and developers seeking high‑quality AI‑generated visuals across images, video, and music, while also offering model discovery and credit estimation features for advanced usage.
image: https://fluxaipro.art/media/promo/flux-ai-20261011-en.jpg
json_schemas:
- name: EstimateRequest
  property_count: 5
  slug: fluxaipro-art-estimate-request
- name: EstimateResponse
  property_count: 1
  slug: fluxaipro-art-estimate-response
- name: GenerationTaskCreateRequest
  property_count: 9
  slug: fluxaipro-art-generation-task-create-request
- name: GenerationTaskCreateResponse
  property_count: 6
  slug: fluxaipro-art-generation-task-create-response
- name: GenerationTaskList
  property_count: 6
  slug: fluxaipro-art-generation-task-list
- name: GenerationTask
  property_count: 12
  slug: fluxaipro-art-generation-task
- name: ModelListResponse
  property_count: 1
  slug: fluxaipro-art-model-list-response
jsonld:
- class_count: 8
  name: Fluxaipro Art Context
  property_count: 29
  slug: fluxaipro-art-context
layout: provider
mcp_servers:
- description: Image, video and music generation with estimates, approval, idempotency and asynchronous results.
  name: Flux AI MCP Server
  slug: flux-ai-mcp-server
- description: ''
  name: MCP manifest (provider-hosted)
  slug: mcp-manifest-provider-hosted
modified: '2026-12-06'
name: Flux AI
nav: Providers
network: true
overview: 'Flux AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent Integration API, AI Generations API, Models API, and 2 more. Tagged areas include Artificial Intelligence, Image Generation, Creative Tools, Prompt Engineering, and Company.


  The Flux AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flux AI''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 21 more developer resources.'
plans:
- name: Flux AI Plans Pricing
  plan_count: 3
  slug: fluxaipro-art-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Flux AI API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: fluxaipro-art-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 44.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.27
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 43.6
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/fluxaipro-art/fluxaipro-art-2026-12-08T210149.png
security:
- kind: authentication
  name: Flux AI Authentication
  slug: fluxaipro-art-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Flux AI Domain Security
  slug: fluxaipro-art-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: generation-skills
  slug: fluxaipro-art-generation-skills
  url: https://artifacts.apis.io/fluxaipro-art/skills/fluxaipro-art-generation-skills.md
slug: fluxaipro-art
tags:
- Artificial Intelligence
- Image Generation
- Creative Tools
- Prompt Engineering
- Company
website: https://fluxaipro.art/
---
