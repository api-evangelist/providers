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
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 1
  name: Elai.io Agentic Access
  operation_count: 94
  slug: elaiio-agentic-access
  summary_line: 94 operations · 62 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: Read the workspace API configuration and rotate or revoke the token. Both write operations affect the credential you are calling with.
  name: Elai.io Account & API tokens API
  slug: elaiio-account-api-tokens-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: The avatar catalog, and submitting footage for a custom avatar.
  name: Elai.io Avatars API
  slug: elaiio-avatars-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: List the fonts uploaded to the workspace. Fonts are added in the web app's brand kit.
  name: Elai.io Fonts API
  slug: elaiio-fonts-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: Generate and rewrite slide speech with an LLM.
  name: Elai.io LLM API
  slug: elaiio-llm-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: 'The prompt-to-video flow: create an outline, generate chapters, script and quizzes, then build a video from it.'
  name: Elai.io Outline API
  slug: elaiio-outline-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: Generate and rewrite quiz questions with an LLM. Nothing is persisted — save the result onto a slide yourself.
  name: Elai.io Quiz API
  slug: elaiio-quiz-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: 'Turn a video into an MP4. Both render endpoints are fire-and-forget: a `200` means the job was queued, and failures arrive through the `video_error` webhook.'
  name: Elai.io Rendering API
  slug: elaiio-rendering-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: Build slides from text, HTML, a URL or a presentation.
  name: Elai.io Story API
  slug: elaiio-story-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: Read the private and public slide-template catalog.
  name: Elai.io Templates API
  slug: elaiio-templates-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: Organise the media library into folders. Distinct from the folders that organise videos.
  name: Elai.io Upload folders API
  slug: elaiio-upload-folders-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: 'The media library: images, video, audio and logos.'
  name: Elai.io Uploads API
  slug: elaiio-uploads-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: Workspace membership, and the identity your token resolves to.
  name: Elai.io Users API
  slug: elaiio-users-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: Create, read, update and delete videos, and read their exports, history and player payload.
  name: Elai.io Videos API
  slug: elaiio-videos-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: Named bundles of TTS settings bound to a voice, referenced from slides.
  name: Elai.io Voice customizations API
  slug: elaiio-voice-customizations-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: The voice catalog, custom voices, and speech synthesis for previewing.
  name: Elai.io Voices API
  slug: elaiio-voices-api
- baseURL: https://apis.elai.io/api/v1
  baseurl_source: declared
  description: Subscribe to `video_ready` and `video_error` callbacks, and set the HMAC signing secret.
  name: Elai.io Webhooks API
  slug: elaiio-webhooks-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/elaiio/capabilities/elaiio-capability-edges.yml
  title: Elai.io Business Capability Map
  type: CapabilityMap
  url: capabilities/elaiio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/elaiio/agentic-access/elaiio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elaiio-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/elaiio/plans/elaiio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elaiio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/elaiio/rules/elaiio-rules.yml
  title: ''
  type: Spectral
  url: rules/elaiio-rules.yml
- group: design
  href: https://artifacts.apis.io/elaiio/json-ld/elaiio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/elaiio-context.jsonld
- group: design
  href: https://artifacts.apis.io/elaiio/vocabulary/elaiio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/elaiio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/elaiio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/elaiio/data-model/elaiio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elaiio-data-model.yml
- group: design
  href: https://artifacts.apis.io/elaiio/errors/elaiio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elaiio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/elaiio/conformance/elaiio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elaiio-conformance.yml
- group: other
  href: https://artifacts.apis.io/elaiio/hosts/elaiio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elaiio-hosts.yml
- group: other
  href: https://artifacts.apis.io/elaiio/vendors/elaiio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elaiio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elai.io/terms-of-service/
- group: company
  title: ''
  type: Blog
  url: https://elai.io/blog/
- group: auth
  href: https://artifacts.apis.io/elaiio/authentication/elaiio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elaiio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/elaiio/security/elaiio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elaiio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elai.io
- group: company
  title: ''
  type: AboutUs
  url: https://elai.io/about-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://elai.io/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://elai.readme.io/reference/getting-started-with-your-api
created: '2026-11-30'
description: Elai.io is an AI video generation platform founded in 2021 with Ukrainian roots. It offers a suite of tools including custom avatars, voice cloning, and automated translations, enabling users to create personalized videos at scale for learning, sales, and corporate communications. Trusted by over 2000 companies worldwide, Elai.io focuses on integrity, diversity, and customer success.
image: https://elai.io/wp-content/uploads/2025/07/medal__8_.png
json_schemas:
- name: Avatar
  property_count: 8
  slug: elaiio-avatar
- name: CurrentUser
  property_count: 9
  slug: elaiio-current-user
- name: LessonTemplateDetail
  property_count: 13
  slug: elaiio-lesson-template-detail
- name: LessonTemplateSummary
  property_count: 8
  slug: elaiio-lesson-template-summary
- name: Video
  property_count: 20
  slug: elaiio-video
- name: VoiceCustomization
  property_count: 13
  slug: elaiio-voice-customization
jsonld:
- class_count: 24
  name: Elaiio Context
  property_count: 104
  slug: elaiio-context
layout: provider
modified: '2026-11-30'
name: Elai.io
nav: Providers
network: true
overview: 'Elai.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account & API tokens API, Avatars API, Fonts API, and 13 more. Tagged areas include Artificial Intelligence, Video Generation, Automation, Education, and Sales.


  The Elai.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Elai.io''s developer surface includes engineering blog, authentication, pricing, documentation, and 16 more developer resources.'
plans:
- name: Elai.io Plans Pricing
  plan_count: 4
  slug: elaiio-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Elai.io API Rules
  rule_count: 60
  severity_counts:
    error: 39
    hint: 0
    info: 6
    warn: 15
  slug: elaiio-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.4
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.46
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 80.8
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Elai.io Authentication
  slug: elaiio-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Elai.io Domain Security
  slug: elaiio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: elaiio-create-video-from-pptx
  slug: elaiio-create-video-from-pptx
  url: https://artifacts.apis.io/elaiio/skills/elaiio-create-video-from-pptx.md
- name: elaiio-manage-users
  slug: elaiio-manage-users
  url: https://artifacts.apis.io/elaiio/skills/elaiio-manage-users.md
- name: elaiio-webhook-subscription
  slug: elaiio-webhook-subscription
  url: https://artifacts.apis.io/elaiio/skills/elaiio-webhook-subscription.md
slug: elaiio
tags:
- Artificial Intelligence
- Video Generation
- Automation
- Education
- Sales
website: https://elai.io
---
