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
    agent_skills: partial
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Lightricks Agentic Access
  operation_count: 28
  slug: lightricks-agentic-access
  summary_line: 28 operations · 26 acting
api_count: 1
apis:
- baseURL: https://api.ltx.video
  baseurl_source: declared
  description: The asyncVideoGeneration API from Lightricks — 8 operation(s) for asyncvideogeneration.
  name: Lightricks Async Video Generation API
  phrasing_intents:
  - id: submit-text-to-video
    intent: Generate a video from a text prompt
    question: How do I turn a scene description into a video with matching audio?
  - id: submit-image-to-video
    intent: Animate a still image into a video
    question: How do I make a photo move with camera motion and audio?
  - id: submit-audio-to-video
    intent: Generate a video from an audio track
    question: How do I turn a dialogue or music track into a video?
  - id: submit-retake
    intent: Re-generate a section of an existing video
    question: How do I replace just the audio in part of a video without re-rendering the rest?
  - id: submit-extend
    intent: Extend a video at the beginning or end
    question: How do I add a few seconds to the end of a video with a continuation?
  - id: submit-video-to-video-hdr
    intent: Convert an SDR video to HDR
    question: How do I turn a standard dynamic range video into HDR for color grading?
  - id: submit-video-to-video-reframe
    intent: Reframe a video to a new resolution
    question: How do I change a video's aspect ratio by filling in the missing areas with generated content?
  - id: get-job-status
    intent: Check the status of an async video generation job
    question: Has my text-to-video generation finished yet?
  phrasing_ops: 8
  slug: lightricks-asyncvideogeneration-api
- baseURL: https://api.ltx.video
  baseurl_source: declared
  description: The upload API from Lightricks — 1 operation(s) for upload.
  name: Lightricks Upload API
  phrasing_intents:
  - id: create-upload
    intent: Get a signed URL for uploading media
    question: How do I upload a video or image file for video generation?
  phrasing_ops: 1
  slug: lightricks-upload-api
- baseURL: https://api.ltx.video
  baseurl_source: declared
  description: The Video Generation API from Lightricks — 5 operation(s) for video generation.
  name: Lightricks Video Generation API
  phrasing_intents:
  - id: text-to-video
    intent: Generate a video from a text prompt
    question: How do I turn a scene description into a video with matching audio?
  - id: image-to-video
    intent: Animate a still image into a video
    question: Can I make a photo move with camera motion and audio?
  - id: audio-to-video
    intent: Generate a video from an audio track
    question: Can I get visuals that sync to a music track or dialogue?
  - id: retake
    intent: Re-generate a section of an existing video
    question: Can I replace just the audio in part of a video without re-rendering the rest?
  - id: extend
    intent: Extend a video at the beginning or end
    question: Can I add more frames to the end of a video with a continuation?
  phrasing_ops: 5
  slug: lightricks-video-generation-api
artifact_total: 19
collections:
- collection_type: open
  name: API Reference asyncVideoGeneration API
  slug: open-lightricks-asyncvideogeneration-api
- collection_type: open
  name: API Reference asyncVideoGeneration upload API
  slug: open-lightricks-upload-api
- collection_type: open
  name: API Reference asyncVideoGeneration videoGeneration API
  slug: open-lightricks-videogeneration-api
common:
- group: other
  href: https://artifacts.apis.io/lightricks/capabilities/lightricks-capability-edges.yml
  title: Lightricks Business Capability Map
  type: CapabilityMap
  url: capabilities/lightricks-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/lightricks/plans/lightricks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lightricks-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lightricks/agentic-access/lightricks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lightricks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lightricks/security/lightricks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lightricks-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.lightricks.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ltx.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ltx.io/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ltx.io/api-documentation/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ltx.io/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://console.ltx.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.ltx.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.ltx.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://ltx.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lightricks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://static.lightricks.com/legal/terms-of-use.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://static.lightricks.com/legal/privacy-policy.pdf
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ltx.video/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.ltx.io/ltx-2-deprecation
- group: auth
  title: ''
  type: Compliance
  url: https://trust.lightricks.com/
- group: auth
  href: https://artifacts.apis.io/lightricks/authentication/lightricks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightricks-authentication.yml
- group: design
  href: https://artifacts.apis.io/lightricks/conventions/lightricks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lightricks-conventions.yml
- group: design
  href: https://artifacts.apis.io/lightricks/errors/lightricks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lightricks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lightricks/errors/lightricks-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/lightricks-error-codes.yml
- group: design
  href: https://artifacts.apis.io/lightricks/lifecycle/lightricks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lightricks-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lightricks/rate-limits/lightricks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lightricks-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/lightricks/packages/lightricks-packages.yml
  title: ''
  type: Packages
  url: packages/lightricks-packages.yml
- group: build
  href: https://artifacts.apis.io/lightricks/packages/lightricks-packages.yml
  title: ''
  type: SDKs
  url: packages/lightricks-packages.yml
- group: agent
  href: https://artifacts.apis.io/lightricks/mcp/lightricks-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lightricks-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lightricks/llms/lightricks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightricks-llms.txt
- group: agent
  href: https://artifacts.apis.io/lightricks/well-known/lightricks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightricks-well-known.yml
- group: other
  href: https://artifacts.apis.io/lightricks/well-known/lightricks-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/lightricks-api-catalog.json
- group: design
  href: https://artifacts.apis.io/lightricks/conformance/lightricks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightricks-conformance.yml
- group: design
  href: https://artifacts.apis.io/lightricks/data-model/lightricks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lightricks-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lightricks/security/lightricks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightricks-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lightricks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/lightricks/changelog/lightricks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lightricks-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://ltx.io/changelog
- group: other
  href: https://artifacts.apis.io/lightricks/overlays/lightricks-ltx-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lightricks-ltx-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lightricks/skills/lightricks-generate-video-from-text.md
  title: ''
  type: AgentSkill
  url: skills/lightricks-generate-video-from-text.md
- group: agent
  href: https://artifacts.apis.io/lightricks/skills/lightricks-animate-an-image.md
  title: ''
  type: AgentSkill
  url: skills/lightricks-animate-an-image.md
- group: agent
  href: https://artifacts.apis.io/lightricks/skills/lightricks-edit-an-existing-video.md
  title: ''
  type: AgentSkill
  url: skills/lightricks-edit-an-existing-video.md
- group: agent
  href: https://artifacts.apis.io/lightricks/skills/lightricks-upscale-and-reframe.md
  title: ''
  type: AgentSkill
  url: skills/lightricks-upscale-and-reframe.md
- group: commercial
  href: https://artifacts.apis.io/lightricks/terms/lightricks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lightricks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lightricks/privacy/lightricks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lightricks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lightricks/eligibility/lightricks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lightricks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lightricks/ai-preferences/lightricks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lightricks-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lightricks/LTX-2
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lightricks/LTX-Desktop
created: '2026-07-17'
description: Lightricks is a Jerusalem-based creative-technology company behind the Facetune, Photoleap and Videoleap consumer apps and the LTX generative video platform. Its developer-facing product is the LTX API at api.ltx.video, a video-generation API covering text-to-video, image-to-video, audio-to-video, retake, extend, HDR upscale and reframe, offered in synchronous (v1) and asynchronous job-based (v2) forms and billed per second of output. Lightricks also publishes the LTX-2 and LTX-Video open-weight models, a ComfyUI node set and a LoRA trainer on GitHub under Apache-2.0.
finops:
- has_sources: true
  method: derived
  name: Lightricks Finops
  primary_unit: second of output video
  service_category: ''
  slug: lightricks-finops
  template: false
image: https://avatars.githubusercontent.com/u/3170348?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at docs.ltx.io over HTTP; 1 tool listed.
  name: Lightricks MCP Server
  slug: ltx-docs
modified: '2026-07-19'
name: Lightricks
nav: Providers
network: true
overview: 'Lightricks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Async Video Generation API, Upload API, and Video Generation API. Tagged areas include Company, Consumer, Artificial Intelligence, Generative AI, and Video.


  The Lightricks catalog on APIs.io includes 1 Spectral governance ruleset.


  Lightricks'' developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, support, engineering blog, and 41 more developer resources.'
plans:
- name: Lightricks Plans Pricing
  plan_count: 11
  slug: lightricks-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Lightricks Rate Limits
  slug: lightricks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Lightricks API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 4
  slug: lightricks-rules
score:
  band: strong
  composite: 65.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 17.9
      score: 29.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.57
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 60.7
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 65.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lightricks/lightricks-2026-07-25T225127.png
security:
- kind: authentication
  name: Lightricks Authentication
  slug: lightricks-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lightricks Domain Security
  slug: lightricks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lightricks Trust Center
  slug: lightricks-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 4
skills:
- name: Animate an image into video with the LTX API
  slug: lightricks-animate-an-image
  url: https://artifacts.apis.io/lightricks/skills/lightricks-animate-an-image.md
- name: Retake and extend an existing video with the LTX API
  slug: lightricks-edit-an-existing-video
  url: https://artifacts.apis.io/lightricks/skills/lightricks-edit-an-existing-video.md
- name: Generate a video from a text prompt with the LTX API
  slug: lightricks-generate-video-from-text
  url: https://artifacts.apis.io/lightricks/skills/lightricks-generate-video-from-text.md
- name: Upscale a video to HDR and reframe it with the LTX API
  slug: lightricks-upscale-and-reframe
  url: https://artifacts.apis.io/lightricks/skills/lightricks-upscale-and-reframe.md
slug: lightricks
tags:
- Company
- Consumer
- Artificial Intelligence
- Generative AI
- Video
- Video Generation
- Media
- Machine Learning
- Creative Tools
website: https://www.lightricks.com/
---
