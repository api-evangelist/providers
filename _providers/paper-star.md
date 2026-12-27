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
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: Paper Star Agentic Access
  operation_count: 73
  slug: paper-star-agentic-access
  summary_line: 73 operations · 50 acting
api_count: 1
apis:
- description: Echo's hosted remote MCP server for reading cloud-synced meetings and transcripts, proposing meeting edits, managing artifact definitions, memories, managed agents, API keys and webhooks, with OAuth s
  name: Echo MCP
  slug: echo-mcp
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Meeting evidence artifact coordination
  name: Paper Star Artifacts API
  slug: paper-star-artifacts-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Candidate interview briefing resolution
  name: Paper Star Ashby API
  slug: paper-star-ashby-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Hosted account calendar connections
  name: Paper Star Calendar API
  slug: paper-star-calendar-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Personal desktop integration grants
  name: Paper Star Desktop Integrations API
  slug: paper-star-desktop-integrations-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Public desktop release safety metadata
  name: Paper Star Desktop Release Control API
  slug: paper-star-desktop-release-control-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: In-app product feedback delivery
  name: Paper Star Feedback API
  slug: paper-star-feedback-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Feature flag values for an account or device
  name: Paper Star Flags API
  slug: paper-star-flags-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Ghost voice and document direction
  name: Paper Star Ghost API
  slug: paper-star-ghost-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Granola desktop OAuth exchanges
  name: Paper Star Granola API
  slug: paper-star-granola-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: LLM chat completions proxy
  name: Paper Star Llm API
  slug: paper-star-llm-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Echo Mobile configuration
  name: Paper Star Mobile API
  slug: paper-star-mobile-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Echo's API-key authenticated public API, which is what a webhook payload is redeemed against
  name: Paper Star Public API
  slug: paper-star-public-api-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Short-lived Realtime session credentials
  name: Paper Star Realtime API
  slug: paper-star-realtime-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: The screen-recordings API from Paper Star, for screen-recordings.
  name: Paper Star Screen Recordings API
  slug: paper-star-screen-recordings-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Speech-to-text transcription proxy
  name: Paper Star Stt API
  slug: paper-star-stt-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Subscription and trial management
  name: Paper Star Subscription API
  slug: paper-star-subscription-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Attachment sync
  name: Paper Star Sync API
  slug: paper-star-sync-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Text-to-speech synthesis proxy
  name: Paper Star Tts API
  slug: paper-star-tts-api
- baseURL: https://api.echoecho.ai
  baseurl_source: declared
  description: Cloud workflow connection management
  name: Paper Star Workflows API
  slug: paper-star-workflows-api
artifact_total: 38
asyncapis:
- description: ''
  name: Paper Star Webhooks
  slug: paper-star-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/paper-star/agentic-access/paper-star-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paper-star-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/paper-star/rules/paper-star-rules.yml
  title: ''
  type: Spectral
  url: rules/paper-star-rules.yml
- group: design
  href: https://artifacts.apis.io/paper-star/json-ld/paper-star-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paper-star-context.jsonld
- group: design
  href: https://artifacts.apis.io/paper-star/vocabulary/paper-star-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paper-star-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/paper-star/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paper-star/asyncapi/paper-star-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paper-star-webhooks.yml
- group: design
  href: https://artifacts.apis.io/paper-star/data-model/paper-star-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paper-star-data-model.yml
- group: build
  href: https://artifacts.apis.io/paper-star/cli/paper-star-cli.yml
  title: ''
  type: CLI
  url: cli/paper-star-cli.yml
- group: operate
  href: https://artifacts.apis.io/paper-star/changelog/paper-star-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paper-star-changelog.yml
- group: design
  href: https://artifacts.apis.io/paper-star/conventions/paper-star-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paper-star-conventions.yml
- group: design
  href: https://artifacts.apis.io/paper-star/conventions/paper-star-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paper-star-conventions.yml
- group: design
  href: https://artifacts.apis.io/paper-star/lifecycle/paper-star-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paper-star-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/paper-star/errors/paper-star-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paper-star-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paper-star/conformance/paper-star-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paper-star-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paper-star/llms/paper-star-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paper-star-llms.txt
- group: build
  href: https://artifacts.apis.io/paper-star/mcp/paper-star-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/paper-star-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/paper-star/mcp/paper-star-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paper-star-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paper-star/well-known/paper-star-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paper-star-well-known.yml
- group: other
  href: https://artifacts.apis.io/paper-star/hosts/paper-star-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paper-star-hosts.yml
- group: build
  href: https://artifacts.apis.io/paper-star/integrations/paper-star-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/paper-star-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paper-star/vendors/paper-star-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paper-star-vendors.yml
- group: build
  href: https://artifacts.apis.io/paper-star/packages/paper-star-packages.yml
  title: ''
  type: SDKs
  url: packages/paper-star-packages.yml
- group: build
  href: https://artifacts.apis.io/paper-star/packages/paper-star-packages.yml
  title: ''
  type: Packages
  url: packages/paper-star-packages.yml
- group: auth
  href: https://artifacts.apis.io/paper-star/authentication/paper-star-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paper-star-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paper-star/security/paper-star-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paper-star-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://echoecho.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://echoecho.ai/mcp/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://echoecho.ai/mcp
- group: operate
  title: ''
  type: ChangeLog
  url: https://echoecho.ai/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://echoecho.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://echoecho.ai/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bypaperstar
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/WEYKxZY3jc
- group: operate
  title: ''
  type: HelpCenter
  url: https://app.notion.com/p/echoechoai/Echo-Redline-FAQs-42f47005d1d5808198befea11f787e64
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://echoecho.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://echoecho.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://echoecho.ai/auth/?flow=web
created: '2026-12-23'
description: Paper Star, Corp. is a Y Combinator-backed company that builds Echo, a voice AI meeting recorder and notes app that turns conversations into action for teams and their agents, along with long-horizon managed agents that work inside Slack, Text Echo for SMS support, and Redline, a tool to circle, say and send feedback to Claude, Cursor, ChatGPT or any agent. Echo exposes a REST API for transcription, LLM chat completions, meetings, recordings and workflows, a hosted MCP server at mcp.echoecho.ai, and an npm CLI for its MCP tools.
image: https://echoecho.ai/echo-mascot-preview.png
json_schemas:
- name: AshbyFeedbackContextResponse
  property_count: 13
  slug: paper-star-ashby-feedback-context-response
- name: CreateRitualSessionRequest
  property_count: 4
  slug: paper-star-create-ritual-session-request
- name: ImportMeetingInput
  property_count: 10
  slug: paper-star-import-meeting-input
- name: LedgerTaskEditRequest
  property_count: 4
  slug: paper-star-ledger-task-edit-request
- name: RecordingMetadata
  property_count: 9
  slug: paper-star-recording-metadata
- name: TranscriptResponse
  property_count: 8
  slug: paper-star-transcript-response
jsonld:
- class_count: 120
  name: Paper Star Context
  property_count: 246
  slug: paper-star-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.echoecho.ai over streamable HTTP requiring OAuth; 79 tools listed.
  name: Echo MCP
  slug: echo-mcp
modified: '2026-12-23'
name: Paper Star
nav: Providers
network: true
overview: 'Paper Star publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Artifacts API, Ashby API, Calendar API, and 17 more. Tagged areas include Company, Meetings, Transcription, Speech-to-Text, and AI Agents.


  The Paper Star catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Paper Star''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, support, and 31 more developer resources.'
plans:
- name: Paper Star Plans Pricing
  plan_count: 0
  slug: paper-star-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Paper Star Rate Limits
  slug: paper-star-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Paper Star API Rules
  rule_count: 51
  severity_counts:
    error: 36
    hint: 0
    info: 5
    warn: 10
  slug: paper-star-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 17.9
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 47.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.84
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Paper Star Authentication
  slug: paper-star-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Paper Star Domain Security
  slug: paper-star-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: download-a-meeting-recording
  slug: paper-star-download-a-meeting-recording
  url: https://artifacts.apis.io/paper-star/skills/paper-star-download-a-meeting-recording.md
- name: import-a-meeting-recording
  slug: paper-star-import-a-meeting-recording
  url: https://artifacts.apis.io/paper-star/skills/paper-star-import-a-meeting-recording.md
- name: paper-star-import-and-read-transcript
  slug: paper-star-import-and-read-transcript
  url: https://artifacts.apis.io/paper-star/skills/paper-star-import-and-read-transcript.md
slug: paper-star
tags:
- Company
- Meetings
- Transcription
- Speech-to-Text
- AI Agents
- MCP
- Note Taking
- Voice AI
website: https://echoecho.ai/
---
