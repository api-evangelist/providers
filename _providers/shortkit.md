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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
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
  score: 32.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.shortkit.dev/v1
  baseurl_source: declared
  description: How ad slots are interleaved into the feed.
  name: ShortKit Ad Configuration API
  phrasing_intents:
  - id: getAdConfig
    intent: Get the ad configuration
    question: What ad frequency and offset are currently set for my feed?
  - id: updateAdConfig
    intent: Update the ad configuration
    question: How do I change the ad frequency or first-ad offset?
  phrasing_ops: 2
  slug: shortkit-ad-configuration-api
- baseURL: https://api.shortkit.dev/v1
  baseurl_source: declared
  description: Events and metrics for user interaction with your content.
  name: ShortKit Analytics API
  phrasing_intents:
  - id: ingestEvents
    intent: Send client-side events to the SDK
    question: How does the client SDK send events to ShortKit?
  - id: listEvents
    intent: Explore recorded events
    question: What events have been recorded for a piece of content?
  - id: getMetric
    intent: Get a single metric value
    question: What is the current value of a metric?
  - id: getMetricTimeseries
    intent: Get a metric's value over time
    question: How has a metric trended over time?
  phrasing_ops: 4
  slug: shortkit-analytics-api
- baseURL: https://api.shortkit.dev/v1
  baseurl_source: declared
  description: Videos, image carousels, and video carousels in your feed.
  name: ShortKit Content API
  phrasing_intents:
  - id: listContent
    intent: List content items
    question: What content items are in a section?
  - id: uploadContent
    intent: Upload content with a signed upload URL
    question: How do I upload a video so I can attach it to a feed?
  - id: importContent
    intent: Import content from a source URL
    question: Can ShortKit fetch a video from a URL and process it for me?
  - id: getContentCount
    intent: Count video content records
    question: How many short videos are in my feed?
  - id: searchContent
    intent: Search content in the feed
    question: How do I find videos matching a keyword in my short-form feed?
  - id: getContent
    intent: Get a content item
    question: What are the details of one content item?
  - id: updateContent
    intent: Update a content item
    question: Can I change the title or description of a content item?
  - id: deleteContent
    intent: Delete a content item
    question: How do I remove a video from my feed?
  phrasing_ops: 8
  slug: shortkit-content-api
- baseURL: https://api.shortkit.dev/v1
  baseurl_source: declared
  description: Real-time broadcasts that appear in the feed alongside on-demand content.
  name: ShortKit Live Streams API
  phrasing_intents:
  - id: listLiveStreams
    intent: List live streams
    question: Which live streams are running right now?
  - id: createLiveStream
    intent: Create a live stream
    question: How do I start a new live stream?
  - id: getLiveStreamStatus
    intent: Check live stream status
    question: Is my live stream currently broadcasting?
  - id: getLiveStream
    intent: Get a live stream
    question: Can I see the details of one live stream?
  - id: deleteLiveStream
    intent: Delete a live stream
    question: How do I permanently delete a live stream?
  - id: endLiveStream
    intent: End a live stream
    question: How do I stop a live stream early?
  - id: createLiveStreamClips
    intent: Create clips from a live stream
    question: Can I cut out highlights from a live stream?
  phrasing_ops: 7
  slug: shortkit-live-streams-api
- baseURL: https://api.shortkit.dev/v1
  baseurl_source: declared
  description: Short polls injected between content items in the feed.
  name: ShortKit Surveys API
  phrasing_intents:
  - id: listSurveys
    intent: List surveys
    question: Which surveys have I created?
  - id: createSurvey
    intent: Create a survey
    question: How do I create a new survey with questions and options?
  - id: getSurvey
    intent: Get a survey
    question: What questions and options does a particular survey have?
  - id: updateSurvey
    intent: Update a survey
    question: Can I change the questions or options of an existing survey?
  - id: deleteSurvey
    intent: Delete a survey
    question: How do I delete a survey?
  - id: submitSurveyResponse
    intent: Submit a survey response
    question: How do end users submit answers to a survey?
  phrasing_ops: 6
  slug: shortkit-surveys-api
artifact_total: 19
asyncapis:
- description: ''
  name: Shortkit Webhooks
  slug: shortkit-webhooks
collections:
- collection_type: open
  name: ShortKit Ad Configuration API
  slug: open-shortkit-ad-configuration-api
- collection_type: open
  name: ShortKit Ad Configuration Analytics API
  slug: open-shortkit-analytics-api
- collection_type: open
  name: ShortKit Ad Configuration Content API
  slug: open-shortkit-content-api
- collection_type: open
  name: ShortKit Ad Configuration Live Streams API
  slug: open-shortkit-live-streams-api
- collection_type: open
  name: ShortKit Ad Configuration Surveys API
  slug: open-shortkit-surveys-api
common:
- group: commercial
  href: https://artifacts.apis.io/shortkit/plans/shortkit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shortkit-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/shortkit/capabilities/shortkit-capability-edges.yml
  title: ShortKit Business Capability Map
  type: CapabilityMap
  url: capabilities/shortkit-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/shortkit/overlays/shortkit-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shortkit-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/shortkit/security/shortkit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shortkit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shortkit.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.shortkit.dev
- group: docs
  title: ''
  type: Documentation
  url: https://www.shortkit.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.shortkit.dev/docs/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.shortkit.dev/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shortkit.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.shortkit.dev/blog
- group: start
  title: ''
  type: SignUp
  url: https://portal.shortkit.dev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shortkit.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shortkit.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shortkit
- group: build
  href: https://artifacts.apis.io/shortkit/packages/shortkit-packages.yml
  title: ''
  type: Packages
  url: packages/shortkit-packages.yml
- group: build
  href: https://artifacts.apis.io/shortkit/packages/shortkit-packages.yml
  title: ''
  type: SDKs
  url: packages/shortkit-packages.yml
- group: design
  href: https://artifacts.apis.io/shortkit/components/shortkit-components.yml
  title: ''
  type: Components
  url: components/shortkit-components.yml
- group: design
  href: https://artifacts.apis.io/shortkit/conventions/shortkit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shortkit-conventions.yml
- group: design
  href: https://artifacts.apis.io/shortkit/errors/shortkit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shortkit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shortkit/conformance/shortkit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shortkit-conformance.yml
- group: design
  href: https://artifacts.apis.io/shortkit/lifecycle/shortkit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shortkit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shortkit/data-model/shortkit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shortkit-data-model.yml
- group: design
  href: https://artifacts.apis.io/shortkit/asyncapi/shortkit-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shortkit-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/shortkit/mcp/shortkit-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/shortkit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shortkit/llms/shortkit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shortkit-llms.txt
- group: start
  href: https://artifacts.apis.io/shortkit/sandbox/shortkit-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shortkit-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/shortkit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/shortkit/terms/shortkit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shortkit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shortkit/privacy/shortkit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shortkit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shortkit/eligibility/shortkit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shortkit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shortkit/ai-preferences/shortkit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shortkit-ai-preferences.yml
created: '2026-07-17'
description: ShortKit is a Y Combinator-backed short-form vertical video platform that gives product teams a drop-in, TikTok-quality video experience without the infrastructure complexity. It ships native SDKs for iOS, Android, Flutter, React Native, Expo and Web alongside a REST API for managing content, direct uploads, live streams, in-feed surveys, analytics events and ad configuration. The platform handles adaptive-bitrate HLS transcoding, global CDN delivery across 300+ points of presence, automatic caption generation with language detection, protected/signed playback, and native ad insertion (Google Ad Manager / VAST / IMA). Developer docs are partner-gated but the Mintlify API reference and the iOS SDK are published openly on GitHub.
finops:
- has_sources: true
  method: derived
  name: ShortKit Finops
  primary_unit: ''
  service_category: ''
  slug: shortkit-finops
  template: true
image: https://www.shortkit.dev/icon.svg
layout: provider
modified: '2026-07-21'
name: ShortKit
nav: Providers
network: true
overview: 'ShortKit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Ad Configuration API, Analytics API, Content API, and 2 more. Tagged areas include Company, Video, Short-Form Video, Video SDK, and Streaming.


  The ShortKit catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ShortKit''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, sandbox, and 25 more developer resources.'
plans:
- name: ShortKit Plans Pricing
  plan_count: 2
  slug: shortkit-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: ShortKit API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: shortkit-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.73
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 58.8
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 46.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shortkit/shortkit-2026-08-17T081844.png
security:
- kind: authentication
  name: ShortKit Authentication
  slug: shortkit-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ShortKit Domain Security
  slug: shortkit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: shortkit-in-feed-survey
  slug: shortkit-in-feed-survey
  url: https://artifacts.apis.io/shortkit/skills/shortkit-in-feed-survey.md
- name: shortkit-live-stream
  slug: shortkit-live-stream
  url: https://artifacts.apis.io/shortkit/skills/shortkit-live-stream.md
- name: shortkit-upload-video
  slug: shortkit-upload-video
  url: https://artifacts.apis.io/shortkit/skills/shortkit-upload-video.md
slug: shortkit
tags:
- Company
- Video
- Short-Form Video
- Video SDK
- Streaming
- Live Streaming
- Content Delivery
- Analytics
- Advertising
- Y Combinator
website: https://www.shortkit.dev
---
