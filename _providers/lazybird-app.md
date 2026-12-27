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
  - scopes
  - rate-limits
  - security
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Lazybird Agentic Access
  operation_count: 35
  slug: lazybird-app-agentic-access
  summary_line: 35 operations · 21 acting
api_count: 2
apis:
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: Request and verify an emailed login code so agents can obtain an API key without the Studio UI.
  name: Lazybird Auth API
  slug: lazybird-app-auth-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: Create a checkout session to upgrade a Lazybird plan.
  name: Lazybird Checkout API
  slug: lazybird-app-checkout-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: Turn text or SSML into a 48 kHz MP3, or phone-ready 8 kHz WAV, in any Lazybird voice and locale.
  name: Lazybird Generate Speech API
  slug: lazybird-app-generate-speech-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: Read the account, plan and remaining credits behind an API key.
  name: Lazybird Me API
  slug: lazybird-app-me-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: Search the music library for tracks to add to projects.
  name: Lazybird Music API
  slug: lazybird-app-music-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: Create, edit, voice, export, upload media to and share voiceover and video projects, and list assets.
  name: Lazybird Projects API
  slug: lazybird-app-projects-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: Check API health.
  name: Lazybird Status API
  slug: lazybird-app-status-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: Search stock images and videos for project timelines.
  name: Lazybird Stock API
  slug: lazybird-app-stock-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: List, clone, design, edit, publish and preview voices.
  name: Lazybird Voices API
  slug: lazybird-app-voices-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: Submit, list, read and cancel GPU jobs for video clips, avatars speaking, stills, songs, transcripts and word timings.
  name: Lazybird Jobs API
  slug: lazybird-app-jobs-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: Create, list, read, update and delete avatars used by avatar jobs.
  name: Lazybird Avatars API
  slug: lazybird-app-avatars-api
- description: Hosted Streamable HTTP MCP server with OAuth sign-in that lets ChatGPT, Claude, Copilot and other MCP clients search voices, generate speech, design and save voices and read the account.
  name: Lazybird MCP Server
  slug: lazybird-app-mcp-server
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/lazybird-app/capabilities/lazybird-app-capability-edges.yml
  title: Lazybird Business Capability Map
  type: CapabilityMap
  url: capabilities/lazybird-app-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/lazybird-app/rate-limits/lazybird-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lazybird-app-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lazybird-app/conventions/lazybird-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lazybird-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lazybird-app/scopes/lazybird-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lazybird-app-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.lazybird.app/docs/api-reference
- group: design
  href: https://artifacts.apis.io/lazybird-app/lifecycle/lazybird-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lazybird-app-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/lazybird-app/mcp/lazybird-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lazybird-app-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/lazybird-app/integrations/lazybird-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lazybird-app-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/lazybird-app/packages/lazybird-app-packages.yml
  title: ''
  type: SDKs
  url: packages/lazybird-app-packages.yml
- group: build
  href: https://artifacts.apis.io/lazybird-app/packages/lazybird-app-packages.yml
  title: ''
  type: Packages
  url: packages/lazybird-app-packages.yml
- group: agent
  href: https://artifacts.apis.io/lazybird-app/agentic-access/lazybird-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lazybird-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lazybird-app/plans/lazybird-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lazybird-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lazybird-app/rules/lazybird-app-rules.yml
  title: ''
  type: Spectral
  url: rules/lazybird-app-rules.yml
- group: design
  href: https://artifacts.apis.io/lazybird-app/json-ld/lazybird-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lazybird-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/lazybird-app/vocabulary/lazybird-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lazybird-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lazybird-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lazybird-app/data-model/lazybird-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lazybird-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/lazybird-app/errors/lazybird-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lazybird-app-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/lazybird-app/authentication/lazybird-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lazybird-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/lazybird-app/conformance/lazybird-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lazybird-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lazybird-app/llms/lazybird-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lazybird-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/lazybird-app/well-known/lazybird-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lazybird-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/lazybird-app/hosts/lazybird-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lazybird-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/lazybird-app/vendors/lazybird-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lazybird-app-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://www.lazybird.app/roadmap
- group: start
  title: ''
  type: Login
  url: https://www.lazybird.app/studio/login
- group: auth
  href: https://artifacts.apis.io/lazybird-app/security/lazybird-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lazybird-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lazybird.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lazybird.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.lazybird.app/docs/api-reference
- group: company
  title: ''
  type: Blog
  url: https://www.lazybird.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lazybird.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lazybird.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lazybird.app/privacy
- group: commercial
  href: https://artifacts.apis.io/lazybird-app/terms/lazybird-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lazybird-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lazybird-app/privacy/lazybird-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lazybird-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lazybird-app/eligibility/lazybird-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lazybird-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lazybird-app/ai-preferences/lazybird-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lazybird-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lazybird-app/data-license/lazybird-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lazybird-app-data-license.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.lazybird.app/studio/try-now
- group: operate
  title: ''
  type: Support
  url: https://www.lazybird.app/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lazybirdai
- group: other
  title: ''
  type: Playground
  url: https://www.lazybird.app/docs/playground
- group: docs
  title: ''
  type: Documentation
  url: https://www.lazybird.app/text-to-speech-api
- group: docs
  title: ''
  type: Documentation
  url: https://www.lazybird.app/use-lazybird-with-ai-agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lazybirdai/skills
created: '2026-10-22'
description: Lazybird (LAZYBIRD CO LTD) is an AI voice generator and video studio for creators. Its Speech and Video API at api.lazybird.app/v2 lists voices, generates MP3 speech from text or SSML, clones and designs voices, builds voiceover and video projects, renders MP3/MP4 exports and share links, and runs GPU jobs for video clips, talking avatars, stills, songs and transcripts. Keys go in the X-API-Key header, a free API key needs no card, and a hosted OAuth MCP server at api.lazybird.app/mcp lets AI assistants generate speech.
image: https://www.lazybird.app/og/home
json_schemas:
- name: Account
  property_count: 4
  slug: lazybird-app-account
- name: Avatar
  property_count: 13
  slug: lazybird-app-avatar
- name: ExportRequest
  property_count: 6
  slug: lazybird-app-export-request
- name: Export
  property_count: 11
  slug: lazybird-app-export
- name: GenerateSpeechRequest
  property_count: 5
  slug: lazybird-app-generate-speech-request
- name: JobKind
  property_count: 0
  slug: lazybird-app-job-kind
- name: JobPool
  property_count: 0
  slug: lazybird-app-job-pool
- name: Job
  property_count: 13
  slug: lazybird-app-job
- name: ProjectEditResult
  property_count: 5
  slug: lazybird-app-project-edit-result
- name: ProjectRead
  property_count: 3
  slug: lazybird-app-project-read
- name: ProjectSummary
  property_count: 10
  slug: lazybird-app-project-summary
- name: UpdateVoiceRequest
  property_count: 5
  slug: lazybird-app-update-voice-request
- name: Upload
  property_count: 9
  slug: lazybird-app-upload
- name: Voice
  property_count: 24
  slug: lazybird-app-voice
jsonld:
- class_count: 14
  name: Lazybird App Context
  property_count: 80
  slug: lazybird-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lazybird.app requiring OAuth; 5 tools listed.
  name: Lazybird MCP server
  slug: lazybird-mcp-server
modified: '2026-12-02'
name: Lazybird
nav: Providers
network: true
overview: 'Lazybird publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Auth API, Checkout API, Generate Speech API, and 9 more. Tagged areas include Company, Artificial Intelligence, Voiceover, Text-to-Speech, and Creator Tools.


  The Lazybird catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lazybird''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, signup flow, support, and 39 more developer resources.'
plans:
- name: Lazybird Plans Pricing
  plan_count: 4
  slug: lazybird-app-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 3
  name: Lazybird Rate Limits
  slug: lazybird-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Lazybird API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 8
  slug: lazybird-app-rules
scopes:
- name: Lazybird Scopes
  scope_count: 7
  slug: lazybird-app-scopes
  summary_line: 7 scopes
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.25
      facet: regulatory
      mean: 17.9
      score: 26.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.87
  coverage:
    artifact_dirs: 35
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 79.5
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lazybird-app/lazybird-app-2026-11-03T134731.png
security:
- kind: authentication
  name: Lazybird Authentication
  slug: lazybird-app-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Lazybird Domain Security
  slug: lazybird-app-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: lazybird-app-create-voice-and-generate-speech
  slug: lazybird-app-create-voice-and-generate-speech
  url: https://artifacts.apis.io/lazybird-app/skills/lazybird-app-create-voice-and-generate-speech.md
slug: lazybird-app
tags:
- Company
- Artificial Intelligence
- Voiceover
- Text-to-Speech
- Creator Tools
- Multilingual
- MCP
- Voice Cloning
website: https://www.lazybird.app/
---
