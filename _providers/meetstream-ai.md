---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 1
  name: MeetStream.ai Agentic Access
  operation_count: 67
  slug: meetstream-ai-agentic-access
  summary_line: 67 operations · 34 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.meetstream.ai
  baseurl_source: declared
  description: The bots API from MeetStream.ai — 22 operation(s) for bots.
  name: MeetStream.ai Bots API
  slug: meetstream-ai-bots-api
- baseURL: https://api.meetstream.ai
  baseurl_source: declared
  description: The calendar API from MeetStream.ai — 12 operation(s) for calendar.
  name: MeetStream.ai Calendar API
  slug: meetstream-ai-calendar-api
- baseURL: https://api.meetstream.ai
  baseurl_source: declared
  description: The googleLogin API from MeetStream.ai — 4 operation(s) for googlelogin.
  name: MeetStream.ai Google Login API
  slug: meetstream-ai-googlelogin-api
- baseURL: https://api.meetstream.ai
  baseurl_source: declared
  description: The mia API from MeetStream.ai — 2 operation(s) for mia.
  name: MeetStream.ai Mia API
  slug: meetstream-ai-mia-api
- baseURL: https://api.meetstream.ai
  baseurl_source: declared
  description: The teamsLogin API from MeetStream.ai — 4 operation(s) for teamslogin.
  name: MeetStream.ai Teams Login API
  slug: meetstream-ai-teamslogin-api
- baseURL: https://api.meetstream.ai
  baseurl_source: declared
  description: The transcription API from MeetStream.ai — 4 operation(s) for transcription.
  name: MeetStream.ai Transcription API
  slug: meetstream-ai-transcription-api
artifact_total: 26
asyncapis:
- description: ''
  name: Meetstream Ai Webhooks
  slug: meetstream-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/meetstream-ai/capabilities/meetstream-ai-capability-edges.yml
  title: MeetStream.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/meetstream-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/meetstream-ai/agentic-access/meetstream-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meetstream-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/meetstream-ai/plans/meetstream-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meetstream-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/meetstream-ai/rules/meetstream-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/meetstream-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/meetstream-ai/json-ld/meetstream-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/meetstream-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/meetstream-ai/vocabulary/meetstream-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meetstream-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/meetstream-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/meetstream-ai/asyncapi/meetstream-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/meetstream-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/meetstream-ai/data-model/meetstream-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meetstream-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/meetstream-ai/cli/meetstream-ai-cli.yml
  title: ''
  type: CLI
  url: cli/meetstream-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/meetstream-ai/changelog/meetstream-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/meetstream-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/meetstream-ai/conventions/meetstream-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/meetstream-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/meetstream-ai/conventions/meetstream-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meetstream-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.meetstream.ai/
- group: auth
  href: https://artifacts.apis.io/meetstream-ai/authentication/meetstream-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meetstream-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/meetstream-ai/errors/meetstream-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meetstream-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meetstream-ai/conformance/meetstream-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meetstream-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meetstream-ai/llms/meetstream-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meetstream-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/meetstream-ai/a2a/meetstream-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/meetstream-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/meetstream-ai/mcp/meetstream-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/meetstream-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/meetstream-ai/well-known/meetstream-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meetstream-ai-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/meetstream-ai/well-known/meetstream-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meetstream-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/meetstream-ai/hosts/meetstream-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meetstream-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/meetstream-ai/vendors/meetstream-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meetstream-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://meetstream.ai/glossary/webhook
- group: auth
  title: ''
  type: Security
  url: https://meetstream.ai/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.meetstream.ai/guides/help/changelog
- group: company
  title: ''
  type: Blog
  url: https://meetstream.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.meetstream.ai/guides/get-started/dashboard-setup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.meetstream.ai`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.meetstream.ai/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/meetstream-ai/security/meetstream-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/meetstream-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/meetstream-ai/security/meetstream-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meetstream-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meetstream.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.meetstream.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://meetstream.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meetstream.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meetstream.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://meetstream.ai/contact
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://meetstream.ai/.well-known/agent-skills/index.json
created: '2026-11-18'
description: MeetStream.ai provides a unified API and infrastructure platform that enables developers to build meeting bots for Zoom, Google Meet, Microsoft Teams, Webex, GoTo Meeting, Slack huddles, and WhatsApp calls. The service offers capabilities to join meetings, record audio and video per participant, transcribe content, and stream data programmatically, with pricing starting at $0.35 per bot‑hour and a $5 free credit. MeetStream.ai targets AI applications, CRM integrations, and automation workflows, delivering a single endpoint to simplify multi‑platform meeting automation.
image: https://meetstream.ai/framer/assets/yWq8pSvHXoTQXTPjRcv4DyvgE.png
json_schemas:
- name: BotScreenshotsResponse
  property_count: 5
  slug: meetstream-ai-bot-screenshots-response
- name: CalendarConnection
  property_count: 17
  slug: meetstream-ai-calendar-connection
- name: CreateBotRequest
  property_count: 28
  slug: meetstream-ai-create-bot-request
- name: GoogleLoginCreateRequest
  property_count: 5
  slug: meetstream-ai-google-login-create-request
- name: MIACreateConfigRequest
  property_count: 9
  slug: meetstream-ai-miacreate-config-request
- name: RemoveBotResponse
  property_count: 8
  slug: meetstream-ai-remove-bot-response
jsonld:
- class_count: 120
  name: Meetstream Ai Context
  property_count: 274
  slug: meetstream-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.meetstream.ai requiring OAuth.
  name: MeetStream.ai MCP Server
  slug: meetstream-ai-mcp-yml
modified: '2026-11-18'
name: MeetStream.ai
nav: Providers
network: true
overview: 'MeetStream.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bots API, Calendar API, Google Login API, and 3 more. Tagged areas include Artificial Intelligence, Meetings, Video, Audio, and Automation.


  The MeetStream.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MeetStream.ai''s developer surface includes CLI, changelog, authentication, engineering blog, getting-started guide, API reference, documentation, and 33 more developer resources.'
plans:
- name: MeetStream.ai Plans Pricing
  plan_count: 1
  slug: meetstream-ai-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: MeetStream.ai API Rules
  rule_count: 52
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 9
  slug: meetstream-ai-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.63
  coverage:
    artifact_dirs: 30
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.6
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
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/meetstream-ai/meetstream-ai-2026-12-08T230642.png
security:
- kind: authentication
  name: MeetStream.ai Authentication
  slug: meetstream-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MeetStream.ai Domain Security
  slug: meetstream-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: MeetStream.ai Trust Center
  slug: meetstream-ai-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 5
skills:
- name: meetstream-ai-create-and-message-bot
  slug: meetstream-ai-create-and-message-bot
  url: https://artifacts.apis.io/meetstream-ai/skills/meetstream-ai-create-and-message-bot.md
- name: meetstream-ai-create-calendar-and-schedule-event
  slug: meetstream-ai-create-calendar-and-schedule-event
  url: https://artifacts.apis.io/meetstream-ai/skills/meetstream-ai-create-calendar-and-schedule-event.md
- name: meetstream-ai-create-google-login
  slug: meetstream-ai-create-google-login
  url: https://artifacts.apis.io/meetstream-ai/skills/meetstream-ai-create-google-login.md
- name: meetstream-ai-create-teams-login
  slug: meetstream-ai-create-teams-login
  url: https://artifacts.apis.io/meetstream-ai/skills/meetstream-ai-create-teams-login.md
- name: meetstream-ai-transcribe-and-retrieve
  slug: meetstream-ai-transcribe-and-retrieve
  url: https://artifacts.apis.io/meetstream-ai/skills/meetstream-ai-transcribe-and-retrieve.md
slug: meetstream-ai
tags:
- Artificial Intelligence
- Meetings
- Video
- Audio
- Automation
website: https://meetstream.ai/
---
