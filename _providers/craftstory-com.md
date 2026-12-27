---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: CraftStory Agentic Access
  operation_count: 86
  slug: craftstory-com-agentic-access
  summary_line: 86 operations · 44 acting
api_count: 2
apis:
- baseURL: https://api.craftstory.com/api/v1
  baseurl_source: declared
  description: The audio API from CraftStory — 3 operation(s) for audio.
  name: CraftStory Audio API
  slug: craftstory-com-audio-api
- baseURL: https://api.craftstory.com/api/v1
  baseurl_source: declared
  description: The craftstory-2 API from CraftStory — 10 operation(s) for craftstory-2.
  name: CraftStory Craftstory 2 API
  slug: craftstory-com-craftstory-2-api
- baseURL: https://api.craftstory.com/api/v1
  baseurl_source: declared
  description: The flux-3-max API from CraftStory — 5 operation(s) for flux-3-max.
  name: CraftStory Flux 3 Max API
  slug: craftstory-com-flux-3-max-api
- baseURL: https://api.craftstory.com/api/v1
  baseurl_source: declared
  description: The flux-3-video API from CraftStory — 5 operation(s) for flux-3-video.
  name: CraftStory Flux 3 Video API
  slug: craftstory-com-flux-3-video-api
- baseURL: https://api.craftstory.com/api/v1
  baseurl_source: declared
  description: The gemini-omni-flash API from CraftStory — 5 operation(s) for gemini-omni-flash.
  name: CraftStory Gemini Omni Flash API
  slug: craftstory-com-gemini-omni-flash-api
- baseURL: https://api.craftstory.com/api/v1
  baseurl_source: declared
  description: The heygen-video API from CraftStory — 5 operation(s) for heygen-video.
  name: CraftStory Heygen Video API
  slug: craftstory-com-heygen-video-api
- baseURL: https://api.craftstory.com/api/v1
  baseurl_source: declared
  description: The images API from CraftStory — 3 operation(s) for images.
  name: CraftStory Images API
  slug: craftstory-com-images-api
- baseURL: https://api.craftstory.com/api/v1
  baseurl_source: declared
  description: The minimax-h3 API from CraftStory — 7 operation(s) for minimax-h3.
  name: CraftStory Minimax H3 API
  slug: craftstory-com-minimax-h3-api
- baseURL: https://api.craftstory.com/api/v1
  baseurl_source: declared
  description: The minimax-h3-max API from CraftStory — 5 operation(s) for minimax-h3-max.
  name: CraftStory Minimax H3 Max API
  slug: craftstory-com-minimax-h3-max-api
- baseURL: https://api.craftstory.com/api/v1
  baseurl_source: declared
  description: The models API from CraftStory — 1 operation(s) for models.
  name: CraftStory Models API
  slug: craftstory-com-models-api
- baseURL: https://api.craftstory.com/api/v1
  baseurl_source: declared
  description: The music API from CraftStory — 3 operation(s) for music.
  name: CraftStory Music API
  slug: craftstory-com-music-api
- baseURL: https://api.craftstory.com/api/v1
  baseurl_source: declared
  description: The seedance API from CraftStory — 5 operation(s) for seedance.
  name: CraftStory Seedance API
  slug: craftstory-com-seedance-api
- baseURL: https://api.craftstory.com/api/v1
  baseurl_source: declared
  description: The sound-effects API from CraftStory — 3 operation(s) for sound-effects.
  name: CraftStory Sound Effects API
  slug: craftstory-com-sound-effects-api
- baseURL: https://api.craftstory.com/api/v1
  baseurl_source: declared
  description: The uploads API from CraftStory — 2 operation(s) for uploads.
  name: CraftStory Uploads API
  slug: craftstory-com-uploads-api
artifact_total: 43
common:
- group: other
  href: https://artifacts.apis.io/craftstory-com/capabilities/craftstory-com-capability-edges.yml
  title: CraftStory Business Capability Map
  type: CapabilityMap
  url: capabilities/craftstory-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/craftstory-com/agentic-access/craftstory-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/craftstory-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/craftstory-com/rate-limits/craftstory-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/craftstory-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/craftstory-com/plans/craftstory-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/craftstory-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/craftstory-com/rules/craftstory-com-rules.yml
  title: ''
  type: Spectral
  url: rules/craftstory-com-rules.yml
- group: design
  href: https://artifacts.apis.io/craftstory-com/json-ld/craftstory-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/craftstory-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/craftstory-com/vocabulary/craftstory-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/craftstory-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/craftstory-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/craftstory-com/data-model/craftstory-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/craftstory-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/craftstory-com/conventions/craftstory-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/craftstory-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/craftstory-com/security/craftstory-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/craftstory-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/craftstory-com/lifecycle/craftstory-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/craftstory-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/craftstory-com/errors/craftstory-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/craftstory-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/craftstory-com/conformance/craftstory-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/craftstory-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/craftstory-com/overlays/craftstory-com-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/craftstory-com-agent-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/craftstory-com/llms/craftstory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/craftstory-com-llms.txt
- group: build
  href: https://artifacts.apis.io/craftstory-com/mcp/craftstory-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/craftstory-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/craftstory-com/well-known/craftstory-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/craftstory-com-security.txt
- group: agent
  href: https://artifacts.apis.io/craftstory-com/well-known/craftstory-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/craftstory-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/craftstory-com/hosts/craftstory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/craftstory-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/craftstory-com/integrations/craftstory-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/craftstory-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/craftstory-com/packages/craftstory-com-packages.yml
  title: ''
  type: SDKs
  url: packages/craftstory-com-packages.yml
- group: build
  href: https://artifacts.apis.io/craftstory-com/packages/craftstory-com-packages.yml
  title: ''
  type: Packages
  url: packages/craftstory-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/craftstory-com/authentication/craftstory-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/craftstory-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/craftstory-com/security/craftstory-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/craftstory-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/craftstory-com/security/craftstory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craftstory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://craftstory.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://craftstory.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://api.craftstory.com/api/v1/docs/public/
- group: docs
  title: ''
  type: APIReference
  url: https://api.craftstory.com/api/v1/docs/public/
- group: build
  title: ''
  type: CodeSamples
  url: https://api.craftstory.com/api/v1/docs/samples/curl/
- group: agent
  title: ''
  type: MCPServer
  url: https://craftstory.com/mcp/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/itseez3d
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/itseez3d/craftstory-mcp
- group: company
  title: ''
  type: Blog
  url: https://craftstory.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://craftstory.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://craftstory.com/contacts/
- group: start
  title: ''
  type: SignUp
  url: https://app.craftstory.com/
- group: company
  title: ''
  type: AboutUs
  url: https://craftstory.com/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://craftstory.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://craftstory.com/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/craftstoryai
- group: other
  title: ''
  type: X
  url: https://x.com/craftstoryai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@craftstoryai
- group: commercial
  href: https://artifacts.apis.io/craftstory-com/terms/craftstory-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/craftstory-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/craftstory-com/privacy/craftstory-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/craftstory-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/craftstory-com/eligibility/craftstory-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/craftstory-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/craftstory-com/ai-preferences/craftstory-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/craftstory-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/craftstory-com/data-license/craftstory-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/craftstory-com-data-license.yml
created: '2026-11-04'
description: CraftStory is an AI video platform that turns a single photo into a hyper-realistic talking video, with consistent AI personalities, expressive emotions, natural gestures and lip-sync, 30+ languages and videos up to 30 minutes long. It is used for UGC ads, personalized outreach, training and marketing content. Founded by the developers of the OpenCV library and operated by Itseez3D, Inc., CraftStory offers a public REST API with an OpenAPI (Swagger) schema at api.craftstory.com and an MCP server (@craftstory/mcp) for Claude, Cursor and other AI agents. Plans start at $14/month.
image: https://craftstory.com/og-image.png
json_schemas:
- name: AudioClipCreate
  property_count: 9
  slug: craftstory-com-audio-clip-create
- name: AudioClip
  property_count: 15
  slug: craftstory-com-audio-clip
- name: AudioClipStatus
  property_count: 5
  slug: craftstory-com-audio-clip-status
- name: CraftStory2Create
  property_count: 12
  slug: craftstory-com-craft-story2-create
- name: CraftStory2
  property_count: 21
  slug: craftstory-com-craft-story2
- name: Image
  property_count: 14
  slug: craftstory-com-image
- name: MiniMaxH3AvatarCreate
  property_count: 9
  slug: craftstory-com-mini-max-h3-avatar-create
- name: MiniMaxH3
  property_count: 25
  slug: craftstory-com-mini-max-h3
- name: MusicCreate
  property_count: 6
  slug: craftstory-com-music-create
- name: Music
  property_count: 14
  slug: craftstory-com-music
- name: MusicStatus
  property_count: 5
  slug: craftstory-com-music-status
- name: Seedance
  property_count: 26
  slug: craftstory-com-seedance
- name: SoundEffectCreate
  property_count: 7
  slug: craftstory-com-sound-effect-create
- name: SoundEffect
  property_count: 15
  slug: craftstory-com-sound-effect
- name: SoundEffectStatus
  property_count: 5
  slug: craftstory-com-sound-effect-status
- name: UploadRequest
  property_count: 11
  slug: craftstory-com-upload-request
jsonld:
- class_count: 39
  name: Craftstory Com Context
  property_count: 88
  slug: craftstory-com-context
layout: provider
mcp_servers:
- description: ''
  name: CraftStory MCP Server
  slug: https-craftstory-com-mcp
modified: '2026-11-04'
name: CraftStory
nav: Providers
network: true
overview: 'CraftStory publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Audio API, Craftstory 2 API, Flux 3 Max API, and 11 more. Tagged areas include Company, AI Video, Video Generation, Avatars, and Generative AI.


  The CraftStory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CraftStory''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, support, signup flow, and 42 more developer resources.'
plans:
- name: CraftStory Plans Pricing
  plan_count: 6
  slug: craftstory-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: CraftStory Rate Limits
  slug: craftstory-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: CraftStory API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 4
  slug: craftstory-com-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 17.9
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.48
  coverage:
    artifact_dirs: 35
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CraftStory Authentication
  slug: craftstory-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CraftStory Domain Security
  slug: craftstory-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CraftStory Vulnerability Disclosure
  slug: craftstory-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: craftstory-generate-image
  slug: craftstory-com-generate-image
  url: https://artifacts.apis.io/craftstory-com/skills/craftstory-com-generate-image.md
- name: craftstory-music-and-sound-effects
  slug: craftstory-com-music-and-sound-effects
  url: https://artifacts.apis.io/craftstory-com/skills/craftstory-com-music-and-sound-effects.md
- name: craftstory-photo-to-video-clip
  slug: craftstory-com-photo-to-video-clip
  url: https://artifacts.apis.io/craftstory-com/skills/craftstory-com-photo-to-video-clip.md
- name: craftstory-talking-video-from-photo
  slug: craftstory-com-talking-video-from-photo
  url: https://artifacts.apis.io/craftstory-com/skills/craftstory-com-talking-video-from-photo.md
slug: craftstory-com
tags:
- Company
- AI Video
- Video Generation
- Avatars
- Generative AI
- Lip Sync
- MCP
website: https://craftstory.com/
---
