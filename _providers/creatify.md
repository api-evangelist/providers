---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Creatify Agentic Access
  operation_count: 31
  slug: creatify-agentic-access
  summary_line: 31 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.creatify.ai/api
  baseurl_source: declared
  description: Lipsync v1/v2 and Aurora avatar video generation.
  name: Creatify AI Avatar API
  slug: creatify-ai-avatar-api
- baseURL: https://api.creatify.ai/api
  baseurl_source: declared
  description: Enhance and stylize existing videos (modeled).
  name: Creatify AI Editing API
  slug: creatify-ai-editing-api
- baseURL: https://api.creatify.ai/api
  baseurl_source: declared
  description: Convert a text script into a short-form video (deprecated).
  name: Creatify AI Shorts API
  slug: creatify-ai-shorts-api
- baseURL: https://api.creatify.ai/api
  baseurl_source: declared
  description: Generate videos from customizable templates (modeled).
  name: Creatify Custom Templates API
  slug: creatify-custom-templates-api
- baseURL: https://api.creatify.ai/api
  baseurl_source: declared
  description: Turn a URL into a short-form video ad.
  name: Creatify Link-to-Video API
  slug: creatify-link-to-video-api
- baseURL: https://api.creatify.ai/api
  baseurl_source: declared
  description: Background-music categories and tracks (modeled).
  name: Creatify Music API
  slug: creatify-music-api
- baseURL: https://api.creatify.ai/api
  baseurl_source: declared
  description: Catalog of 1500+ AI avatars/personas.
  name: Creatify Personas API
  slug: creatify-personas-api
- baseURL: https://api.creatify.ai/api
  baseurl_source: declared
  description: Generate video ads from product images (modeled).
  name: Creatify Product-to-Video API
  slug: creatify-product-to-video-api
- baseURL: https://api.creatify.ai/api
  baseurl_source: declared
  description: Generate voiceovers from text.
  name: Creatify Text-to-Speech API
  slug: creatify-text-to-speech-api
- baseURL: https://api.creatify.ai/api
  baseurl_source: declared
  description: Catalog of AI voices and accents.
  name: Creatify Voices API
  slug: creatify-voices-api
artifact_total: 38
collections:
- collection_type: open
  name: Creatify AI Avatar API
  slug: open-creatify-ai-avatar-api
- collection_type: open
  name: Creatify AI Avatar AI Editing API
  slug: open-creatify-ai-editing-api
- collection_type: open
  name: Creatify AI Avatar AI Shorts API
  slug: open-creatify-ai-shorts-api
- collection_type: open
  name: Creatify AI Avatar Custom Templates API
  slug: open-creatify-custom-templates-api
- collection_type: open
  name: Creatify AI Avatar Link-to-Video API
  slug: open-creatify-link-to-video-api
- collection_type: open
  name: Creatify AI Avatar Music API
  slug: open-creatify-music-api
- collection_type: open
  name: Creatify AI Avatar Personas API
  slug: open-creatify-personas-api
- collection_type: open
  name: Creatify AI Avatar Product-to-Video API
  slug: open-creatify-product-to-video-api
- collection_type: open
  name: Creatify AI Avatar Text-to-Speech API
  slug: open-creatify-text-to-speech-api
- collection_type: open
  name: Creatify AI Avatar Voices API
  slug: open-creatify-voices-api
- collection_type: open
  name: Creatify API
  slug: open-creatify
common:
- group: design
  href: https://artifacts.apis.io/creatify/rules/creatify-rules.yml
  title: ''
  type: Spectral
  url: rules/creatify-rules.yml
- group: design
  href: https://artifacts.apis.io/creatify/json-ld/creatify-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/creatify-context.jsonld
- group: design
  href: https://artifacts.apis.io/creatify/vocabulary/creatify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/creatify-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/creatify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/creatify/data-model/creatify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/creatify-data-model.yml
- group: operate
  href: https://artifacts.apis.io/creatify/changelog/creatify-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/creatify-changelog.yml
- group: design
  href: https://artifacts.apis.io/creatify/conventions/creatify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/creatify-conventions.yml
- group: design
  href: https://artifacts.apis.io/creatify/errors/creatify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/creatify-problem-types.yml
- group: design
  href: https://artifacts.apis.io/creatify/conformance/creatify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/creatify-conformance.yml
- group: agent
  href: https://artifacts.apis.io/creatify/llms/creatify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creatify-llms.txt
- group: other
  href: https://artifacts.apis.io/creatify/a2a/creatify-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/creatify-a2a.yml
- group: agent
  href: https://artifacts.apis.io/creatify/mcp/creatify-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/creatify-mcp.yml
- group: agent
  href: https://artifacts.apis.io/creatify/well-known/creatify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/creatify-well-known.yml
- group: other
  href: https://artifacts.apis.io/creatify/hosts/creatify-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/creatify-hosts.yml
- group: build
  href: https://artifacts.apis.io/creatify/integrations/creatify-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/creatify-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/creatify/vendors/creatify-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/creatify-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://creatify.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://help.creatify.ai/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.creatify.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://creatify.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://creatify.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://creatify.ai/auth/login
- group: docs
  title: ''
  type: APIReference
  url: https://docs.creatify.ai/api-reference/tool
- group: other
  href: https://artifacts.apis.io/creatify/capabilities/creatify-capability-edges.yml
  title: Creatify Business Capability Map
  type: X-CapabilityMap
  url: capabilities/creatify-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/creatify/agentic-access/creatify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/creatify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/creatify/authentication/creatify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/creatify-authentication.yml
- group: auth
  href: https://artifacts.apis.io/creatify/security/creatify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creatify-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/creatify-ai
- group: company
  title: ''
  type: Website
  url: https://creatify.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.creatify.ai
- group: commercial
  href: https://artifacts.apis.io/creatify/plans/creatify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creatify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/creatify/rate-limits/creatify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/creatify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/creatify/finops/creatify-finops.yml
  title: ''
  type: FinOps
  url: finops/creatify-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://creatify.ai/blog
coverage:
  checked: '2026-12-21'
  detail: OpenAPI spec URLs on the API host returned 404, and docs are rendered as markdown without a machine-readable spec.
  evidence:
  - status: 404
    url: https://api.creatify.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-11'
description: Creatify is an AI avatar and marketing-video generation platform that turns product URLs, scripts, images, and text into short-form video ads narrated by ultra-realistic AI avatars. The Creatify API (base https://api.creatify.ai/api, authenticated with X-API-ID / X-API-KEY headers) exposes AI Avatar (Lipsync v1/v2 and Aurora image-to-avatar), Link-to-Video, AI Shorts and Custom Template video generation, Text-to-Speech and voice cloning, a 1500+ Persona/avatar catalog, a voice catalog, and a music library. Generation is asynchronous - create a job, then poll the job by id or receive a webhook - with billing metered in credits.
finops:
- has_sources: true
  method: generated
  name: Creatify Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: creatify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/creatify.png
json_schemas:
- name: AudioJob
  property_count: 8
  slug: creatify-audio-job
- name: Link
  property_count: 6
  slug: creatify-link
- name: Persona
  property_count: 8
  slug: creatify-persona
- name: VideoJob
  property_count: 12
  slug: creatify-video-job
- name: Voice
  property_count: 6
  slug: creatify-voice
jsonld:
- class_count: 6
  name: Creatify Context
  property_count: 30
  slug: creatify-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.creatify.ai over HTTP.
  name: Creatify MCP Server
  slug: creatify
modified: '2026-07-11'
name: Creatify
nav: Providers
network: true
overview: 'Creatify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including AI Avatar API, AI Editing API, AI Shorts API, and 7 more. Tagged areas include AI Avatars, Video Generation, AI Video, Generative AI, and Marketing Video.


  The Creatify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Creatify''s developer surface includes changelog, support, pricing, API reference, authentication, documentation, engineering blog, and 27 more developer resources.'
plans:
- name: Creatify Plans Pricing
  plan_count: 6
  slug: creatify-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 4
  name: Creatify Rate Limits
  slug: creatify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Creatify API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 2
  slug: creatify-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.86
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 19.3
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 66.5
    developer_ergonomics: 37.8
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 27.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/creatify/creatify-2026-07-25T210659.png
security:
- kind: authentication
  name: Creatify Authentication
  slug: creatify-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Creatify Domain Security
  slug: creatify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: creatify-create-and-manage-ai-short
  slug: creatify-create-and-manage-ai-short
  url: https://artifacts.apis.io/creatify/skills/creatify-create-and-manage-ai-short.md
- name: creatify-link-to-video-render
  slug: creatify-link-to-video-render
  url: https://artifacts.apis.io/creatify/skills/creatify-link-to-video-render.md
- name: creatify-text-to-speech-generate
  slug: creatify-text-to-speech-generate
  url: https://artifacts.apis.io/creatify/skills/creatify-text-to-speech-generate.md
slug: creatify
tags:
- AI Avatars
- Video Generation
- AI Video
- Generative AI
- Marketing Video
- Text-to-Speech
- UGC Ads
- AI Avatar
website: https://creatify.ai
---
