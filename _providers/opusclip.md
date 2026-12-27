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
  - rate-limits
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 58.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: OpusClip Agentic Access
  operation_count: 22
  slug: opusclip-agentic-access
  summary_line: 22 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The brand-templates API from OpusClip — 1 operation(s) for brand-templates.
  name: OpusClip Brand Templates API
  phrasing_intents:
  - id: BrandTemplateController_getTemplates
    intent: Search brand templates
    question: How do I find brand templates by keyword?
  phrasing_ops: 1
  slug: opusclip-brand-templates-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The censor-jobs API from OpusClip — 2 operation(s) for censor-jobs.
  name: OpusClip Censor Jobs API
  phrasing_intents:
  - id: CensorJobController_createCensorJob
    intent: Start censoring a clip
    question: How do I censor a video clip for a project?
  - id: CensorJobController_getCensorJob
    intent: Check a censor job's status
    question: Has my clip censoring finished?
  phrasing_ops: 2
  slug: opusclip-censor-jobs-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The clip-project API from OpusClip — 3 operation(s) for clip-project.
  name: OpusClip Clip Project API
  phrasing_intents:
  - id: ClipProjectController_createClipProject
    intent: Create a clip project from a video
    question: How do I start a clip project from a YouTube or Google Drive video?
  - id: ClipProjectController_getClipProjectDetail
    intent: Get a clip project's details
    question: What are the details of a clip project I created?
  - id: ClipProjectController_updateClipProjectVisibility
    intent: Change a clip project's visibility
    question: How do I make a clip project public so anyone can edit it?
  phrasing_ops: 3
  slug: opusclip-clip-project-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The collection API from OpusClip — 3 operation(s) for collection.
  name: OpusClip Collection API
  phrasing_intents:
  - id: CollectionController_delete
    intent: Delete a collection
    question: How do I delete a collection I no longer need?
  - id: CollectionController_create
    intent: Create a collection
    question: How do I create a new collection?
  - id: CollectionController_list
    intent: List my collections
    question: Which collections belong to my account?
  - id: CollectionController_export
    intent: Export a collection
    question: How do I export all the clips in a collection?
  phrasing_ops: 4
  slug: opusclip-collection-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The collection-content API from OpusClip — 2 operation(s) for collection-content.
  name: OpusClip Collection Content API
  phrasing_intents:
  - id: CollectionContentController_deleteCollectionContents
    intent: Remove a clip from a collection
    question: How do I take a clip out of a collection?
  - id: CollectionContentController_createCollectionContent
    intent: Add a clip to a collection
    question: How do I add a clip to a collection?
  phrasing_ops: 2
  slug: opusclip-collection-content-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The ExportableClip API from OpusClip — 1 operation(s) for exportableclip.
  name: OpusClip ExportableClip API
  phrasing_intents:
  - id: ExportableClipController_queryExportableClips
    intent: Search exportable clips
    question: Which clips can I export from a project?
  phrasing_ops: 1
  slug: opusclip-exportableclip-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The generative-jobs API from OpusClip — 2 operation(s) for generative-jobs.
  name: OpusClip Generative Jobs API
  phrasing_intents:
  - id: GenerativeJobController_createGenerativeJob
    intent: Generate thumbnails from a video
    question: How do I generate thumbnails from a video URL?
  - id: GenerativeJobController_getGenerativeJob
    intent: Check a thumbnail generation job
    question: Has my thumbnail generation job finished?
  phrasing_ops: 2
  slug: opusclip-generative-jobs-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The social-posting API from OpusClip — 6 operation(s) for social-posting.
  name: OpusClip Social Posting API
  phrasing_intents:
  - id: SocialAccountController_getSocialAccounts
    intent: List connected social accounts
    question: Which social accounts are connected for posting clips?
  - id: SocialCopyJobController_createSocialCopyJob
    intent: Generate social copy for a clip
    question: Can I get a social media caption generated for a clip?
  - id: SocialCopyJobController_getSocialCopyJob
    intent: Get generated social copy
    question: What caption was generated for my social copy job?
  - id: PostTaskController_createPostTask
    intent: Post a clip to social media now
    question: Can I publish a clip to a social account right away?
  - id: PublishScheduleController_createPublishSchedule
    intent: Schedule a clip for later posting
    question: Can I schedule a clip to go out at a specific time?
  - id: PublishScheduleController_cancelPublishSchedule
    intent: Cancel a scheduled post
    question: Can I cancel a scheduled social post before it publishes?
  phrasing_ops: 6
  slug: opusclip-social-posting-api
- baseURL: https://api.opus.pro
  baseurl_source: declared
  description: The transcripts API from OpusClip — 1 operation(s) for transcripts.
  name: OpusClip Transcripts API
  phrasing_intents:
  - id: TranscriptController_getTranscript
    intent: Get a trimmed source-video transcript
    question: How do I get the trimmed transcript of a source video?
  phrasing_ops: 1
  slug: opusclip-transcripts-api
artifact_total: 31
asyncapis:
- description: ''
  name: Opusclip Webhooks
  slug: opusclip-webhooks
collections:
- collection_type: open
  name: Clip brand-templates API
  slug: open-opusclip-brand-templates-api
- collection_type: open
  name: Clip brand-templates censor-jobs API
  slug: open-opusclip-censor-jobs-api
- collection_type: open
  name: Clip brand-templates clip-project API
  slug: open-opusclip-clip-project-api
- collection_type: open
  name: Clip brand-templates collection API
  slug: open-opusclip-collection-api
- collection_type: open
  name: Clip brand-templates collection-content API
  slug: open-opusclip-collection-content-api
- collection_type: open
  name: Clip brand-templates enterprise API
  slug: open-opusclip-enterprise-api
- collection_type: open
  name: Clip brand-templates exportable-clips API
  slug: open-opusclip-exportable-clips-api
- collection_type: open
  name: Clip brand-templates ExportableClip API
  slug: open-opusclip-exportableclip-api
- collection_type: open
  name: Clip brand-templates generative-jobs API
  slug: open-opusclip-generative-jobs-api
- collection_type: open
  name: Clip brand-templates social-posting API
  slug: open-opusclip-social-posting-api
- collection_type: open
  name: Clip brand-templates transcripts API
  slug: open-opusclip-transcripts-api
common:
- group: commercial
  href: https://artifacts.apis.io/opusclip/plans/opusclip-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opusclip-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.opus.pro/
- group: other
  href: https://artifacts.apis.io/opusclip/capabilities/opusclip-capability-edges.yml
  title: OpusClip Business Capability Map
  type: CapabilityMap
  url: capabilities/opusclip-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/opusclip/overlays/opusclip-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opusclip-openapi-overlay.yaml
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
- group: company
  title: ''
  type: Blog
  url: https://www.opus.pro/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://opusclip.canny.io/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://opusclip.canny.io/feature-requests
- group: operate
  title: ''
  type: Support
  url: https://www.opus.pro/contact-support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.opus.pro/pricing
- group: start
  title: ''
  type: SignUp
  url: https://clip.opus.pro/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.opus.pro/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opus.pro/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opus-pro
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opus.pro
- group: design
  href: https://artifacts.apis.io/opusclip/lifecycle/opusclip-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opusclip-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/opusclip/changelog/opusclip-changelog.yml
  title: OpusClip Changelog (artifact)
  type: ChangeLog
  url: changelog/opusclip-changelog.yml
- group: auth
  href: https://artifacts.apis.io/opusclip/authentication/opusclip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opusclip-authentication.yml
- group: design
  href: https://artifacts.apis.io/opusclip/conventions/opusclip-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opusclip-conventions.yml
- group: operate
  href: https://artifacts.apis.io/opusclip/rate-limits/opusclip-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opusclip-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/opusclip/errors/opusclip-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opusclip-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opusclip/data-model/opusclip-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opusclip-data-model.yml
- group: design
  href: https://artifacts.apis.io/opusclip/conformance/opusclip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opusclip-conformance.yml
- group: design
  href: https://artifacts.apis.io/opusclip/asyncapi/opusclip-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/opusclip-webhooks.yml
- group: build
  href: https://artifacts.apis.io/opusclip/packages/opusclip-packages.yml
  title: ''
  type: Packages
  url: packages/opusclip-packages.yml
- group: build
  href: https://artifacts.apis.io/opusclip/cli/opusclip-cli.yml
  title: ''
  type: CLI
  url: cli/opusclip-cli.yml
- group: agent
  href: https://artifacts.apis.io/opusclip/mcp/opusclip-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opusclip-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opusclip/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/opusclip/agentic-access/opusclip-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opusclip-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/opusclip/llms/opusclip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opusclip-llms.txt
- group: agent
  href: https://artifacts.apis.io/opusclip/well-known/opusclip-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opusclip-well-known.yml
- group: auth
  href: https://artifacts.apis.io/opusclip/well-known/opusclip-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opusclip-security.txt
- group: auth
  href: https://artifacts.apis.io/opusclip/security/opusclip-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opusclip-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.opus.pro/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/opusclip/security/opusclip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opusclip-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/opusclip/terms/opusclip-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opusclip-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opusclip/privacy/opusclip-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opusclip-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opusclip/eligibility/opusclip-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opusclip-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/opusclip/ai-preferences/opusclip-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/opusclip-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/opusclip/data-license/opusclip-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opusclip-data-license.yml
created: '2026-07-17'
description: 'OpusClip (opus.pro), operated by Opusclip Inc. of Mountain View, California, is an AI video platform used by 16M+ creators and businesses. It spans two products: OpusClip, an AI video-clipping tool that turns long-form videos into viral short clips with animated captions, AI reframing, virality scoring, AI B-roll, and multi-platform scheduling; and Agent Opus, an end-to-end AI video agent. OpusClip ships a public REST "Clip API" (https://api.opus.pro) authenticated with Bearer API keys, a hosted MCP server exposing 26 tools, a bundled CLI, a published Agent Skill, webhooks signed with HMAC-SHA256, an OpenAPI 3.0 spec, llms.txt, and security.txt. API access requires an Enterprise, Pro (Beta), or Max plan.'
finops:
- has_sources: true
  method: derived
  name: OpusClip Finops
  primary_unit: account
  service_category: ''
  slug: opusclip-finops
  template: false
image: https://avatars.githubusercontent.com/u/94627721?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.opus.pro over HTTP; 26 tools listed.
  name: OpusClip MCP Server
  slug: opusclip
modified: '2026-07-20'
name: OpusClip
nav: Providers
network: true
overview: 'OpusClip publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Brand Templates API, Censor Jobs API, Clip Project API, and 6 more. Tagged areas include Company, Consumer, Video, Artificial Intelligence, and Video Editing.


  The OpusClip catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  OpusClip''s developer surface includes documentation, API reference, getting-started guide, engineering blog, changelog, support, pricing, and 36 more developer resources.'
plans:
- name: OpusClip Plans Pricing
  plan_count: 5
  slug: opusclip-plans-pricing
- name: OpusClip Price Estimates
  plan_count: 0
  slug: opusclip-price-estimates
random_paper: 39
rate_limits:
- limit_count: 1
  name: OpusClip Rate Limits
  slug: opusclip-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: OpusClip API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 3
  slug: opusclip-rules
score:
  band: strong
  composite: 64.3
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
    base: 62.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.32
  coverage:
    artifact_dirs: 41
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 53.8
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/opusclip/opusclip-2026-08-07T190820.png
security:
- kind: authentication
  name: OpusClip Authentication
  slug: opusclip-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpusClip Domain Security
  slug: opusclip-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OpusClip Vulnerability Disclosure
  slug: opusclip-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: opusclip
tags:
- Company
- Consumer
- Video
- Artificial Intelligence
- Video Editing
- Short-Form Video
- Social Media
- Content Creation
- MCP
- Developer API
website: https://www.opus.pro/
---
