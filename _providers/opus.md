---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Opus Agentic Access
  operation_count: 22
  slug: opus-agentic-access
  summary_line: 22 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The brand-templates API from Opus — 1 operation(s) for brand-templates.
  name: Opus Brand Templates API
  phrasing_intents:
  - id: BrandTemplateController_getTemplates
    intent: Search brand templates
    question: How do I find brand templates by keyword?
  phrasing_ops: 1
  slug: opus-brand-templates-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The censor-jobs API from Opus — 2 operation(s) for censor-jobs.
  name: Opus Censor Jobs API
  phrasing_intents:
  - id: CensorJobController_createCensorJob
    intent: Start censoring a clip
    question: How do I censor a clip in a project?
  - id: CensorJobController_getCensorJob
    intent: Check a clip censor job
    question: Has my clip censor job finished?
  phrasing_ops: 2
  slug: opus-censor-jobs-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The clip-project API from Opus — 3 operation(s) for clip-project.
  name: Opus Clip Project API
  phrasing_intents:
  - id: ClipProjectController_createClipProject
    intent: Create a clip project from a video
    question: How do I start a clip project from a YouTube or Google Drive video?
  - id: ClipProjectController_getClipProjectDetail
    intent: Get a clip project's details
    question: What are the details of a clip project I created?
  - id: ClipProjectController_updateClipProjectVisibility
    intent: Make a clip project public
    question: How do I make a clip project public so anyone can edit it?
  phrasing_ops: 3
  slug: opus-clip-project-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The collection API from Opus — 3 operation(s) for collection.
  name: Opus Collection API
  phrasing_intents:
  - id: CollectionController_delete
    intent: Delete a clip collection
    question: How do I delete a clip collection I no longer need?
  - id: CollectionController_create
    intent: Create a clip collection
    question: How do I create a new collection to group clips?
  - id: CollectionController_list
    intent: List clip collections
    question: Which clip collections belong to my account?
  - id: CollectionController_export
    intent: Export a clip collection
    question: How do I export all clips in a collection?
  phrasing_ops: 4
  slug: opus-collection-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The collection-content API from Opus — 2 operation(s) for collection-content.
  name: Opus Collection Content API
  phrasing_intents:
  - id: CollectionContentController_deleteCollectionContents
    intent: Remove a clip from a collection
    question: How do I take a clip out of a collection?
  - id: CollectionContentController_createCollectionContent
    intent: Add a clip to a collection
    question: How do I add a clip to a collection?
  phrasing_ops: 2
  slug: opus-collection-content-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The ExportableClip API from Opus — 1 operation(s) for exportableclip.
  name: Opus ExportableClip API
  phrasing_intents:
  - id: ExportableClipController_queryExportableClips
    intent: Find clips I can export
    question: Which clips in my project can I export?
  phrasing_ops: 1
  slug: opus-exportableclip-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The generative-jobs API from Opus — 2 operation(s) for generative-jobs.
  name: Opus Generative Jobs API
  phrasing_intents:
  - id: GenerativeJobController_createGenerativeJob
    intent: Generate thumbnails from a video
    question: How do I generate thumbnails from a video with a reference image?
  - id: GenerativeJobController_getGenerativeJob
    intent: Check a thumbnail generation job
    question: Has my thumbnail generation job finished?
  phrasing_ops: 2
  slug: opus-generative-jobs-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The social-posting API from Opus — 6 operation(s) for social-posting.
  name: Opus Social Posting API
  phrasing_intents:
  - id: SocialAccountController_getSocialAccounts
    intent: List connected social accounts
    question: Which social media accounts can I post clips to?
  - id: SocialCopyJobController_createSocialCopyJob
    intent: Generate social copy for a clip
    question: Can I get a social caption generated for a clip on a connected account?
  - id: SocialCopyJobController_getSocialCopyJob
    intent: Get generated social copy
    question: What caption was generated for a social copy job?
  - id: PostTaskController_createPostTask
    intent: Post a clip to a social account now
    question: Can I publish a clip to a connected social account right away?
  - id: PublishScheduleController_createPublishSchedule
    intent: Schedule a clip for later posting
    question: Can I schedule a clip to be posted at a future time?
  - id: PublishScheduleController_cancelPublishSchedule
    intent: Cancel a scheduled social post
    question: Can I cancel a social post I scheduled for later?
  phrasing_ops: 6
  slug: opus-social-posting-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The transcripts API from Opus — 1 operation(s) for transcripts.
  name: Opus Transcripts API
  phrasing_intents:
  - id: TranscriptController_getTranscript
    intent: Get a trimmed source-video transcript
    question: How do I get the trimmed transcript of a source video?
  phrasing_ops: 1
  slug: opus-transcripts-api
arazzos:
- description: Submit a long-form video, wait for clipping, list clips, and export a collection.
  name: OpusClip — clip a video and export clips
  slug: opus-clip-and-export
- description: Clip a video, generate social copy, and publish a clip to a connected social account.
  name: OpusClip — clip a video and publish to social
  slug: opus-clip-and-publish
artifact_total: 34
collections:
- collection_type: open
  name: Clip brand-templates API
  slug: open-opus-brand-templates-api
- collection_type: open
  name: Clip brand-templates censor-jobs API
  slug: open-opus-censor-jobs-api
- collection_type: open
  name: Clip brand-templates clip-project API
  slug: open-opus-clip-project-api
- collection_type: open
  name: Clip brand-templates collection API
  slug: open-opus-collection-api
- collection_type: open
  name: Clip brand-templates collection-content API
  slug: open-opus-collection-content-api
- collection_type: open
  name: Clip brand-templates enterprise API
  slug: open-opus-enterprise-api
- collection_type: open
  name: Clip brand-templates exportable-clips API
  slug: open-opus-exportable-clips-api
- collection_type: open
  name: Clip brand-templates ExportableClip API
  slug: open-opus-exportableclip-api
- collection_type: open
  name: Clip brand-templates generative-jobs API
  slug: open-opus-generative-jobs-api
- collection_type: open
  name: Clip brand-templates social-posting API
  slug: open-opus-social-posting-api
- collection_type: open
  name: Clip brand-templates transcripts API
  slug: open-opus-transcripts-api
common:
- group: other
  href: https://artifacts.apis.io/opus/capabilities/opus-capability-edges.yml
  title: Opus Business Capability Map
  type: CapabilityMap
  url: capabilities/opus-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/opus/plans/opus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opus-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/opus/overlays/opus-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opus-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/opus/agentic-access/opus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opus/security/opus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/opus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/opus/security/opus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opus/well-known/opus-security.txt
  title: ''
  type: Security
  url: well-known/opus-security.txt
- group: auth
  title: ''
  type: Compliance
  url: https://trust.opus.pro/
- group: auth
  href: https://artifacts.apis.io/opus/security/opus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opus-domain-security.yml
- group: design
  title: ''
  type: Webhooks
  url: https://help.opus.pro/api-reference/webhook
- group: company
  title: ''
  type: Website
  url: https://www.opus.pro/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.opus.pro/api-reference/overview
- group: docs
  title: ''
  type: Documentation
  url: https://help.opus.pro/api-reference/overview
- group: docs
  title: ''
  type: APIReference
  url: https://help.opus.pro/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://help.opus.pro/api-reference/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.opus.pro/contact-support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.opus.pro/
- group: company
  title: ''
  type: Blog
  url: https://www.opus.pro/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opus-pro
- group: commercial
  title: ''
  type: Pricing
  url: https://www.opus.pro/pricing
- group: start
  title: ''
  type: SignUp
  url: https://clip.opus.pro/dashboard
- group: start
  title: ''
  type: Login
  url: https://clip.opus.pro/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.opus.pro/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opus.pro/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opus.pro
- group: agent
  href: https://artifacts.apis.io/opus/mcp/opus-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opus-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/opus/llms/opus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opus-llms.txt
- group: build
  href: https://artifacts.apis.io/opus/packages/opus-packages.yml
  title: ''
  type: Packages
  url: packages/opus-packages.yml
- group: agent
  href: https://artifacts.apis.io/opus/well-known/opus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opus-well-known.yml
- group: auth
  href: https://artifacts.apis.io/opus/well-known/opus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opus-security.txt
- group: design
  href: https://artifacts.apis.io/opus/conventions/opus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opus-conventions.yml
- group: design
  href: https://artifacts.apis.io/opus/errors/opus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opus/lifecycle/opus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opus/data-model/opus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opus-data-model.yml
- group: design
  href: https://artifacts.apis.io/opus/conformance/opus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opus-conformance.yml
- group: start
  href: https://artifacts.apis.io/opus/sandbox/opus-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/opus-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/opus/conventions/opus-conventions.yml
  title: ''
  type: RateLimits
  url: conventions/opus-conventions.yml
- group: design
  href: https://artifacts.apis.io/opus/arazzo/opus-clip-and-export.yml
  title: Clip a video and export clips
  type: Arazzo
  url: arazzo/opus-clip-and-export.yml
- group: design
  href: https://artifacts.apis.io/opus/arazzo/opus-clip-and-publish.yml
  title: Clip a video and publish to social
  type: Arazzo
  url: arazzo/opus-clip-and-publish.yml
- group: other
  href: https://artifacts.apis.io/opus/ai-catalog/opus-ai-catalog.yml
  title: ''
  type: AICatalog
  url: ai-catalog/opus-ai-catalog.yml
- group: commercial
  href: https://artifacts.apis.io/opus/terms/opus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opus/privacy/opus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opus/eligibility/opus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/opus/ai-preferences/opus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/opus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/opus/data-license/opus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opus-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/opus-pro/opus-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/opus-pro/reel-runbook
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/opus-pro/video-perception
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/opus-pro/reelmakeeasy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/opus-pro/ai-producer-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/opus-pro/opusclip-video-tools
created: '2026-07-17'
description: OpusClip (Opus) is an AI video platform that turns long-form videos into short-form, viral clips and publishes them to social platforms. The OpusClip API lets developers submit a source video by URL or upload, create a clipping project, tune curation/import/render preferences, apply brand templates, retrieve exportable clips and transcripts, organize clips into collections, run censor and generative thumbnail jobs, and generate, publish, or schedule social posts to connected accounts. The API is REST over JSON at https://api.opus.pro, authenticated with a bearer API key, with HMAC-signed webhooks, page-based pagination, and a hosted MCP server plus an Agent Skill for agent-native access. API access is available on the Pro (Beta), Max, and Business plans.
finops:
- has_sources: true
  method: derived
  name: Opus Finops
  primary_unit: subscription
  service_category: ''
  slug: opus-finops
  template: false
image: https://cdn.prod.website-files.com/6388604483b03a9ecb34d695/6435197bfb1d6e486e04c37b_webclip.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.opus.pro over HTTP requiring OAuth.
  name: Opus MCP Server
  slug: opusclip
modified: '2026-07-20'
name: Opus
nav: Providers
network: true
overview: 'Opus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Brand Templates API, Censor Jobs API, Clip Project API, and 6 more. Tagged areas include Company, Frontier Tech, Video, Artificial Intelligence, and Video Editing.


  The Opus catalog on APIs.io includes 1 Spectral governance ruleset.


  Opus'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 45 more developer resources.'
plans:
- name: Opus Plans Pricing
  plan_count: 4
  slug: opus-plans-pricing
- name: Opus Price Estimates
  plan_count: 0
  slug: opus-price-estimates
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Opus API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 3
  slug: opus-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.72
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 45.7
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/opus/opus-2026-08-07T190821.png
security:
- kind: authentication
  name: Opus Authentication
  slug: opus-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Opus Domain Security
  slug: opus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Opus Vulnerability Disclosure
  slug: opus-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Opus Trust Center
  slug: opus-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: Clip a long video and export the best clips
  slug: opus-clip-and-export
  url: https://artifacts.apis.io/opus/skills/opus-clip-and-export.md
- name: Clip a video and publish it to social accounts
  slug: opus-clip-and-publish-social
  url: https://artifacts.apis.io/opus/skills/opus-clip-and-publish-social.md
slug: opus
tags:
- Company
- Frontier Tech
- Video
- Artificial Intelligence
- Video Editing
- Short-Form Video
- Content Creation
- Social Media
- Media
- Agents
website: https://www.opus.pro/
---
