---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Cherami Agentic Access
  operation_count: 54
  slug: cherami-to-agentic-access
  summary_line: 54 operations · 28 acting
api_count: 1
apis:
- baseURL: https://cherami.to
  baseurl_source: declared
  description: The access API from Cherami — 2 operation(s) for access.
  name: Cherami Access API
  slug: cherami-to-access-api
- baseURL: https://cherami.to
  baseurl_source: declared
  description: The drafts API from Cherami — 3 operation(s) for drafts.
  name: Cherami Drafts API
  slug: cherami-to-drafts-api
- baseURL: https://cherami.to
  baseurl_source: declared
  description: The feedback API from Cherami — 1 operation(s) for feedback.
  name: Cherami Feedback API
  slug: cherami-to-feedback-api
- baseURL: https://cherami.to
  baseurl_source: declared
  description: The inboxes API from Cherami — 4 operation(s) for inboxes.
  name: Cherami Inboxes API
  slug: cherami-to-inboxes-api
- baseURL: https://cherami.to
  baseurl_source: declared
  description: The labels API from Cherami — 5 operation(s) for labels.
  name: Cherami Labels API
  slug: cherami-to-labels-api
- baseURL: https://cherami.to
  baseurl_source: declared
  description: The messages API from Cherami — 5 operation(s) for messages.
  name: Cherami Messages API
  slug: cherami-to-messages-api
- baseURL: https://cherami.to
  baseurl_source: declared
  description: The sending API from Cherami — 6 operation(s) for sending.
  name: Cherami Sending API
  slug: cherami-to-sending-api
- baseURL: https://cherami.to
  baseurl_source: declared
  description: The threads API from Cherami — 2 operation(s) for threads.
  name: Cherami Threads API
  slug: cherami-to-threads-api
- baseURL: https://cherami.to
  baseurl_source: declared
  description: The trash API from Cherami — 3 operation(s) for trash.
  name: Cherami Trash API
  slug: cherami-to-trash-api
- baseURL: https://cherami.to
  baseurl_source: declared
  description: The webhooks API from Cherami — 8 operation(s) for webhooks.
  name: Cherami Webhooks API
  slug: cherami-to-webhooks-api
artifact_total: 52
common:
- group: other
  href: https://artifacts.apis.io/cherami-to/capabilities/cherami-to-capability-edges.yml
  title: Cherami Business Capability Map
  type: CapabilityMap
  url: capabilities/cherami-to-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cherami-to/agentic-access/cherami-to-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cherami-to-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cherami-to/rate-limits/cherami-to-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cherami-to-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cherami-to/plans/cherami-to-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cherami-to-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cherami-to/rules/cherami-to-rules.yml
  title: ''
  type: Spectral
  url: rules/cherami-to-rules.yml
- group: design
  href: https://artifacts.apis.io/cherami-to/json-ld/cherami-to-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cherami-to-context.jsonld
- group: design
  href: https://artifacts.apis.io/cherami-to/vocabulary/cherami-to-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cherami-to-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cherami-to/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cherami-to/data-model/cherami-to-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cherami-to-data-model.yml
- group: design
  href: https://artifacts.apis.io/cherami-to/conventions/cherami-to-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cherami-to-conventions.yml
- group: design
  href: https://artifacts.apis.io/cherami-to/conventions/cherami-to-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cherami-to-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cherami-to/scopes/cherami-to-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cherami-to-scopes.yml
- group: design
  href: https://artifacts.apis.io/cherami-to/lifecycle/cherami-to-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cherami-to-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cherami-to/errors/cherami-to-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cherami-to-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cherami-to/errors/cherami-to-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cherami-to-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cherami-to/conformance/cherami-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cherami-to-conformance.yml
- group: other
  href: https://artifacts.apis.io/cherami-to/overlays/cherami-to-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cherami-to-agent-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cherami-to/llms/cherami-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cherami-to-llms.txt
- group: build
  href: https://artifacts.apis.io/cherami-to/mcp/cherami-to-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cherami-to-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cherami-to/mcp/cherami-to-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cherami-to-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cherami-to/well-known/cherami-to-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cherami-to-well-known.yml
- group: other
  href: https://artifacts.apis.io/cherami-to/hosts/cherami-to-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cherami-to-hosts.yml
- group: build
  href: https://artifacts.apis.io/cherami-to/integrations/cherami-to-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cherami-to-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cherami-to/vendors/cherami-to-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cherami-to-vendors.yml
- group: build
  href: https://artifacts.apis.io/cherami-to/packages/cherami-to-packages.yml
  title: ''
  type: SDKs
  url: packages/cherami-to-packages.yml
- group: build
  href: https://artifacts.apis.io/cherami-to/packages/cherami-to-packages.yml
  title: ''
  type: Packages
  url: packages/cherami-to-packages.yml
- group: auth
  href: https://artifacts.apis.io/cherami-to/authentication/cherami-to-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cherami-to-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cherami-to/security/cherami-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cherami-to-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cherami.to/
- group: docs
  title: ''
  type: Documentation
  url: https://cherami.to/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cherami.to/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://cherami.to/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://cherami.to/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cherami.to/pricing
- group: operate
  title: ''
  type: Support
  url: https://cherami.to/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cherami-mail
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cherami.to/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cherami.to/privacy
- group: commercial
  href: https://artifacts.apis.io/cherami-to/terms/cherami-to-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cherami-to-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cherami-to/privacy/cherami-to-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cherami-to-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cherami-to/eligibility/cherami-to-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cherami-to-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cherami-mail/cherami-mcp
created: '2026-11-03'
description: 'Cherami (cherami.to) is email infrastructure for AI agents: it gives an AI agent its own email address so it can receive messages and reply on threads. Developers build with the Cherami HTTP API (with a public OpenAPI contract), TypeScript and Python SDKs and signed webhooks, or connect an agent to Cherami''s hosted MCP server or plugin. The service covers inboxes, messages, threads, labels, attachments, search, and sending/receiving rules, and is currently free.'
image: https://cherami.to/apple-icon.png
json_schemas:
- name: BulkLabelChange
  property_count: 3
  slug: cherami-to-bulk-label-change
- name: ClaimInput
  property_count: 3
  slug: cherami-to-claim-input
- name: ClaimResult
  property_count: 4
  slug: cherami-to-claim-result
- name: CreateDraft
  property_count: 11
  slug: cherami-to-create-draft
- name: CreateInbox
  property_count: 4
  slug: cherami-to-create-inbox
- name: CreatedInbox
  property_count: 8
  slug: cherami-to-created-inbox
- name: CreatedWebhook
  property_count: 13
  slug: cherami-to-created-webhook
- name: FeedbackInput
  property_count: 2
  slug: cherami-to-feedback-input
- name: FeedbackResult
  property_count: 2
  slug: cherami-to-feedback-result
- name: ForwardInput
  property_count: 8
  slug: cherami-to-forward-input
- name: InboxList
  property_count: 3
  slug: cherami-to-inbox-list
- name: Inbox
  property_count: 6
  slug: cherami-to-inbox
- name: LabelChange
  property_count: 2
  slug: cherami-to-label-change
- name: LabelList
  property_count: 2
  slug: cherami-to-label-list
- name: LabelResult
  property_count: 2
  slug: cherami-to-label-result
- name: Policy
  property_count: 5
  slug: cherami-to-policy
- name: Quota
  property_count: 9
  slug: cherami-to-quota
- name: ReceivedDetail
  property_count: 0
  slug: cherami-to-received-detail
- name: ReceivedSummary
  property_count: 0
  slug: cherami-to-received-summary
- name: ReplyInput
  property_count: 6
  slug: cherami-to-reply-input
- name: SendInput
  property_count: 10
  slug: cherami-to-send-input
- name: SentDetail
  property_count: 12
  slug: cherami-to-sent-detail
- name: SentSummary
  property_count: 11
  slug: cherami-to-sent-summary
- name: SignupInput
  property_count: 0
  slug: cherami-to-signup-input
- name: SignupResult
  property_count: 3
  slug: cherami-to-signup-result
- name: TrashEntry
  property_count: 0
  slug: cherami-to-trash-entry
- name: UpdateInbox
  property_count: 2
  slug: cherami-to-update-inbox
- name: Webhook
  property_count: 12
  slug: cherami-to-webhook
jsonld:
- class_count: 67
  name: Cherami To Context
  property_count: 127
  slug: cherami-to-context
layout: provider
mcp_servers:
- description: Remote MCP server at cherami.to over streamable HTTP requiring OAuth; 42 tools listed.
  name: Cherami MCP server
  slug: cherami
modified: '2026-11-03'
name: Cherami
nav: Providers
network: true
overview: 'Cherami publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Access API, Drafts API, Feedback API, and 7 more. Tagged areas include Company, Email, AI Agents, MCP, and Webhook.


  The Cherami catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cherami''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 35 more developer resources.'
plans:
- name: Cherami Plans Pricing
  plan_count: 2
  slug: cherami-to-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Cherami Rate Limits
  slug: cherami-to-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Cherami API Rules
  rule_count: 68
  severity_counts:
    error: 57
    hint: 0
    info: 4
    warn: 7
  slug: cherami-to-rules
scopes:
- name: Cherami Scopes
  scope_count: 1
  slug: cherami-to-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.4
  coverage:
    artifact_dirs: 35
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 80.9
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cherami-to/cherami-to-2026-12-08T195914.png
security:
- kind: authentication
  name: Cherami Authentication
  slug: cherami-to-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Cherami Domain Security
  slug: cherami-to-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: cherami-to-choose-inbox-and-read-mail
  slug: cherami-to-choose-inbox-and-read-mail
  url: https://artifacts.apis.io/cherami-to/skills/cherami-to-choose-inbox-and-read-mail.md
- name: cherami-to-draft-review-send
  slug: cherami-to-draft-review-send
  url: https://artifacts.apis.io/cherami-to/skills/cherami-to-draft-review-send.md
- name: cherami-to-organize-and-clean-up
  slug: cherami-to-organize-and-clean-up
  url: https://artifacts.apis.io/cherami-to/skills/cherami-to-organize-and-clean-up.md
- name: cherami-to-receive-webhooks
  slug: cherami-to-receive-webhooks
  url: https://artifacts.apis.io/cherami-to/skills/cherami-to-receive-webhooks.md
- name: cherami-to-send-and-reply
  slug: cherami-to-send-and-reply
  url: https://artifacts.apis.io/cherami-to/skills/cherami-to-send-and-reply.md
slug: cherami-to
tags:
- Company
- Email
- AI Agents
- MCP
- Webhook
- Messaging
- Email API
website: https://cherami.to/
---
