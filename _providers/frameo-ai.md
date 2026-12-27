---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Frameo Agentic Access
  operation_count: 18
  slug: frameo-ai-agentic-access
  summary_line: 18 operations · 6 acting
api_count: 2
apis:
- baseURL: https://api.frameo.ai
  baseurl_source: declared
  description: The Account API from Frameo, for retrieving the authenticated key identity and credit balance.
  name: Frameo Account API
  slug: frameo-ai-account-api
- baseURL: https://api.frameo.ai
  baseurl_source: declared
  description: The Events API from Frameo, for reading generation events.
  name: Frameo Events API
  slug: frameo-ai-events-api
- baseURL: https://api.frameo.ai
  baseurl_source: declared
  description: The Generations API from Frameo, for creating and retrieving media generations.
  name: Frameo Generations API
  slug: frameo-ai-generations-api
- baseURL: https://api.frameo.ai
  baseurl_source: declared
  description: The Models API from Frameo, for listing available generation models.
  name: Frameo Models API
  slug: frameo-ai-models-api
- baseURL: https://api.frameo.ai
  baseurl_source: declared
  description: The Uploads API from Frameo, for uploading reference media for generations.
  name: Frameo Uploads API
  slug: frameo-ai-uploads-api
- baseURL: https://api.frameo.ai
  baseurl_source: declared
  description: The Webhooks API from Frameo, for managing webhook endpoints for generation events.
  name: Frameo Webhooks API
  slug: frameo-ai-webhooks-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/frameo-ai/capabilities/frameo-ai-capability-edges.yml
  title: Frameo Business Capability Map
  type: CapabilityMap
  url: capabilities/frameo-ai-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/frameo-ai/integrations/frameo-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/frameo-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/frameo-ai/agentic-access/frameo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frameo-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/frameo-ai/rules/frameo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/frameo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/frameo-ai/json-ld/frameo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/frameo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/frameo-ai/vocabulary/frameo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frameo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/frameo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/frameo-ai/data-model/frameo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/frameo-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/frameo-ai/conventions/frameo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/frameo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/frameo-ai/conventions/frameo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/frameo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/frameo-ai/errors/frameo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/frameo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/frameo-ai/conformance/frameo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frameo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frameo-ai/llms/frameo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frameo-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/frameo-ai/hosts/frameo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frameo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/frameo-ai/vendors/frameo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frameo-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frameo.ai/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://frameo.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frameo.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://frameo.ai/news/introducing-frameo-mcp
- group: docs
  title: ''
  type: Documentation
  url: https://frameo.ai/user-guide
- group: docs
  title: ''
  type: APIReference
  url: https://api.frameo.ai/docs/
- group: auth
  href: https://artifacts.apis.io/frameo-ai/authentication/frameo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frameo-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/frameo-ai/security/frameo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frameo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frameo.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://frameo.ai/pricing
created: '2026-11-08'
description: Frameo (frameo.ai, a Dashverse company; its site now announces "Frameo is now Manto") provides AI-powered video production tools that let users create films, ads, micro-dramas and social videos with AI agents, developing characters, scenes, voice and effects in one workspace. It offers a public REST API at api.frameo.ai for models, generations, uploads, webhooks and account balance, a user guide at frameo.ai/user-guide, and a Frameo MCP preview that connects Claude, ChatGPT and Cursor to its media tools.
image: https://content.dashtoon.ai/assets/frameo-share-1.jpg
json_schemas:
- name: Balance
  property_count: 4
  slug: frameo-ai-balance
- name: CreateGeneration
  property_count: 13
  slug: frameo-ai-create-generation
- name: CreateUpload
  property_count: 1
  slug: frameo-ai-create-upload
- name: CreatedGeneration
  property_count: 13
  slug: frameo-ai-created-generation
- name: GenerationInput
  property_count: 12
  slug: frameo-ai-generation-input
- name: Generation
  property_count: 12
  slug: frameo-ai-generation
- name: KeyIdentity
  property_count: 4
  slug: frameo-ai-key-identity
- name: ModelList
  property_count: 2
  slug: frameo-ai-model-list
- name: Upload
  property_count: 4
  slug: frameo-ai-upload
- name: WebhookEndpoint
  property_count: 8
  slug: frameo-ai-webhook-endpoint
- name: WebhookEndpointWithSecret
  property_count: 9
  slug: frameo-ai-webhook-endpoint-with-secret
jsonld:
- class_count: 34
  name: Frameo Ai Context
  property_count: 82
  slug: frameo-ai-context
layout: provider
modified: '2026-12-02'
name: Frameo
nav: Providers
network: true
overview: 'Frameo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Events API, Generations API, and 3 more. Tagged areas include Artificial Intelligence, Video, Production, Platform, and Creative.


  The Frameo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Frameo''s developer surface includes support, documentation, API reference, authentication, pricing, and 20 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Frameo API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 7
  slug: frameo-ai-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.99
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 81.0
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/frameo-ai/frameo-ai-2026-12-08T210702.png
security:
- kind: authentication
  name: Frameo Authentication
  slug: frameo-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Frameo Domain Security
  slug: frameo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: frameo-ai-generate-and-estimate
  slug: frameo-ai-generate-and-estimate
  url: https://artifacts.apis.io/frameo-ai/skills/frameo-ai-generate-and-estimate.md
- name: frameo-ai-manage-webhook-endpoints
  slug: frameo-ai-manage-webhook-endpoints
  url: https://artifacts.apis.io/frameo-ai/skills/frameo-ai-manage-webhook-endpoints.md
slug: frameo-ai
tags:
- Artificial Intelligence
- Video
- Production
- Platform
- Creative
website: https://frameo.ai/
---
