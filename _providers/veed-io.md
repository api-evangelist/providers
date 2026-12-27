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
  band_gated_from: agent-native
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: VEED Agentic Access
  operation_count: 20
  slug: veed-io-agentic-access
  summary_line: 20 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.veed.io
  baseurl_source: declared
  description: Remove background noise from speech, keeping quiet and distant words intact.
  name: VEED Clean Audio API
  slug: veed-io-clean-audio-api
- baseURL: https://api.veed.io
  baseurl_source: declared
  description: Translate the speech in a video into another language and lip-sync the speakers to it.
  name: VEED Dubbing API
  slug: veed-io-dubbing-api
- baseURL: https://api.veed.io
  baseurl_source: declared
  description: Turn an image and an audio track into a talking, lip-synced video.
  name: VEED Fabric 1.0 API
  slug: veed-io-fabric-1-0-api
- baseURL: https://api.veed.io
  baseurl_source: declared
  description: Re-sync an existing video to a new audio track.
  name: VEED Lipsync 2.0 API
  slug: veed-io-lipsync-2-0-api
- baseURL: https://api.veed.io
  baseurl_source: declared
  description: Turn a landscape video into a vertical 9:16 video that follows the action shot by shot, with optional captions.
  name: VEED Reframe API
  slug: veed-io-reframe-api
- baseURL: https://api.veed.io
  baseurl_source: declared
  description: Cut the background out of any video.
  name: VEED Video Background Removal API
  slug: veed-io-video-background-removal-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/veed-io/capabilities/veed-io-capability-edges.yml
  title: VEED Business Capability Map
  type: CapabilityMap
  url: capabilities/veed-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/veed-io/agentic-access/veed-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veed-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/veed-io/rules/veed-io-rules.yml
  title: ''
  type: Spectral
  url: rules/veed-io-rules.yml
- group: design
  href: https://artifacts.apis.io/veed-io/json-ld/veed-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/veed-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/veed-io/vocabulary/veed-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/veed-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/veed-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/veed-io/data-model/veed-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/veed-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/veed-io/conventions/veed-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/veed-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/veed-io/authentication/veed-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veed-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/veed-io/errors/veed-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/veed-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/veed-io/conformance/veed-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veed-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veed-io/llms/veed-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veed-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/veed-io/well-known/veed-io-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/veed-io-support-security.txt
- group: auth
  href: https://artifacts.apis.io/veed-io/well-known/veed-io-mobile-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/veed-io-mobile-support-security.txt
- group: agent
  href: https://artifacts.apis.io/veed-io/well-known/veed-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veed-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/veed-io/hosts/veed-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veed-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/veed-io/vendors/veed-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/veed-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/veed-io/packages/veed-io-packages.yml
  title: ''
  type: SDKs
  url: packages/veed-io-packages.yml
- group: build
  href: https://artifacts.apis.io/veed-io/packages/veed-io-packages.yml
  title: ''
  type: Packages
  url: packages/veed-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veed.io/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.veed.io/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.veed.io
- group: auth
  title: ''
  type: Security
  url: https://www.veed.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veed.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.veed.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.veed.io/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.veed.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://api.veed.io/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://help.veed.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.veed.io\\n-
- group: docs
  title: ''
  type: APIReference
  url: https://api.veed.io/reference
- group: auth
  href: https://artifacts.apis.io/veed-io/security/veed-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veed-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veed.io/
created: '2026-11-27'
description: VEED is an AI-powered video creation platform founded in 2018, enabling users to generate, edit, and customize videos, voices, avatars, and images from simple prompts. The service offers tools for text‑to‑video, AI avatars, subtitles, background removal, and more, targeting marketers, creators, and businesses worldwide. VEED operates globally with a focus on fast, browser‑based video production and has raised significant venture funding.
image: https://static-assets.veed.io/images/common/og_image_2026.jpg
json_schemas:
- name: CleanAudioInput
  property_count: 6
  slug: veed-io-clean-audio-input
- name: CleanAudioVideoInput
  property_count: 5
  slug: veed-io-clean-audio-video-input
- name: DubbingProInput
  property_count: 5
  slug: veed-io-dubbing-pro-input
- name: VideoBackgroundRemovalFastInput
  property_count: 5
  slug: veed-io-video-background-removal-fast-input
- name: VideoBackgroundRemovalGreenScreenInput
  property_count: 4
  slug: veed-io-video-background-removal-green-screen-input
- name: VideoBackgroundRemovalInput
  property_count: 5
  slug: veed-io-video-background-removal-input
jsonld:
- class_count: 42
  name: Veed Io Context
  property_count: 40
  slug: veed-io-context
layout: provider
modified: '2026-11-27'
name: VEED
nav: Providers
network: true
overview: 'VEED publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Clean Audio API, Dubbing API, Fabric 1.0 API, and 3 more. Tagged areas include Video, Artificial Intelligence, Creation, Platform, and Software-as-a-Service.


  The VEED catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VEED''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, API reference, and 26 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: VEED API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: veed-io-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.93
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
    contract_quality: 78.1
    developer_ergonomics: 50.6
    discoverability: 85.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VEED Authentication
  slug: veed-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VEED Domain Security
  slug: veed-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: clean-audio
  slug: veed-io-clean-audio
  url: https://artifacts.apis.io/veed-io/skills/veed-io-clean-audio.md
slug: veed-io
tags:
- Video
- Artificial Intelligence
- Creation
- Platform
- Software-as-a-Service
website: https://veed.io/
---
