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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 0
  name: deapi-ai Agentic Access
  operation_count: 85
  slug: deapi-ai-agentic-access
  summary_line: 85 operations · 56 acting
api_count: 2
apis:
- baseURL: https://api.deapi.ai
  baseurl_source: declared
  description: Endpoints for client operations
  name: deapi-ai Client API
  phrasing_intents:
  - id: requestAud2Video
    intent: Generate a video from an audio file
    question: How do I turn a song into a music video with a prompt?
  - id: requestAud2VideoPrice
    intent: Estimate the cost of an audio-to-video generation
    question: How much would it cost to generate a video from a long audio clip?
  - id: requestAudioFile2Txt
    intent: Transcribe an uploaded audio file
    question: How do I get a transcript of an audio file I upload?
  - id: requestAudioFilePrice2Txt
    intent: Estimate the cost of transcribing an uploaded audio file
    question: How much would it cost to transcribe an audio file I upload?
  - id: requestAud2Txt
    intent: Transcribe a Twitter Spaces audio stream
    question: How do I transcribe a live Twitter Spaces audio stream?
  - id: requestPriceForAud2Text
    intent: Estimate the cost of a Twitter Spaces transcription
    question: How much would it cost to transcribe a Twitter Spaces audio stream?
  - id: clientBalance
    intent: Check my account balance
    question: How much money is left on my account?
  - id: requestImage2Image
    intent: Convert an image with image-to-image inference
    question: Can I get a variation of an existing image using img2img?
  phrasing_ops: 39
  slug: deapi-ai-client-api-api
- baseURL: https://api.deapi.ai
  baseurl_source: declared
  description: Current client endpoints (OpenAI-aligned noun-based paths)
  name: deapi-ai Client API v2 API
  phrasing_intents:
  - id: getAccountBalance
    intent: Check my account balance
    question: How much credit is left on my account?
  - id: getJob
    intent: Get a job's status and result
    question: Has my submitted inference job finished yet?
  - id: listModels
    intent: List models available to my account
    question: Which text-to-image and video models can I use with my account?
  - id: clientBoostPromptV2
    intent: Rewrite a prompt for a model
    question: Can I rewrite a prompt to get a better image from a model?
  - id: clientCalculateBoostPriceV2
    intent: Estimate how much a prompt boost costs
    question: How much would it cost to rewrite a prompt before generating an image?
  - id: syncVideoAudio
    intent: Generate a video from an audio track
    question: Can I make a video that matches a soundtrack I already have?
  - id: estimateVideoAudioSyncPrice
    intent: Estimate the price of an audio-to-video sync
    question: How much does it cost to sync an audio clip to a video?
  - id: estimateImageEditPrice
    intent: Estimate the cost of an image edit
    question: How much would it cost to edit an existing image with a prompt?
  phrasing_ops: 46
  slug: deapi-ai-client-api-v2-api
artifact_total: 18
asyncapis:
- description: ''
  name: Deapi Ai Webhooks
  slug: deapi-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/deapi-ai/capabilities/deapi-ai-capability-edges.yml
  title: deapi-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/deapi-ai-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/deapi-ai/well-known/deapi-ai-n8n-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deapi-ai-n8n-security.txt
- group: agent
  href: https://artifacts.apis.io/deapi-ai/agentic-access/deapi-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deapi-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/deapi-ai/rate-limits/deapi-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deapi-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/deapi-ai/rules/deapi-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/deapi-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/deapi-ai/json-ld/deapi-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deapi-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/deapi-ai/vocabulary/deapi-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deapi-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/deapi-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/deapi-ai/asyncapi/deapi-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/deapi-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/deapi-ai/data-model/deapi-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deapi-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/deapi-ai/authentication/deapi-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deapi-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/deapi-ai/errors/deapi-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deapi-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deapi-ai/conformance/deapi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deapi-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/deapi-ai/llms/deapi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deapi-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/deapi-ai/a2a/deapi-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/deapi-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/deapi-ai/mcp/deapi-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/deapi-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/deapi-ai/mcp/deapi-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deapi-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/deapi-ai/well-known/deapi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deapi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/deapi-ai/hosts/deapi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deapi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/deapi-ai/vendors/deapi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deapi-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.deapi.ai
- group: start
  title: ''
  type: Sandbox
  url: https://deapi.ai/playground
- group: operate
  title: ''
  type: ChangeLog
  url: https://deapi.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.deapi.ai/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.deapi.ai</code
- group: auth
  href: https://artifacts.apis.io/deapi-ai/security/deapi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deapi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deapi.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.deapi.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.deapi.ai/
- group: operate
  title: ''
  type: Support
  url: https://status.deapi.ai/
- group: company
  title: ''
  type: Blog
  url: https://deapi.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://deapi.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deapi.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deapi.ai/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.deapi.ai/register
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deapi-ai
- group: commercial
  href: https://artifacts.apis.io/deapi-ai/terms/deapi-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deapi-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deapi-ai/privacy/deapi-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deapi-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deapi-ai/eligibility/deapi-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deapi-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/deapi-ai/data-license/deapi-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deapi-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/deapi-ai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/deapi-ai/pi-deapi
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/deapi-ai/openclaw-deapi
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.deapi.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.deapi.ai/.well-known/skills/index.json
created: '2026-10-30'
description: deAPI provides a unified RESTful API that gives developers access to open-source generative AI models for image generation, text-to-speech, video transcription, and more. By routing requests through a decentralized GPU cloud, it offers fast, scalable inference at a fraction of typical costs. New users receive free credits, and pricing is usage‑based with transparent rates. The platform includes comprehensive documentation, SDKs, and a playground for quick experimentation.
image: https://deapi.ai/images/og/og-deapi.jpg
json_schemas:
- name: ClientDiffusionModelCollection
  property_count: 1
  slug: deapi-ai-client-diffusion-model-collection
- name: ClientInfoResource
  property_count: 1
  slug: deapi-ai-client-info-resource
- name: JobRequestResponseResource
  property_count: 1
  slug: deapi-ai-job-request-response-resource
- name: JobRequestStatusResource
  property_count: 1
  slug: deapi-ai-job-request-status-resource
jsonld:
- class_count: 26
  name: Deapi Ai Context
  property_count: 21
  slug: deapi-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.deapi.ai.
  name: deapi-ai MCP Server
  slug: deapi-ai-mcp-yml
modified: '2026-10-30'
name: deapi-ai
nav: Providers
network: true
overview: 'deapi-ai publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Client API and Client API v2 API. Tagged areas include Artificial Intelligence, Generative AI, Open Source, Image Generation, and Text-to-Speech.


  The deapi-ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  deapi-ai''s developer surface includes authentication, sandbox, changelog, getting-started guide, documentation, API reference, support, and 38 more developer resources.'
plans:
- name: deapi-ai Plans Pricing
  plan_count: 0
  slug: deapi-ai-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 7
  name: deapi-ai Rate Limits
  slug: deapi-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: deapi-ai API Rules
  rule_count: 68
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 9
  slug: deapi-ai-rules
score:
  band: strong
  composite: 64.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 17.9
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.69
  coverage:
    artifact_dirs: 46
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 79.0
    developer_ergonomics: 64.4
    discoverability: 85.0
    operational_transparency: 83.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deapi-ai/deapi-ai-2026-11-03T130356.png
security:
- kind: authentication
  name: deapi-ai Authentication
  slug: deapi-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: deapi-ai Domain Security
  slug: deapi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: audio-to-video
  slug: audio-to-video
  url: https://artifacts.apis.io/deapi-ai/skills/audio-to-video.md
- name: audio-transcription
  slug: audio-transcription
  url: https://artifacts.apis.io/deapi-ai/skills/audio-transcription.md
- name: image-to-video
  slug: image-to-video
  url: https://artifacts.apis.io/deapi-ai/skills/image-to-video.md
slug: deapi-ai
tags:
- Artificial Intelligence
- Generative AI
- Open Source
- Image Generation
- Text-to-Speech
- Video Transcription
website: https://deapi.ai/
---
