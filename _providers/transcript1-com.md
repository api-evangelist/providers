---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: transcript1-com Agentic Access
  operation_count: 8
  slug: transcript1-com-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.transcript1.com/v1
  baseurl_source: declared
  description: Audio and video transcription API
  name: Transcript1 API
  phrasing_intents:
  - id: getAccount
    intent: Get my account and plan
    question: How many transcription minutes do I have left on my plan?
  - id: createTranscription
    intent: Transcribe a file or video link
    question: How do I transcribe a YouTube video?
  - id: listTranscriptions
    intent: List transcriptions
    question: Which transcriptions have I uploaded?
  - id: getTranscription
    intent: Get a transcription's transcript
    question: Where is the transcript of a transcription I already created?
  - id: deleteTranscription
    intent: Cancel or delete a transcription
    question: How do I cancel a transcription that is still processing?
  - id: uploadChunk
    intent: Upload a chunk of a large file
    question: How do I resume an interrupted upload of a large file?
  - id: getUploadProgress
    intent: Check how many chunks of a file have been uploaded
    question: Which chunks of my large file have already arrived?
  - id: completeUpload
    intent: Finish a chunked upload and start transcription
    question: How do I tell the service the last chunk of a large file arrived?
  phrasing_ops: 8
  slug: transcript1-api
artifact_total: 14
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://transcript1.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://transcript1.com/docs/api-reference
- group: agent
  href: https://artifacts.apis.io/transcript1-com/agentic-access/transcript1-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transcript1-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/transcript1-com/rate-limits/transcript1-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/transcript1-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/transcript1-com/rules/transcript1-com-rules.yml
  title: ''
  type: Spectral
  url: rules/transcript1-com-rules.yml
- group: design
  href: https://artifacts.apis.io/transcript1-com/json-ld/transcript1-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transcript1-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/transcript1-com/vocabulary/transcript1-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transcript1-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/transcript1-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/transcript1-com/data-model/transcript1-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transcript1-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/transcript1-com/cli/transcript1-com-cli.yml
  title: ''
  type: CLI
  url: cli/transcript1-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/transcript1-com/authentication/transcript1-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transcript1-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/transcript1-com/lifecycle/transcript1-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/transcript1-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/transcript1-com/errors/transcript1-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/transcript1-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/transcript1-com/conformance/transcript1-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transcript1-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transcript1-com/llms/transcript1-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transcript1-com-llms.txt
- group: build
  href: https://artifacts.apis.io/transcript1-com/mcp/transcript1-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/transcript1-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/transcript1-com/mcp/transcript1-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/transcript1-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/transcript1-com/well-known/transcript1-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transcript1-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/transcript1-com/hosts/transcript1-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transcript1-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/transcript1-com/vendors/transcript1-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transcript1-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/transcript1-com/packages/transcript1-com-packages.yml
  title: ''
  type: SDKs
  url: packages/transcript1-com-packages.yml
- group: build
  href: https://artifacts.apis.io/transcript1-com/packages/transcript1-com-packages.yml
  title: ''
  type: Packages
  url: packages/transcript1-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://transcript1.com/features/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transcript1.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transcript1.com/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/transcript1
- group: auth
  href: https://artifacts.apis.io/transcript1-com/security/transcript1-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcript1-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transcript1.com/
- group: docs
  title: ''
  type: Documentation
  url: https://transcript1.com/docs.md
- group: company
  title: ''
  type: Blog
  url: https://transcript1.com/blog.md
- group: operate
  title: ''
  type: Support
  url: https://transcript1.com/contact.md
- group: start
  title: ''
  type: SignUp
  url: https://transcript1.com/signup
- group: commercial
  href: https://artifacts.apis.io/transcript1-com/terms/transcript1-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transcript1-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transcript1-com/privacy/transcript1-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transcript1-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/transcript1-com/eligibility/transcript1-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/transcript1-com-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://transcript1.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.transcript1.com/v1/openapi.json
  - status: 401
    url: https://api.transcript1.com/mcp
  - status: 200
    url: https://transcript1.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: Transcript1 provides a cloud-based transcription service that converts audio and video content from social media platforms—including YouTube, X, TikTok, Instagram, Facebook, Bluesky, Twitch, Dailymotion, Pinterest, LinkedIn, and Snapchat—into accurate text. Users can upload files up to 2 GB via a dashboard, CLI, REST API, or MCP server. The service offers a free tier of 60 minutes and a paid plan at $9 per 1,000 minutes, with no credit‑card required for signup.
image: https://transcript1.com/brand/transcript1-square-192.png
json_schemas:
- name: Account
  property_count: 6
  slug: transcript1-com-account
- name: TranscriptionList
  property_count: 3
  slug: transcript1-com-transcription-list
- name: Transcription
  property_count: 16
  slug: transcript1-com-transcription
jsonld:
- class_count: 5
  name: Transcript1 Com Context
  property_count: 23
  slug: transcript1-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.transcript1.com.
  name: transcript1-com MCP Server
  slug: transcript1-com-mcp-yml
modified: '2026-10-31'
name: transcript1-com
nav: Providers
network: true
overview: 'transcript1-com is listed with 1 API on the [APIs.io](https://apis.io/) network: Transcript1 API. Tagged areas include Audio, Video, Transcription, and MCP.


  The transcript1-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  transcript1-com''s developer surface includes getting-started guide, API reference, CLI, authentication, documentation, engineering blog, support, and 29 more developer resources.'
plans:
- name: transcript1-com Plans Pricing
  plan_count: 0
  slug: transcript1-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 3
  name: transcript1-com Rate Limits
  slug: transcript1-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: transcript1-com API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: transcript1-com-rules
score:
  band: developing
  composite: 52.3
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
    base: 52.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.31
  coverage:
    artifact_dirs: 39
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 69.1
    discoverability: 76.7
    operational_transparency: 40.5
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/transcript1-com/transcript1-com-2026-11-03T145024.png
security:
- kind: authentication
  name: transcript1-com Authentication
  slug: transcript1-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: transcript1-com Domain Security
  slug: transcript1-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: transcribe-video
  slug: transcript1-com-transcribe-video
  url: https://artifacts.apis.io/transcript1-com/skills/transcript1-com-transcribe-video.md
- name: upload-file
  slug: transcript1-com-upload-file
  url: https://artifacts.apis.io/transcript1-com/skills/transcript1-com-upload-file.md
slug: transcript1-com
tags:
- Audio
- Video
- Transcription
- MCP
website: https://transcript1.com/
---
