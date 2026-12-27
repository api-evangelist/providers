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
    agent_skills: platform
    agentic_access: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 10
apis:
- baseURL: https://v2.api.audio
  baseurl_source: declared
  description: The Content API from AudioStack — 2 operation(s) for content.
  name: AudioStack Content API
  phrasing_intents:
  - id: get_content_media
    intent: List media assets
    question: What media assets are available for my content?
  - id: post_content_script
    intent: Create a content script
    question: How do I create a script for a content module?
  phrasing_ops: 2
  slug: audiostack-content-api
- baseURL: https://v2.api.audio
  baseurl_source: declared
  description: The Creator API from AudioStack — 2 operation(s) for creator.
  name: AudioStack Creator API
  phrasing_intents:
  - id: post_creator_story
    intent: Submit a story for AI audio creation
    question: How do I get an AI narrator to read my story as longform audio?
  - id: get_creator_story_storyid
    intent: Check a story's audio creation status
    question: Has my submitted story finished being turned into audio?
  phrasing_ops: 2
  slug: audiostack-creator-api
- baseURL: https://v2.api.audio
  baseurl_source: declared
  description: The Analytics API from AudioStack — 1 operation(s) for analytics.
  name: AudioStack Analytics API
  phrasing_intents:
  - id: getAnalyticsUsage
    intent: Get audio usage for a date range
    question: How many audioforms were created between two dates?
  phrasing_ops: 1
  slug: audiostack-analytics-api
- baseURL: https://v2.api.audio
  baseurl_source: declared
  description: The Assets - Sound Effects API from AudioStack — 1 operation(s) for assets - sound effects.
  name: AudioStack Assets - Sound Effects API
  phrasing_intents:
  - id: postSoundEffectsQuery
    intent: Search the sound effects library
    question: How do I find a sound effect like footsteps in the library?
  phrasing_ops: 1
  slug: audiostack-assets-sound-effects-api
- baseURL: https://v2.api.audio
  baseurl_source: declared
  description: The Assets - Sound Templates API from AudioStack — 1 operation(s) for assets - sound templates.
  name: AudioStack Assets - Sound Templates API
  phrasing_intents:
  - id: postSoundTemplatesQuery
    intent: Search the music library for sound templates
    question: How do I find music templates that match a mood or genre?
  phrasing_ops: 1
  slug: audiostack-assets-sound-templates-api
- baseURL: https://v2.api.audio
  baseurl_source: declared
  description: The Assets - Voices API from AudioStack — 1 operation(s) for assets - voices.
  name: AudioStack Assets - Voices API
  phrasing_intents:
  - id: postVoicesQuery
    intent: Search the voice library
    question: How do I find a voice that sounds serious or professional?
  phrasing_ops: 1
  slug: audiostack-assets-voices-api
- baseURL: https://v2.api.audio
  baseurl_source: declared
  description: The Audioform API from AudioStack — 4 operation(s) for audioform.
  name: AudioStack Audioform API
  phrasing_intents:
  - id: process_request__post
    intent: Request an Audioform build
    question: How do I start building an Audioform from a prompt?
  - id: process_result__audioform_id__get
    intent: Get an Audioform build result
    question: Has my Audioform finished building yet?
  - id: create_batch_batches_post
    intent: Submit a batch of Audioforms
    question: Can I submit up to 1000 Audioforms in one request?
  - id: get_batch_batches__batch_id__get
    intent: Get an Audioform batch status
    question: Is my Audioform batch done processing?
  phrasing_ops: 4
  slug: audiostack-audioform-api
- baseURL: https://v2.api.audio
  baseurl_source: declared
  description: The Brief API from AudioStack — 1 operation(s) for brief.
  name: AudioStack Brief API
  phrasing_intents:
  - id: postCreativeBrief
    intent: Submit a creative brief for AI ad generation
    question: How do I get AI to write and produce audio ads from a brief?
  phrasing_ops: 1
  slug: audiostack-brief-api
- baseURL: https://v2.api.audio
  baseurl_source: declared
  description: The Health API from AudioStack — 2 operation(s) for health.
  name: AudioStack Health API
  phrasing_intents:
  - id: getHealth
    intent: Check API health and authentication
    question: Is the Audiostack API up and is my authentication working?
  - id: Alive
    intent: Check if the service is alive
    question: Is the service up right now?
  phrasing_ops: 2
  slug: audiostack-health-api
- baseURL: https://v2.api.audio
  baseurl_source: declared
  description: The Story API from AudioStack — 1 operation(s) for story.
  name: AudioStack Story API
  phrasing_intents:
  - id: postStory
    intent: Submit a longform audio story for creation
    question: How do I get AI to produce a longform audio podcast or audiobook from a script?
  - id: getStory
    intent: Check a longform audio story's status
    question: Has my longform audio story finished processing?
  phrasing_ops: 2
  slug: audiostack-story-api
artifact_total: 38
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://help.audiostack.ai/en/articles/14323269-instantcreative-sales-quick-start
- group: design
  href: https://artifacts.apis.io/audiostack/rules/audiostack-rules.yml
  title: ''
  type: Spectral
  url: rules/audiostack-rules.yml
- group: design
  href: https://artifacts.apis.io/audiostack/json-ld/audiostack-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/audiostack-context.jsonld
- group: design
  href: https://artifacts.apis.io/audiostack/vocabulary/audiostack-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/audiostack-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/audiostack/data-model/audiostack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/audiostack-data-model.yml
- group: operate
  href: https://artifacts.apis.io/audiostack/changelog/audiostack-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/audiostack-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://audiostack.ai/trust-security
- group: auth
  href: https://artifacts.apis.io/audiostack/authentication/audiostack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/audiostack-authentication.yml
- group: design
  href: https://artifacts.apis.io/audiostack/conformance/audiostack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/audiostack-conformance.yml
- group: agent
  href: https://artifacts.apis.io/audiostack/llms/audiostack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audiostack-llms.txt
- group: auth
  href: https://artifacts.apis.io/audiostack/well-known/audiostack-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/audiostack-help-security.txt
- group: agent
  href: https://artifacts.apis.io/audiostack/well-known/audiostack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/audiostack-well-known.yml
- group: other
  href: https://artifacts.apis.io/audiostack/hosts/audiostack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audiostack-hosts.yml
- group: other
  href: https://artifacts.apis.io/audiostack/vendors/audiostack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audiostack-vendors.yml
- group: build
  href: https://artifacts.apis.io/audiostack/packages/audiostack-packages.yml
  title: ''
  type: SDKs
  url: packages/audiostack-packages.yml
- group: build
  href: https://artifacts.apis.io/audiostack/packages/audiostack-packages.yml
  title: ''
  type: Packages
  url: packages/audiostack-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.audiostack.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.audiostack.ai/changelog
- group: auth
  href: https://artifacts.apis.io/audiostack/security/audiostack-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/audiostack-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/audiostack/security/audiostack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audiostack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audiostack.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://audiostack.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.audiostack.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.audiostack.ai/reference/quick-start
- group: operate
  title: ''
  type: Support
  url: https://help.audiostack.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://audiostack.ai/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audiostack.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audiostack.ai/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/audiostack/terms/audiostack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/audiostack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/audiostack/privacy/audiostack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/audiostack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/audiostack/compliance/audiostack-compliance.yml
  title: ''
  type: Attestations
  url: compliance/audiostack-compliance.yml
- group: other
  href: https://artifacts.apis.io/audiostack/eligibility/audiostack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/audiostack-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/audiostack/data-license/audiostack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/audiostack-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://docs.audiostack.ai/mcp
  - status: 403
    url: https://help.audiostack.ai/mcp
  - status: 200
    url: https://audiostack.ai
  reason: partner-login
  state: gated
created: '2026-10-13'
description: AudioStack provides an AI-driven audio production platform that automates creation of broadcast‑ready audio for agencies, brands, ad‑tech platforms, radio, and video producers. Leveraging a library of 2,600+ voices and over 1,000 sonic assets, it can generate hyper‑local ads at scale, delivering thousands of ads in days with up to 90% faster turnaround. The platform offers embeddable APIs for dynamic creative, story engine, and instant creative solutions, supporting personalized audio content across multiple channels.
json_schemas:
- name: AnalyticsUsageResponse
  property_count: 4
  slug: audiostack-analytics-usage-response
- name: Submit a new brief
  property_count: 3
  slug: audiostack-create-brief-from-body-request
- name: Use an already uploaded brief
  property_count: 3
  slug: audiostack-create-brief-from-file-request
- name: Create Brief Response
  property_count: 1
  slug: audiostack-create-brief-response
- name: Submit a new story
  property_count: 1
  slug: audiostack-create-story-from-body-request
- name: Create Story Response
  property_count: 1
  slug: audiostack-create-story-response
- name: GetAudioform202
  property_count: 2
  slug: audiostack-get-audioform202
- name: GetCreatorStoryStoryidResponse
  property_count: 2
  slug: audiostack-get-creator-story-storyid-response
- name: GetFailedBuildResponse
  property_count: 4
  slug: audiostack-get-failed-build-response
- name: Get Story Response
  property_count: 4
  slug: audiostack-get-story-response
- name: GetSuccessfulBuildResponse
  property_count: 4
  slug: audiostack-get-successful-build-response
- name: PostBatchSuccessResponse
  property_count: 4
  slug: audiostack-post-batch-success-response
- name: PostContentScriptRequest
  property_count: 4
  slug: audiostack-post-content-script-request
- name: PostCreatorStoryResponse
  property_count: 3
  slug: audiostack-post-creator-story-response
- name: PostRequestSchema
  property_count: 1
  slug: audiostack-post-request-schema
- name: PostSoundEffectsQueryRequest
  property_count: 7
  slug: audiostack-post-sound-effects-query-request
- name: PostSoundEffectsQueryResponse
  property_count: 2
  slug: audiostack-post-sound-effects-query-response
- name: PostSoundTemplatesQueryRequest
  property_count: 7
  slug: audiostack-post-sound-templates-query-request
- name: PostSoundTemplatesQueryResponse
  property_count: 2
  slug: audiostack-post-sound-templates-query-response
- name: PostSuccessResponse
  property_count: 4
  slug: audiostack-post-success-response
- name: PostVoicesQueryRequest
  property_count: 7
  slug: audiostack-post-voices-query-request
- name: PostVoicesQueryResponse
  property_count: 2
  slug: audiostack-post-voices-query-response
- name: Story Accepted Response
  property_count: 2
  slug: audiostack-story-accepted-response
jsonld:
- class_count: 3
  name: Audiostack Context
  property_count: 4
  slug: audiostack-context
layout: provider
modified: '2026-10-13'
name: AudioStack
nav: Providers
network: true
overview: 'AudioStack is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Content API, Creator API, Analytics API, and 7 more. Tagged areas include Company, Artificial Intelligence, Audio, Advertising, and Platform.


  The AudioStack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AudioStack''s developer surface includes getting-started guide, changelog, authentication, documentation, API reference, support, engineering blog, and 26 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: AudioStack API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: audiostack-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.93
  coverage:
    artifact_dirs: 31
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 59.3
    discoverability: 85.7
    operational_transparency: 42.9
  previous_composite: 55.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 27.3
      total: 11
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/audiostack/audiostack-2026-11-03T121317.png
security:
- kind: authentication
  name: AudioStack Authentication
  slug: audiostack-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AudioStack Domain Security
  slug: audiostack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AudioStack Trust Center
  slug: audiostack-trust-center
  summary_line: SOC 2, GDPR
slug: audiostack
tags:
- Company
- Artificial Intelligence
- Audio
- Advertising
- Platform
website: https://audiostack.ai
---
