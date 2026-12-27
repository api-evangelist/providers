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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Descript Agentic Access
  operation_count: 11
  slug: descript-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 2
apis:
- baseURL: https://descriptapi.com/v1
  baseurl_source: declared
  description: Import media, edit projects with AI, and query jobs and projects.
  name: Descript API Endpoints API
  phrasing_intents:
  - id: importProjectMedia
    intent: Import media into a project
    question: How do I import a video into a Descript project from a URL?
  - id: importDriveMedia
    intent: Import media into the drive library
    question: How do I add a video to the shared drive media library?
  - id: agentEditJob
    intent: Edit a project with a natural language prompt
    question: Can I ask the agent to remove filler words from my video?
  - id: listAgentModels
    intent: List available editing agent models
    question: Which AI models can I use for editing projects?
  - id: publishJob
    intent: Publish a project composition
    question: How do I get a shareable link for a published video?
  - id: exportTranscript
    intent: Export a project composition's transcript
    question: How do I download the transcript of a composition as SRT subtitles?
  - id: listJobs
    intent: List recent import and edit jobs
    question: Which media import jobs have run recently?
  - id: getJob
    intent: Check a job's status
    question: Did my media import job finish successfully?
  phrasing_ops: 13
  slug: descript-api-endpoints-api
- baseURL: https://descriptapi.com/v1
  baseurl_source: declared
  description: '> **Note:** The Edit in Descript integration requires contacting Descript for access. [Reach out to us](https://descript.com/api) to get started. Edit in Descript API enables partners to give their us'
  name: Descript Edit in Descript API
  phrasing_intents:
  - id: postEditInDescriptSchema
    intent: Create an import URL for Descript
    question: How do I send a project schema from my backend to Descript?
  phrasing_ops: 1
  slug: descript-edit-in-descript-api
- baseURL: https://descriptapi.com/v1
  baseurl_source: declared
  description: Users of Descript currently have three options to export their edited content. They can export files in various formats, share a Descript link, or use our [one-click cloud export](https://help.descrip
  name: Descript Export from Descript API
  phrasing_intents:
  - id: getPublishedProjectMetadata
    intent: Get metadata for a published project
    question: How long is a published project and who published it?
  phrasing_ops: 1
  slug: descript-export-from-descript-api
artifact_total: 54
collections:
- collection_type: open
  name: Descript API Endpoints API
  slug: open-descript-api-endpoints-api
- collection_type: open
  name: Descript API Endpoints Edit in Descript API
  slug: open-descript-edit-in-descript-api
- collection_type: open
  name: Descript API Endpoints Export from Descript API
  slug: open-descript-export-from-descript-api
- collection_type: open
  name: Descript API
  slug: open-descript
common:
- group: design
  href: https://artifacts.apis.io/descript/rules/descript-rules.yml
  title: ''
  type: Spectral
  url: rules/descript-rules.yml
- group: design
  href: https://artifacts.apis.io/descript/json-ld/descript-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/descript-context.jsonld
- group: design
  href: https://artifacts.apis.io/descript/vocabulary/descript-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/descript-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/descript/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/descript/data-model/descript-data-model.yml
  title: ''
  type: DataModel
  url: data-model/descript-data-model.yml
- group: build
  href: https://artifacts.apis.io/descript/cli/descript-cli.yml
  title: ''
  type: CLI
  url: cli/descript-cli.yml
- group: operate
  href: https://artifacts.apis.io/descript/changelog/descript-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/descript-changelog.yml
- group: design
  href: https://artifacts.apis.io/descript/errors/descript-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/descript-problem-types.yml
- group: design
  href: https://artifacts.apis.io/descript/conformance/descript-conformance.yml
  title: ''
  type: Conformance
  url: conformance/descript-conformance.yml
- group: agent
  href: https://artifacts.apis.io/descript/llms/descript-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/descript-llms.txt
- group: other
  href: https://artifacts.apis.io/descript/a2a/descript-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/descript-a2a.yml
- group: auth
  href: https://artifacts.apis.io/descript/well-known/descript-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/descript-security.txt
- group: auth
  href: https://artifacts.apis.io/descript/well-known/descript-descript-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/descript-descript-security.txt
- group: agent
  href: https://artifacts.apis.io/descript/well-known/descript-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/descript-well-known.yml
- group: other
  href: https://artifacts.apis.io/descript/hosts/descript-hosts.yml
  title: ''
  type: Hosts
  url: hosts/descript-hosts.yml
- group: build
  href: https://artifacts.apis.io/descript/integrations/descript-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/descript-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/descript/vendors/descript-vendors.yml
  title: ''
  type: Vendors
  url: vendors/descript-vendors.yml
- group: build
  href: https://artifacts.apis.io/descript/packages/descript-packages.yml
  title: ''
  type: SDKs
  url: packages/descript-packages.yml
- group: build
  href: https://artifacts.apis.io/descript/packages/descript-packages.yml
  title: ''
  type: Packages
  url: packages/descript-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.descript.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.descript.com/teams/media
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.descript.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.descript.com/developers/get-started/quickstart
- group: commercial
  href: https://artifacts.apis.io/descript/finops/descript-finops.yml
  title: ''
  type: FinOps
  url: finops/descript-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.descript.com/
- group: other
  href: https://artifacts.apis.io/descript/capabilities/descript-capability-edges.yml
  title: Descript Business Capability Map
  type: CapabilityMap
  url: capabilities/descript-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/descript/agentic-access/descript-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/descript-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/descript/security/descript-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/descript-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/descript/security/descript-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/descript-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/descript/security/descript-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/descript-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/descript/authentication/descript-authentication.yml
  title: ''
  type: Authentication
  url: authentication/descript-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/descript
- group: start
  title: ''
  type: Portal
  url: https://www.descript.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.descriptapi.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.descriptapi.com/openapi-experimental.html
- group: start
  title: ''
  type: Signup
  url: https://web.descript.com/signup
- group: start
  title: ''
  type: Login
  url: https://web.descript.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.descript.com/pricing
- group: commercial
  href: https://artifacts.apis.io/descript/plans/descript-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/descript-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/descript/rate-limits/descript-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/descript-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/descript/finops/descript-finops.yml
  title: FinOps Framework Profile
  type: Resources
  url: finops/descript-finops.yml
- group: build
  title: ''
  type: CLI
  url: https://www.npmjs.com/package/@descript/platform-cli
- group: operate
  title: ''
  type: Support
  url: https://help.descript.com/
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://help.descript.com/
- group: company
  title: ''
  type: Blog
  url: https://www.descript.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.descript.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.descript.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.descript.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/descriptinc
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: build
  title: ''
  type: Integrations
  url: https://www.descript.com/integrations
- group: commercial
  href: https://artifacts.apis.io/descript/terms/descript-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/descript-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/descript/privacy/descript-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/descript-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/descript/compliance/descript-compliance.yml
  title: ''
  type: Attestations
  url: compliance/descript-compliance.yml
- group: other
  href: https://artifacts.apis.io/descript/eligibility/descript-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/descript-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/descript/ai-preferences/descript-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/descript-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/descript/data-license/descript-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/descript-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/descriptinc/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/descriptinc/descript-mcp
created: '2026-05-06'
description: Descript is an AI-powered video and audio editing platform. Descript's API lets you programmatically create projects, import media, run AI ("Underlord") edits, publish compositions, and export transcripts — all without opening the desktop app. The API surfaces the same job model that backs the desktop editor and is currently in early access.
features:
- description: Create new projects in a Drive and import media from public or pre-signed URLs in a single API request.
  name: Project Creation
- description: Receive 3-hour signed upload URLs from the import endpoint and PUT media bytes directly to storage.
  name: Direct File Upload
- description: Send natural-language prompts to the Underlord agent to apply Studio Sound, captions, filler-word removal, translation, dubbing, and rough-cut building.
  name: AI Agent Editing
- description: All long-running operations return a job_id; clients poll GET /v1/jobs/{job_id} or supply a callback_url for webhook delivery.
  name: Asynchronous Jobs
- description: Publish compositions to public, unlisted, drive, or private access levels with configurable resolution (480p–4K) for video.
  name: Composition Publishing
- description: Export composition transcripts in txt, markdown, html, rtf, or docx with configurable speaker labels, markers, and timecodes.
  name: Transcript Export
- description: Automatically transcribe imported media in 25 languages with multi-speaker detection on paid plans.
  name: Multi-Language Transcription
- description: Generate one-time import URLs for partner integrations so users can hand off media into Descript with a single click.
  name: Edit-in-Descript Partner Flow
- description: Retrieve metadata (download URL, privacy, subtitles in WebVTT) for published projects via a public slug endpoint.
  name: Published Project Metadata
- description: 429 responses include Retry-After, X-RateLimit-Remaining, and X-RateLimit-Consumed for client-side budgeting.
  name: Rate-Limit Headers
finops:
- has_sources: true
  method: derived
  name: Descript Finops
  primary_unit: person / month
  service_category: ''
  slug: descript-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/descript.png
integrations:
- description: One-click import from Zoom recordings via Edit-in-Descript.
  name: Zoom
- description: Multi-track remote recording handoff to Descript editing.
  name: SquadCast
- description: Live-stream recording capture with one-click import.
  name: Restream
- description: Mac live production handoff to Descript via Edit-in-Descript.
  name: Ecamm
- description: Podcast recording and publishing integration.
  name: Captivate
- description: Direct publish target for finished compositions.
  name: YouTube
- description: Embedded video playback and comment notifications via the Descript bot.
  name: Slack
- description: Publish destination for marketing video content.
  name: HubSpot
- description: Publish destination for hosted business video.
  name: Wistia
- description: Timeline export targets for Adobe pro editors.
  name: Adobe Premiere / Audition
- description: Timeline export to professional NLEs and DAWs for finishing.
  name: Final Cut Pro / DaVinci Resolve / Avid Pro Tools / Apple Logic / Reaper
- description: Podcast hosting publish destinations.
  name: Buzzprout / Castos / Podbean / Podcast.co / Transistor / Captivate / Blubrry
- description: Educational publishing destination.
  name: Coursera
- description: Cloud storage publish destination.
  name: Google Drive
- description: Specialized publishing destinations for interactive video, audiograms, and webinars.
  name: VideoAsk / Headliner / Hello Audio / eWebinar
json_schemas:
- name: EditInDescriptSchemaPostBody
  property_count: 2
  slug: descript-edit-in-descript-schema-post-body
- name: EditInDescriptSchemaPostResponse
  property_count: 1
  slug: descript-edit-in-descript-schema-post-response
- name: JobStatus
  property_count: 0
  slug: descript-job-status
- name: PublishedProjectMetadata
  property_count: 7
  slug: descript-published-project-metadata
jsonld:
- class_count: 29
  name: Descript Context
  property_count: 44
  slug: descript-context
layout: provider
modified: '2026-05-19'
name: Descript
nav: Providers
network: true
overview: 'Descript publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: API Endpoints API, Edit in Descript API, and Export from Descript API. Tagged areas include Artificial Intelligence, Audio Editing, Captions, Media, and Podcasts.


  The Descript catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Descript''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, API reference, and 51 more developer resources.'
plans:
- name: Descript Plans Pricing
  plan_count: 5
  slug: descript-plans-pricing
- name: Descript Price Estimates
  plan_count: 0
  slug: descript-price-estimates
random_paper: 22
rate_limits:
- limit_count: 5
  name: Descript Rate Limits
  slug: descript-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Descript API Rules
  rule_count: 67
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 7
  slug: descript-rules
score:
  band: exemplar
  composite: 71.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.71
  coverage:
    artifact_dirs: 45
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 62.2
    discoverability: 85.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/descript/descript-2026-06-20T175933.png
security:
- kind: authentication
  name: Descript Authentication
  slug: descript-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Descript Domain Security
  slug: descript-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Descript Vulnerability Disclosure
  slug: descript-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Descript Trust Center
  slug: descript-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: descript-import-and-publish
  slug: descript-import-and-publish
  url: https://artifacts.apis.io/descript/skills/descript-import-and-publish.md
slug: descript
tags:
- Artificial Intelligence
- Audio Editing
- Captions
- Media
- Podcasts
- Transcription
- Video Editing
- Audio
use_cases:
- description: Import recordings, run Studio Sound and filler-word removal, and publish episodes without opening the desktop app.
  name: Podcast Production Automation
- description: Programmatically caption a backlog of videos in 25 languages and export captions for downstream platforms.
  name: Bulk Video Captioning
- description: Send raw multitrack recordings to the agent with a prompt like "build a rough cut" and retrieve a near-finished timeline.
  name: AI-Driven Rough Cuts
- description: Translate and dub video content into 30+ languages with proofread review using the Business plan's translation pipeline.
  name: Translation and Dubbing
- description: Generate clips, social cuts, and shorts from long-form recordings using Underlord prompts.
  name: Content Repurposing
- description: Use the Edit-in-Descript partner endpoint to embed Descript editing into third-party recording tools (Ecamm, Restream, SquadCast, Zoom, Captivate).
  name: Embedded Video Workflows
website: https://www.descript.com/
---
