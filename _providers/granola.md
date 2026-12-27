---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Granola Agentic Access
  operation_count: 13
  slug: granola-agentic-access
  summary_line: 13 operations · 9 acting
api_count: 2
apis:
- description: Consumer desktop app (macOS / Windows) and iPhone app that records meeting audio locally, enhances notes with AI, and supports customizable templates for different meeting types.
  name: Granola Desktop & Mobile App
  slug: desktop-app
- description: Zapier integration for event-style automation connecting Granola to 8,000+ apps. Useful for webhook-like patterns until Granola ships native webhooks.
  name: Granola Zapier Integration
  slug: zapier
- baseURL: https://public-api.granola.ai/v1
  baseurl_source: declared
  description: Lease, acknowledge, and release inbox messages
  name: Granola Inbox Messages API
  phrasing_intents:
  - id: listTriggerInboxMessages
    intent: List messages in a trigger inbox
    question: Can I read the messages another service sent to my trigger inbox?
  - id: leaseTriggerInboxMessages
    intent: Lease messages from a trigger inbox
    question: How do I claim messages from a trigger inbox to process them?
  - id: acknowledgeTriggerInboxMessages
    intent: Acknowledge messages in a trigger inbox
    question: How do I mark messages as processed after I've leased them?
  - id: releaseTriggerInboxMessages
    intent: Release leased messages without acknowledging
    question: How do I give up a lease on messages without acknowledging them?
  phrasing_ops: 4
  slug: granola-inbox-messages-api
- baseURL: https://public-api.granola.ai/v1
  baseurl_source: declared
  description: Create and manage trigger inboxes
  name: Granola Inboxes API
  phrasing_intents:
  - id: listTriggerInboxes
    intent: List trigger inboxes
    question: Which trigger inboxes do I have set up?
  - id: createTriggerInbox
    intent: Create a trigger inbox
    question: How do I create a new trigger inbox for a service?
  - id: ensureTriggerInbox
    intent: Create or get a trigger inbox (idempotent)
    question: How do I make sure a trigger inbox exists without creating a duplicate?
  - id: getTriggerInbox
    intent: Get a trigger inbox
    question: What are the details of one trigger inbox?
  - id: patchTriggerInbox
    intent: Update a trigger inbox's notification URL
    question: Can I change where trigger inbox notifications are sent?
  - id: deleteTriggerInbox
    intent: Mark a trigger inbox for deletion
    question: How do I delete a trigger inbox?
  - id: pauseTriggerInbox
    intent: Pause a trigger inbox
    question: How do I stop a trigger inbox from collecting messages?
  - id: resumeTriggerInbox
    intent: Resume a trigger inbox
    question: How do I start a paused trigger inbox collecting messages again?
  phrasing_ops: 9
  slug: granola-inboxes-api
- baseURL: https://public-api.granola.ai
  baseurl_source: declared
  description: The Analytics API from Granola, for analytics.
  name: Granola Analytics API
  slug: granola-analytics-api
- baseURL: https://public-api.granola.ai
  baseurl_source: declared
  description: The Audit API from Granola, for audit.
  name: Granola Audit API
  slug: granola-audit-api
- baseURL: https://public-api.granola.ai
  baseurl_source: declared
  description: The Folders API from Granola, for folders.
  name: Granola Folders API
  slug: granola-folders-api
- baseURL: https://public-api.granola.ai
  baseurl_source: declared
  description: The Legal Holds API from Granola, for legal holds.
  name: Granola Legal Holds API
  slug: granola-legal-holds-api
- baseURL: https://public-api.granola.ai
  baseurl_source: declared
  description: The Notes API from Granola, for notes.
  name: Granola Notes API
  slug: granola-notes-api
- baseURL: https://public-api.granola.ai
  baseurl_source: declared
  description: The Spaces API from Granola, for spaces.
  name: Granola Spaces API
  slug: granola-spaces-api
- baseURL: https://public-api.granola.ai
  baseurl_source: declared
  description: The Transcript Imports API from Granola, for transcript imports.
  name: Granola Transcript Imports API
  slug: granola-transcript-imports-api
- baseURL: https://public-api.granola.ai
  baseurl_source: declared
  description: The Webhook Endpoints API from Granola, for webhook endpoints.
  name: Granola Webhook Endpoints API
  slug: granola-webhook-endpoints-api
artifact_total: 53
asyncapis:
- description: ''
  name: Granola Webhooks
  slug: granola-webhooks
collections:
- collection_type: open
  name: Granola Public Notes API
  slug: open-granola-notes-api
- collection_type: open
  name: Granola Public API
  slug: open-granola
common:
- group: design
  href: https://artifacts.apis.io/granola/rules/granola-rules.yml
  title: ''
  type: Spectral
  url: rules/granola-rules.yml
- group: design
  href: https://artifacts.apis.io/granola/json-ld/granola-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/granola-context.jsonld
- group: design
  href: https://artifacts.apis.io/granola/vocabulary/granola-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/granola-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/granola/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/granola/asyncapi/granola-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/granola-webhooks.yml
- group: design
  href: https://artifacts.apis.io/granola/data-model/granola-data-model.yml
  title: ''
  type: DataModel
  url: data-model/granola-data-model.yml
- group: operate
  href: https://artifacts.apis.io/granola/changelog/granola-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/granola-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.granola.ai/security
- group: design
  href: https://artifacts.apis.io/granola/errors/granola-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/granola-problem-types.yml
- group: design
  href: https://artifacts.apis.io/granola/conformance/granola-conformance.yml
  title: ''
  type: Conformance
  url: conformance/granola-conformance.yml
- group: other
  href: https://artifacts.apis.io/granola/overlays/granola-inbox-messages-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/granola-inbox-messages-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/granola/llms/granola-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/granola-llms.txt
- group: other
  href: https://artifacts.apis.io/granola/a2a/granola-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/granola-a2a.yml
- group: agent
  href: https://artifacts.apis.io/granola/mcp/granola-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/granola-mcp.yml
- group: auth
  href: https://artifacts.apis.io/granola/well-known/granola-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/granola-security.txt
- group: agent
  href: https://artifacts.apis.io/granola/well-known/granola-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/granola-well-known.yml
- group: other
  href: https://artifacts.apis.io/granola/hosts/granola-hosts.yml
  title: ''
  type: Hosts
  url: hosts/granola-hosts.yml
- group: build
  href: https://artifacts.apis.io/granola/integrations/granola-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/granola-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/granola/vendors/granola-vendors.yml
  title: ''
  type: Vendors
  url: vendors/granola-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.granola.ai
- group: auth
  title: ''
  type: Security
  url: https://www.granola.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.granola.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.granola.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.granola.ai/help-center/getting-started/setting-up-granola-for-the-first-time
- group: auth
  href: https://artifacts.apis.io/granola/scopes/granola-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/granola-scopes.yml
- group: agent
  href: https://artifacts.apis.io/granola/agentic-access/granola-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/granola-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/granola/security/granola-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/granola-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/granola/security/granola-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/granola-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/granola/security/granola-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/granola-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/granola/authentication/granola-authentication.yml
  title: ''
  type: Authentication
  url: authentication/granola-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.granola.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.granola.ai/introduction
- group: docs
  title: ''
  type: APIDocs
  url: https://docs.granola.ai/help-center/sharing/integrations/granola-api
- group: company
  title: ''
  type: Blog
  url: https://www.granola.ai/blog
- group: commercial
  href: https://artifacts.apis.io/granola/plans/granola-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/granola-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/granola/rate-limits/granola-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/granola-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/granola/finops/granola-finops.yml
  title: ''
  type: FinOps
  url: finops/granola-finops.yml
- group: other
  href: https://artifacts.apis.io/granola/compliance/granola-compliance.yml
  title: ''
  type: Attestations
  url: compliance/granola-compliance.yml
coverage:
  checked: '2026-12-09'
  detail: Documentation is rendered via Mintlify JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.granola.ai/introduction
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-23'
description: Granola is an AI notepad for back-to-back meetings. It captures audio directly from the user's computer (no meeting bot), enhances handwritten notes with AI, and supports post-meeting tasks like follow-up drafting, action item extraction, and chat over the transcript. Works across Zoom, Google Meet, Webex, Microsoft Teams, and Slack. Granola exposes a public Granola API (Business and Enterprise plans) for programmatic access to notes, transcripts, and folders, plus an MCP server for conversational AI clients. Webhooks are on the roadmap; Zapier covers event-style automation today.
finops:
- has_sources: false
  method: generated
  name: Granola Finops
  primary_unit: ''
  service_category: API
  slug: granola-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/granola.png
json_schemas:
- name: AckRequest
  property_count: 2
  slug: granola-ack-request
- name: AckResponse
  property_count: 2
  slug: granola-ack-response
- name: CreateLegalHoldBody
  property_count: 4
  slug: granola-create-legal-hold-body
- name: CreateTranscriptImportBody
  property_count: 10
  slug: granola-create-transcript-import-body
- name: CreateTranscriptImportOutput
  property_count: 6
  slug: granola-create-transcript-import-output
- name: InboxEnsure
  property_count: 8
  slug: granola-inbox-ensure
- name: Inbox
  property_count: 8
  slug: granola-inbox
- name: LeaseResponse
  property_count: 4
  slug: granola-lease-response
- name: LegalHold
  property_count: 8
  slug: granola-legal-hold
- name: ListFoldersOutput
  property_count: 3
  slug: granola-list-folders-output
- name: ListLegalHoldCustodiansOutput
  property_count: 3
  slug: granola-list-legal-hold-custodians-output
- name: ListLegalHoldsOutput
  property_count: 3
  slug: granola-list-legal-holds-output
- name: ListSpacesOutput
  property_count: 3
  slug: granola-list-spaces-output
- name: Note
  property_count: 19
  slug: granola-note
- name: PaginatedInboxList
  property_count: 4
  slug: granola-paginated-inbox-list
- name: PaginatedMessageList
  property_count: 3
  slug: granola-paginated-message-list
- name: PatchedInboxPatch
  property_count: 1
  slug: granola-patched-inbox-patch
- name: ReleaseRequest
  property_count: 2
  slug: granola-release-request
- name: ReleaseResponse
  property_count: 2
  slug: granola-release-response
- name: RemoveLegalHoldCustodianOutput
  property_count: 4
  slug: granola-remove-legal-hold-custodian-output
- name: UpdateLegalHoldBody
  property_count: 3
  slug: granola-update-legal-hold-body
- name: UpdateWebhookEndpointBody
  property_count: 5
  slug: granola-update-webhook-endpoint-body
- name: WebhookEndpoint
  property_count: 10
  slug: granola-webhook-endpoint
- name: WorkspaceAnalytics
  property_count: 7
  slug: granola-workspace-analytics
jsonld:
- class_count: 75
  name: Granola Context
  property_count: 124
  slug: granola-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.granola.ai over HTTP.
  name: Granola MCP Server
  slug: granola
modified: '2026-05-23'
name: Granola
nav: Providers
network: true
overview: 'Granola publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Inbox Messages API, Inboxes API, Analytics API, and 9 more. Tagged areas include Artificial Intelligence, Meeting Notes, Transcription, Productivity, and MCP.


  The Granola catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Granola''s developer surface includes changelog, pricing, getting-started guide, authentication, documentation, engineering blog, and 32 more developer resources.'
plans:
- name: Granola Plans Pricing
  plan_count: 1
  slug: granola-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Granola Rate Limits
  slug: granola-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Granola API Rules
  rule_count: 63
  severity_counts:
    error: 49
    hint: 0
    info: 5
    warn: 9
  slug: granola-rules
scopes:
- name: Granola Scopes
  scope_count: 1
  slug: granola-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 15.1
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.37
  coverage:
    artifact_dirs: 37
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 84.4
    developer_ergonomics: 41.2
    discoverability: 76.7
    operational_transparency: 50.0
  previous_composite: 58.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/granola/granola-2026-06-20T182324.png
security:
- kind: authentication
  name: Granola Authentication
  slug: granola-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Granola Domain Security
  slug: granola-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Granola Vulnerability Disclosure
  slug: granola-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Granola Trust Center
  slug: granola-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 2
skills:
- name: granola-get-note-transcript
  slug: granola-get-note-transcript
  url: https://artifacts.apis.io/granola/skills/granola-get-note-transcript.md
- name: granola-process-inbox-messages
  slug: granola-process-inbox-messages
  url: https://artifacts.apis.io/granola/skills/granola-process-inbox-messages.md
slug: granola
tags:
- Artificial Intelligence
- Meeting Notes
- Transcription
- Productivity
- MCP
- Zapier
- Business
- Enterprise
website: https://www.granola.ai/
---
