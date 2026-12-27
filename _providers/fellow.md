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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: na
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
  score: 51.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Fellow Agentic Access
  operation_count: 23
  slug: fellow-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 1
apis:
- baseURL: https://{subdomain}.fellow.app/api/v1
  baseurl_source: declared
  description: Access and manage action items from meetings. Retrieve, list, complete, or archive action items with optional filters and pagination.
  name: Fellow Action Items API
  phrasing_intents:
  - id: apps_developer_api_api_get_action_item_by_id
    intent: Get an action item
    question: How do I look up a single action item by its ID?
  - id: apps_developer_api_api_archive_action_item
    intent: Archive an action item
    question: How do I mark an action item as won't do?
  - id: apps_developer_api_api_mark_action_item_complete
    intent: Mark an action item complete or incomplete
    question: How do I mark an action item as done?
  - id: apps_developer_api_api_get_action_items
    intent: List action items
    question: Which action items are assigned to me?
  phrasing_ops: 4
  slug: fellow-action-items-api
- baseURL: https://{subdomain}.fellow.app/api/v1
  baseurl_source: declared
  description: Access and manage meeting notes and their agendas. Retrieve individual notes, list notes with filters and pagination, delete notes (privileged access required), or edit agenda content as Fellow Markdo
  name: Fellow Notes API
  phrasing_intents:
  - id: apps_developer_api_api_get_note_by_id
    intent: Get a meeting note
    question: How do I read the agenda of a specific meeting note?
  - id: apps_developer_api_api_delete_note
    intent: Delete a meeting note
    question: How do I delete a meeting note through the API?
  - id: apps_developer_api_api_write_note_agenda
    intent: Replace a meeting note's agenda
    question: How do I overwrite the whole agenda of a meeting note?
  - id: apps_developer_api_api_append_note_agenda
    intent: Add to the end of a meeting note's agenda
    question: How do I add Fellow Markdown to the end of a meeting note's agenda?
  - id: apps_developer_api_api_find_replace_note_agenda
    intent: Replace text in a meeting note's agenda
    question: How do I swap one agenda item in a meeting note for Fellow Markdown?
  - id: apps_developer_api_api_prepend_note_agenda
    intent: Add content to the start of a meeting note's agenda
    question: How do I put Fellow Markdown at the top of a meeting note's agenda?
  - id: apps_developer_api_api_get_notes
    intent: List meeting notes
    question: Which meeting notes exist in my account?
  phrasing_ops: 7
  slug: fellow-notes-api
- baseURL: https://{subdomain}.fellow.app/api/v1
  baseurl_source: declared
  description: Access and manage meeting recordings. Retrieve individual recordings, list recordings with filters and pagination, or delete recordings (privileged access required).
  name: Fellow Recordings API
  phrasing_intents:
  - id: apps_developer_api_api_get_recording_by_id
    intent: Get a meeting recording
    question: How do I fetch the transcript of a meeting recording by its ID?
  - id: apps_developer_api_api_delete_recording
    intent: Delete a meeting recording
    question: How do I delete a meeting recording through the API?
  - id: apps_developer_api_api_get_recordings
    intent: List meeting recordings
    question: Which meeting recordings exist in my Fellow account?
  - id: apps_developer_api_api_upload_recording
    intent: Upload a meeting recording from a URL
    question: How do I upload a meeting recording from a media URL?
  - id: apps_developer_api_api_list_uploads
    intent: List API-uploaded recordings
    question: Which recordings have I uploaded through the API?
  - id: apps_developer_api_api_get_upload_by_id
    intent: Get an API-uploaded recording
    question: How do I check the import status of one uploaded recording?
  phrasing_ops: 6
  slug: fellow-recordings-api
- baseURL: https://{subdomain}.fellow.app/api/v1
  baseurl_source: declared
  description: Retrieve information about the currently authenticated user and their workspace.
  name: Fellow Users API
  phrasing_intents:
  - id: apps_developer_api_api_get_authenticated_user
    intent: Get the authenticated user
    question: Which Fellow user and workspace am I authenticated as?
  phrasing_ops: 1
  slug: fellow-users-api
- baseURL: https://{subdomain}.fellow.app/api/v1
  baseurl_source: declared
  description: Create and manage webhook endpoints to receive real-time notifications when events occur in your Fellow workspace.
  name: Fellow Webhooks API
  phrasing_intents:
  - id: apps_developer_api_api_create_webhook
    intent: Create a webhook endpoint
    question: How do I get Fellow meeting events pushed to my own server?
  - id: apps_developer_api_api_get_webhook_by_id
    intent: Retrieve a webhook
    question: What events does a particular webhook subscribe to?
  - id: apps_developer_api_api_update_webhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: apps_developer_api_api_delete_webhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: apps_developer_api_api_list_webhooks
    intent: List webhooks
    question: Which webhooks have I created?
  phrasing_ops: 5
  slug: fellow-webhooks-api
artifact_total: 29
asyncapis:
- description: Real-time webhook events delivered by Fellow when meeting AI notes and action items change. Fellow POSTs JSON to a registered HTTPS endpoint. Deliveries are svix-signed (HMAC-SHA256 over `{svix-id}.{s
  name: Fellow Webhooks
  slug: fellow-webhooks-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/fellow/capabilities/fellow-capability-edges.yml
  title: Fellow Business Capability Map
  type: CapabilityMap
  url: capabilities/fellow-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fellow/agentic-access/fellow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fellow-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fellow/rules/fellow-rules.yml
  title: ''
  type: Spectral
  url: rules/fellow-rules.yml
- group: design
  href: https://artifacts.apis.io/fellow/json-ld/fellow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fellow-context.jsonld
- group: design
  href: https://artifacts.apis.io/fellow/vocabulary/fellow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fellow-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/fellow/hosts/fellow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fellow-hosts.yml
- group: other
  href: https://artifacts.apis.io/fellow/vendors/fellow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fellow-vendors.yml
- group: build
  href: https://artifacts.apis.io/fellow/packages/fellow-packages.yml
  title: ''
  type: SDKs
  url: packages/fellow-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://fellow.ai/security
- group: company
  title: ''
  type: Newsroom
  url: https://fellow.ai/integrations/media
- group: other
  title: ''
  type: Leadership
  url: https://fellow.ai/meeting-templates/category/leadership
- group: commercial
  href: https://artifacts.apis.io/fellow/plans/fellow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fellow-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/fellow/security/fellow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fellow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fellow.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.fellow.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.fellow.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.fellow.ai/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.fellow.ai/reference/authentication-1
- group: operate
  title: ''
  type: Support
  url: https://help.fellow.ai/
- group: company
  title: ''
  type: Blog
  url: https://fellow.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fellowapp
- group: commercial
  title: ''
  type: Pricing
  url: https://fellow.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://fellow.app/auth/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fellow.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fellow.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fellow.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.fellow.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://help.fellow.ai/en/articles/4302231-security-and-compliance
- group: agent
  href: https://artifacts.apis.io/fellow/mcp/fellow-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fellow-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fellow/authentication/fellow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fellow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fellow/scopes/fellow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fellow-scopes.yml
- group: design
  href: https://artifacts.apis.io/fellow/asyncapi/fellow-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/fellow-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/fellow/asyncapi/fellow-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/fellow-webhooks-asyncapi.yml
- group: operate
  href: https://artifacts.apis.io/fellow/rate-limits/fellow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fellow-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fellow/errors/fellow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fellow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fellow/conventions/fellow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fellow-conventions.yml
- group: design
  href: https://artifacts.apis.io/fellow/lifecycle/fellow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fellow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fellow/conformance/fellow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fellow-conformance.yml
- group: design
  href: https://artifacts.apis.io/fellow/data-model/fellow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fellow-data-model.yml
- group: agent
  href: https://artifacts.apis.io/fellow/llms/fellow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fellow-llms.txt
- group: agent
  href: https://artifacts.apis.io/fellow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/fellow/changelog/fellow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fellow-changelog.yml
- group: build
  href: https://artifacts.apis.io/fellow/packages/fellow-packages.yml
  title: ''
  type: Packages
  url: packages/fellow-packages.yml
- group: agent
  href: https://artifacts.apis.io/fellow/well-known/fellow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fellow-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/fellow/terms/fellow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fellow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fellow/privacy/fellow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fellow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fellow/compliance/fellow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fellow-compliance.yml
- group: other
  href: https://artifacts.apis.io/fellow/eligibility/fellow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fellow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fellow/ai-preferences/fellow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fellow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fellow/data-license/fellow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fellow-data-license.yml
created: '2026-07-17'
description: 'Fellow is an AI meeting assistant and meeting-management platform that records, transcribes, and summarizes meetings, then captures structured notes, action items, and decisions across a team''s calendar. Fellow''s Developer API opens that meeting data through a REST interface: authenticated workspace users generate personal API keys and retrieve recordings, transcripts, notes, and action items, upload recordings, and manage webhook subscriptions for real-time events. Fellow also publishes a hosted, OAuth-secured Model Context Protocol (MCP) server so AI assistants like Claude and ChatGPT can query meeting context in natural language. Backed by Craft Ventures and Felicis. The API requires a paid workspace plan and is governed by workspace admins under Security settings, with a 90-day audit log, SOC 2 Type II, HIPAA BAA availability, and GDPR/CCPA support.'
finops:
- has_sources: true
  method: derived
  name: Fellow Finops
  primary_unit: user
  service_category: ''
  slug: fellow-finops
  template: false
image: https://framerusercontent.com/assets/J0X2qL3rwf819TDwjCc8iG9UjUk.png
json_schemas:
- name: AuthenticatedUserResponse
  property_count: 2
  slug: fellow-authenticated-user-response
- name: CreateWebhookRequest
  property_count: 5
  slug: fellow-create-webhook-request
- name: FindReplaceNoteAgendaRequest
  property_count: 2
  slug: fellow-find-replace-note-agenda-request
- name: GetActionItemsRequest
  property_count: 4
  slug: fellow-get-action-items-request
- name: RecordingUploadRequest
  property_count: 6
  slug: fellow-recording-upload-request
- name: UpdateWebhookRequest
  property_count: 4
  slug: fellow-update-webhook-request
- name: WriteNoteAgendaRequest
  property_count: 2
  slug: fellow-write-note-agenda-request
jsonld:
- class_count: 69
  name: Fellow Context
  property_count: 90
  slug: fellow-context
layout: provider
mcp_servers:
- description: Remote MCP server at fellow.app over HTTP; 5 tools listed.
  name: Fellow MCP Server
  slug: fellow
modified: '2026-07-19'
name: Fellow
nav: Providers
network: true
overview: 'Fellow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Action Items API, Notes API, Recordings API, and 2 more. Tagged areas include Company, Software-as-a-Service, Meetings, Artificial Intelligence, and Meeting Notes.


  The Fellow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fellow''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 43 more developer resources.'
plans:
- name: Fellow Plans Pricing
  plan_count: 6
  slug: fellow-plans-pricing
- name: Fellow Price Estimates
  plan_count: 0
  slug: fellow-price-estimates
random_paper: 9
rate_limits:
- limit_count: 2
  name: Fellow Rate Limits
  slug: fellow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Fellow API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: fellow-rules
scopes:
- name: Fellow Scopes
  scope_count: 5
  slug: fellow-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: exemplar
  composite: 75.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.49
  coverage:
    artifact_dirs: 45
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 78.0
    developer_ergonomics: 64.5
    discoverability: 78.3
    operational_transparency: 73.8
  previous_composite: 75.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fellow/fellow-2026-07-25T214332.png
security:
- kind: authentication
  name: Fellow Authentication
  slug: fellow-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Fellow Domain Security
  slug: fellow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fellow Vulnerability Disclosure
  slug: fellow-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Fellow Trust Center
  slug: fellow-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Pull recent meeting recordings and transcripts
  slug: fellow-pull-meeting-transcripts
  url: https://artifacts.apis.io/fellow/skills/fellow-pull-meeting-transcripts.md
- name: Subscribe to real-time meeting webhooks
  slug: fellow-subscribe-webhooks
  url: https://artifacts.apis.io/fellow/skills/fellow-subscribe-webhooks.md
- name: Triage and complete action items
  slug: fellow-triage-action-items
  url: https://artifacts.apis.io/fellow/skills/fellow-triage-action-items.md
slug: fellow
tags:
- Company
- Software-as-a-Service
- Meetings
- Artificial Intelligence
- Meeting Notes
- Transcription
- Productivity
- Action Items
- Webhook
- MCP
website: https://fellow.ai
---
