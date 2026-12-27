---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: D-ID Agentic Access
  operation_count: 32
  slug: d-id-agentic-access
  summary_line: 32 operations · 16 acting
api_count: 2
apis:
- baseURL: https://api.d-id.com
  baseurl_source: declared
  description: Create and manage AI agent definitions
  name: D-ID Agents API
  slug: d-id-agents-api
- baseURL: https://api.d-id.com
  baseurl_source: declared
  description: Send messages and receive responses in an agent chat
  name: D-ID Chat API
  slug: d-id-chat-api
- baseURL: https://api.d-id.com
  baseurl_source: declared
  description: Retrieve account credit balance
  name: D-ID Credits API
  slug: d-id-credits-api
- baseURL: https://api.d-id.com
  baseurl_source: declared
  description: Manage knowledge bases and documents for RAG
  name: D-ID Knowledge API
  slug: d-id-knowledge-api
- baseURL: https://api.d-id.com
  baseurl_source: declared
  description: Manage real-time streaming sessions for agents
  name: D-ID Sessions API
  slug: d-id-sessions-api
- baseURL: https://api.d-id.com
  baseurl_source: declared
  description: Generate AI talking-head videos (V2 Photo / V3 Pro avatars)
  name: D-ID Talks API
  slug: d-id-talks-api
- baseURL: https://api.d-id.com
  baseurl_source: declared
  description: API for translating existing videos into 100+ languages using AI-driven speech translation, voice cloning, and lip-sync technology. Enables brands and content creators to localize video content at sca
  name: D-ID Translations API
  slug: d-id-translations-api
- baseURL: https://api.d-id.com
  baseurl_source: declared
  description: Generate V4 Expressive full-HD avatar videos
  name: D-ID Videos V4 API
  slug: d-id-videos-v4-api
- baseURL: https://api.d-id.com
  baseurl_source: declared
  description: List available TTS voices
  name: D-ID Voices API
  slug: d-id-voices-api
artifact_total: 41
collections:
- collection_type: postman
  name: D-ID Agents API
  slug: postman-d-id-agents-api
- collection_type: postman
  name: D-ID Agents Chat API
  slug: postman-d-id-chat-api
- collection_type: postman
  name: D-ID Agents Credits API
  slug: postman-d-id-credits-api
- collection_type: postman
  name: D-ID Agents Knowledge API
  slug: postman-d-id-knowledge-api
- collection_type: postman
  name: D-ID Agents Sessions API
  slug: postman-d-id-sessions-api
- collection_type: postman
  name: D-ID Agents Talks API
  slug: postman-d-id-talks-api
- collection_type: postman
  name: D-ID Agents Translations API
  slug: postman-d-id-translations-api
- collection_type: postman
  name: D-ID Agents Videos V4 API
  slug: postman-d-id-videos-v4-api
- collection_type: postman
  name: D-ID Agents Voices API
  slug: postman-d-id-voices-api
- collection_type: open
  name: D-ID Agents API
  slug: open-d-id-agents-api
- collection_type: open
  name: D-ID Agents Chat API
  slug: open-d-id-chat-api
- collection_type: open
  name: D-ID Agents Credits API
  slug: open-d-id-credits-api
- collection_type: open
  name: D-ID Agents Knowledge API
  slug: open-d-id-knowledge-api
- collection_type: open
  name: D-ID Agents Sessions API
  slug: open-d-id-sessions-api
- collection_type: open
  name: D-ID Agents Talks API
  slug: open-d-id-talks-api
- collection_type: open
  name: D-ID Agents Translations API
  slug: open-d-id-translations-api
- collection_type: open
  name: D-ID Agents Videos V4 API
  slug: open-d-id-videos-v4-api
- collection_type: open
  name: D-ID Agents Voices API
  slug: open-d-id-voices-api
common:
- group: other
  href: https://artifacts.apis.io/d-id/capabilities/d-id-capability-edges.yml
  title: D-ID Business Capability Map
  type: CapabilityMap
  url: capabilities/d-id-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/d-id/overview
- group: agent
  href: https://artifacts.apis.io/d-id/agentic-access/d-id-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/d-id-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/d-id/security/d-id-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/d-id-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/d-id/security/d-id-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/d-id-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/d-id/authentication/d-id-authentication.yml
  title: ''
  type: Authentication
  url: authentication/d-id-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.d-id.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.d-id.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.d-id.com/reference/get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/de-id
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deidentification
- group: other
  title: ''
  type: X
  url: https://twitter.com/D_ID_
- group: company
  title: ''
  type: Blog
  url: https://www.d-id.com/blog
- group: company
  title: ''
  type: APICategoryBlog
  url: https://www.d-id.com/blog/category/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.d-id.com/pricing/api/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.d-id.com
- group: commercial
  href: https://artifacts.apis.io/d-id/plans/d-id-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/d-id-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/d-id/rate-limits/d-id-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/d-id-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/d-id/finops/d-id-finops.yml
  title: ''
  type: FinOps
  url: finops/d-id-finops.yml
- group: design
  href: https://artifacts.apis.io/d-id/vocabulary/d-id-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/d-id-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/d-id/json-ld/d-id-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/d-id-context.jsonld
- group: other
  href: https://artifacts.apis.io/d-id/compliance/d-id-compliance.yml
  title: ''
  type: Attestations
  url: compliance/d-id-compliance.yml
created: '2026-06-12'
description: D-ID is an AI-powered platform for generating talking-head videos and interactive digital human experiences from still photos, text scripts, and audio narration. Developers can access REST APIs to produce pre-rendered talking avatar videos, perform real-time streaming agent conversations via WebRTC, translate videos into 100+ languages with voice cloning and lip-sync, and create custom AI agents backed by LLMs and RAG knowledge bases. The platform has generated over 150 million videos and supports parallel processing of tens of thousands of simultaneous API requests. D-ID serves use cases ranging from enterprise training and customer service to personalized marketing campaigns and language learning applications.
examples:
- key_count: 4
  name: D-ID Create Agent Example
  slug: d-id-create-agent-example
- key_count: 4
  name: D-ID Create Talk Example
  slug: d-id-create-talk-example
- key_count: 4
  name: D-ID Create Translation Example
  slug: d-id-create-translation-example
finops:
- has_sources: false
  method: generated
  name: D-ID Finops
  primary_unit: ''
  service_category: ''
  slug: d-id-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/d-id.png
json_schemas:
- name: D-ID Agent
  property_count: 13
  slug: d-id-agent
- name: D-ID Talk
  property_count: 15
  slug: d-id-talk
jsonld:
- class_count: 13
  name: D Id Context
  property_count: 35
  slug: d-id-context
layout: provider
modified: '2026-06-12'
name: D-ID
nav: Providers
network: true
overview: 'D-ID publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Chat API, Credits API, and 6 more. Tagged areas include Avatars, DID, AI Video, Digital Humans, and Talking Head.


  The D-ID catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  D-ID''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: D-ID Plans Pricing
  plan_count: 5
  slug: d-id-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: D-ID Rate Limits
  slug: d-id-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: D-ID — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: d-id-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 17.9
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 0.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 23.5
    contract_quality: 78.4
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 42.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/d-id/d-id-2026-06-20T175418.png
security:
- kind: authentication
  name: D-ID Authentication
  slug: d-id-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: D-ID Domain Security
  slug: d-id-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: D-ID Trust Center
  slug: d-id-trust-center
  summary_line: GDPR
slug: d-id
tags:
- Avatars
- DID
- AI Video
- Digital Humans
- Talking Head
- Generative AI
- Video Generation
- Real-Time Streaming
- Video Translation
- Voice Cloning
website: https://www.d-id.com
---
