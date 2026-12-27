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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 283
  human_in_the_loop: 14
  name: ASAP Agentic Access
  operation_count: 477
  slug: asap-cool-agentic-access
  summary_line: 477 operations · 283 acting · 14 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Multi-tenant agents platform: agent CRUD plus per-agent knowledge base (Q&A, documents).'
  name: ASAP Agents API
  slug: asap-cool-agents-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: Programmatic credentials for the public API.
  name: ASAP API Keys API
  slug: asap-cool-api-keys-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: Per-org module activation and availability.
  name: ASAP Apps API
  slug: asap-cool-apps-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: Authentication, sessions, OAuth, TOTP, password reset.
  name: ASAP Auth API
  slug: asap-cool-auth-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: Automation proposals raised by the system, their journal, the autonomy settings per action kind and the org's safety state. Behind the `automation_proposals` flag; the settings, the global pause and t
  name: ASAP Automation API
  slug: asap-cool-automation-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  conformant_ops: 0
  description: Stripe checkout, subscription state, customer portal, and webhook receiver.
  name: ASAP Billing API
  slug: asap-cool-billing-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Agenda: native events (recurrence, attendees, invitations) and the read-only projection of every dated deadline of the suite.'
  name: ASAP Calendar API
  slug: asap-cool-calendar-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Address book: clients and prospects, tenant-scoped.'
  name: ASAP Contacts API
  slug: asap-cool-contacts-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Internal invoice copilot: streaming turns (SSE) with auto-executed reads/drafts and confirmation-gated regulated actions.'
  name: ASAP Copilot API
  slug: asap-cool-copilot-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'CRM substrate: deals, tasks, the day''s work queue, the append-only contact activity log and the merged cross-module contact timeline.'
  name: ASAP CRM API
  slug: asap-cool-crm-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Outbound email journal: delivery history and the Resend delivery-event webhook.'
  name: ASAP Emails API
  slug: asap-cool-emails-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Purchases: what the org paid, with VAT per rate. A draft counts for nothing until confirmed.'
  name: ASAP Expenses API
  slug: asap-cool-expenses-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Media library: files and folders, tenant-scoped.'
  name: ASAP Files API
  slug: asap-cool-files-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Micro-entrepreneur fiscal estimates: social-charge provision, VAT-franchise thresholds, declaration deadline (decision support, never an official declaration).'
  name: ASAP Fiscal API
  slug: asap-cool-fiscal-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: Feature flags evaluated for the active org.
  name: ASAP Flags API
  slug: asap-cool-flags-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Unified inbox: WhatsApp and email channels, conversations, replies, attachments, and Meta''s webhook.'
  name: ASAP Inbox API
  slug: asap-cool-inbox-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Quotes, invoices, credit notes and deposit invoices: draft CRUD, NF203 finalization, and per-org settings.'
  name: ASAP Invoice API
  slug: asap-cool-invoice-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: Web Push device subscriptions and the in-app notification feed.
  name: ASAP Notifications API
  slug: asap-cool-notifications-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: Organization-private MCP clients (session Admin/Owner only).
  name: ASAP OAUTH Clients API
  slug: asap-cool-oauth-clients-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: Inbound OAuth connections (connected apps) for the active org.
  name: ASAP OAUTH Grants API
  slug: asap-cool-oauth-grants-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: Organisations and memberships.
  name: ASAP Orgs API
  slug: asap-cool-orgs-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Cold outreach prospection: campaign CRUD, sender pools, enrolment, reply intents, CNIL compliance, and sourcing.'
  name: ASAP Outreach API
  slug: asap-cool-outreach-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Affiliation program: partner administration, the commission ledger, and monthly statements (read plus settle only — the ledger is fed exclusively by the accrual worker).'
  name: ASAP Partners API
  slug: asap-cool-partners-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Payments hub reads: the connected account''s Stripe payouts (owner-only, read-only).'
  name: ASAP Payments API
  slug: asap-cool-payments-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'ASAP Payments connected account: platform-created Stripe account, embedded-component sessions and status (owner-only).'
  name: ASAP Payments Connect API
  slug: asap-cool-payments-connect-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Cross-app search: one needle, results grouped by source, composed only from the apps the org can see.'
  name: ASAP Search API
  slug: asap-cool-search-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'User self-service: data export and account deletion.'
  name: ASAP Settings API
  slug: asap-cool-settings-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: 'Electronic signature (eIDAS simple): envelope CRUD, send, the session-less public signing flow, and the audit-trail proof.'
  name: ASAP Signature API
  slug: asap-cool-signature-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: The sourcing API from ASAP — 5 operation(s) for sourcing.
  name: ASAP Sourcing API
  slug: asap-cool-sourcing-api
- baseURL: https://api.asap.cool
  baseurl_source: declared
  description: Outbound signed webhook endpoints (subscriptions) for org events.
  name: ASAP Webhooks API
  slug: asap-cool-webhooks-api
artifact_total: 106
asyncapis:
- description: ''
  name: Asap Cool Webhooks
  slug: asap-cool-webhooks
common:
- group: other
  href: https://artifacts.apis.io/asap-cool/capabilities/asap-cool-capability-edges.yml
  title: ASAP Business Capability Map
  type: CapabilityMap
  url: capabilities/asap-cool-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/asap-cool/agentic-access/asap-cool-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/asap-cool-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/asap-cool/rate-limits/asap-cool-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/asap-cool-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/asap-cool/rules/asap-cool-rules.yml
  title: ''
  type: Spectral
  url: rules/asap-cool-rules.yml
- group: design
  href: https://artifacts.apis.io/asap-cool/json-ld/asap-cool-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/asap-cool-context.jsonld
- group: design
  href: https://artifacts.apis.io/asap-cool/vocabulary/asap-cool-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/asap-cool-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/asap-cool/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/asap-cool/asyncapi/asap-cool-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/asap-cool-webhooks.yml
- group: design
  href: https://artifacts.apis.io/asap-cool/data-model/asap-cool-data-model.yml
  title: ''
  type: DataModel
  url: data-model/asap-cool-data-model.yml
- group: design
  href: https://artifacts.apis.io/asap-cool/conventions/asap-cool-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/asap-cool-conventions.yml
- group: design
  href: https://artifacts.apis.io/asap-cool/conventions/asap-cool-conventions.yml
  title: ''
  type: Conventions
  url: conventions/asap-cool-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://asap.cool/fr/securite/#signaler-une-vulnerabilite
- group: auth
  href: https://artifacts.apis.io/asap-cool/authentication/asap-cool-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asap-cool-authentication.yml
- group: operate
  href: https://artifacts.apis.io/asap-cool/lifecycle/asap-cool-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/asap-cool-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/asap-cool/lifecycle/asap-cool-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/asap-cool-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/asap-cool/errors/asap-cool-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/asap-cool-problem-types.yml
- group: design
  href: https://artifacts.apis.io/asap-cool/conformance/asap-cool-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asap-cool-conformance.yml
- group: agent
  href: https://artifacts.apis.io/asap-cool/llms/asap-cool-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asap-cool-llms.txt
- group: auth
  href: https://artifacts.apis.io/asap-cool/well-known/asap-cool-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/asap-cool-security.txt
- group: auth
  href: https://artifacts.apis.io/asap-cool/well-known/asap-cool-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/asap-cool-app-security.txt
- group: auth
  href: https://artifacts.apis.io/asap-cool/well-known/asap-cool-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/asap-cool-api-security.txt
- group: agent
  href: https://artifacts.apis.io/asap-cool/well-known/asap-cool-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asap-cool-well-known.yml
- group: other
  href: https://artifacts.apis.io/asap-cool/hosts/asap-cool-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asap-cool-hosts.yml
- group: other
  href: https://artifacts.apis.io/asap-cool/vendors/asap-cool-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asap-cool-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://asap.cool/fr/blog/
- group: auth
  href: https://artifacts.apis.io/asap-cool/security/asap-cool-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/asap-cool-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/asap-cool/security/asap-cool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asap-cool-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asap.cool/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.asap.cool/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.asap.cool/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.asap.cool/guides/getting-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://asap.cool/fr/tarifs/
created: '2026-11-01'
description: ASAP provides an all‑in‑one management platform for freelancers, offering billing, electronic invoicing, electronic signature, client contacts, agenda scheduling, messaging via email and WhatsApp, AI‑driven assistance, and a suite of integrated apps under a single subscription. The service aims to streamline freelance business operations with modern tools and a public REST API for developers.
image: https://asap.cool/favicon.svg
json_schemas:
- name: ActivityEntry
  property_count: 5
  slug: asap-cool-activity-entry
- name: ActivityView
  property_count: 11
  slug: asap-cool-activity-view
- name: AgendaItemView
  property_count: 17
  slug: asap-cool-agenda-item-view
- name: AgentView
  property_count: 11
  slug: asap-cool-agent-view
- name: ApiKeyView
  property_count: 8
  slug: asap-cool-api-key-view
- name: AppView
  property_count: 10
  slug: asap-cool-app-view
- name: AuthContextResponse
  property_count: 4
  slug: asap-cool-auth-context-response
- name: CheckoutSessionRequest
  property_count: 5
  slug: asap-cool-checkout-session-request
- name: CompanyProfileView
  property_count: 41
  slug: asap-cool-company-profile-view
- name: ComposeRequest
  property_count: 5
  slug: asap-cool-compose-request
- name: ConfirmProposalResponse
  property_count: 2
  slug: asap-cool-confirm-proposal-response
- name: ContactView
  property_count: 32
  slug: asap-cool-contact-view
- name: CreateAgentRequest
  property_count: 7
  slug: asap-cool-create-agent-request
- name: CreateDealRequest
  property_count: 8
  slug: asap-cool-create-deal-request
- name: CreateEventRequest
  property_count: 15
  slug: asap-cool-create-event-request
- name: CreateExpenseRequest
  property_count: 8
  slug: asap-cool-create-expense-request
- name: CreateFolderRequest
  property_count: 2
  slug: asap-cool-create-folder-request
- name: CreateKbDocumentRequest
  property_count: 3
  slug: asap-cool-create-kb-document-request
- name: CreateRequest
  property_count: 2
  slug: asap-cool-create-request
- name: CreateResponse
  property_count: 9
  slug: asap-cool-create-response
- name: CreateSubscriptionRequest
  property_count: 4
  slug: asap-cool-create-subscription-request
- name: DealStatsView
  property_count: 8
  slug: asap-cool-deal-stats-view
- name: DealView
  property_count: 17
  slug: asap-cool-deal-view
- name: DigestView
  property_count: 3
  slug: asap-cool-digest-view
- name: DocumentView
  property_count: 47
  slug: asap-cool-document-view
- name: EmailDetailView
  property_count: 19
  slug: asap-cool-email-detail-view
- name: EmailMessageView
  property_count: 18
  slug: asap-cool-email-message-view
- name: EmailTemplateRequest
  property_count: 3
  slug: asap-cool-email-template-request
- name: EmailTemplateView
  property_count: 6
  slug: asap-cool-email-template-view
- name: EnvelopeView
  property_count: 25
  slug: asap-cool-envelope-view
- name: EventView
  property_count: 23
  slug: asap-cool-event-view
- name: ExpenseListView
  property_count: 1
  slug: asap-cool-expense-list-view
- name: ExpenseView
  property_count: 18
  slug: asap-cool-expense-view
- name: FileListView
  property_count: 2
  slug: asap-cool-file-list-view
- name: FileView
  property_count: 11
  slug: asap-cool-file-view
- name: FiscalCashflowView
  property_count: 8
  slug: asap-cool-fiscal-cashflow-view
- name: FiscalSummaryView
  property_count: 9
  slug: asap-cool-fiscal-summary-view
- name: FolderView
  property_count: 7
  slug: asap-cool-folder-view
- name: InboundView
  property_count: 24
  slug: asap-cool-inbound-view
- name: InvoiceView
  property_count: 7
  slug: asap-cool-invoice-view
- name: KbDocumentView
  property_count: 6
  slug: asap-cool-kb-document-view
- name: KbQaView
  property_count: 5
  slug: asap-cool-kb-qa-view
- name: MeResponse
  property_count: 17
  slug: asap-cool-me-response
- name: OauthIdentityView
  property_count: 4
  slug: asap-cool-oauth-identity-view
- name: OccurrenceView
  property_count: 6
  slug: asap-cool-occurrence-view
- name: OrgStateView
  property_count: 5
  slug: asap-cool-org-state-view
- name: PaymentMethodView
  property_count: 6
  slug: asap-cool-payment-method-view
- name: PreviewResponse
  property_count: 4
  slug: asap-cool-preview-response
- name: PreviewsView
  property_count: 3
  slug: asap-cool-previews-view
- name: ProposalView
  property_count: 19
  slug: asap-cool-proposal-view
- name: PutOrgStateRequest
  property_count: 3
  slug: asap-cool-put-org-state-request
- name: RegisterView
  property_count: 7
  slug: asap-cool-register-view
- name: RsvpView
  property_count: 10
  slug: asap-cool-rsvp-view
- name: ScheduledEmailView
  property_count: 9
  slug: asap-cool-scheduled-email-view
- name: SettingView
  property_count: 10
  slug: asap-cool-setting-view
- name: SignupRequest
  property_count: 6
  slug: asap-cool-signup-request
- name: StreamMessageRequest
  property_count: 1
  slug: asap-cool-stream-message-request
- name: SubscriptionView
  property_count: 6
  slug: asap-cool-subscription-view
- name: TaskView
  property_count: 14
  slug: asap-cool-task-view
- name: TrustedDeviceView
  property_count: 6
  slug: asap-cool-trusted-device-view
- name: UpdateAgentRequest
  property_count: 7
  slug: asap-cool-update-agent-request
- name: UpdateCompanyProfileRequest
  property_count: 38
  slug: asap-cool-update-company-profile-request
- name: UpdateEventRequest
  property_count: 15
  slug: asap-cool-update-event-request
- name: UpdateExpenseRequest
  property_count: 7
  slug: asap-cool-update-expense-request
- name: UpdateFileRequest
  property_count: 5
  slug: asap-cool-update-file-request
- name: UpdateTaskRequest
  property_count: 8
  slug: asap-cool-update-task-request
jsonld:
- class_count: 120
  name: Asap Cool Context
  property_count: 386
  slug: asap-cool-context
layout: provider
modified: '2026-11-01'
name: ASAP
nav: Providers
network: true
overview: 'ASAP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Agents API, API Keys API, Apps API, and 27 more. Tagged areas include Freelance, Billing, CRM, and Productivity.


  The ASAP catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ASAP''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, pricing, and 26 more developer resources.'
plans:
- name: ASAP Plans Pricing
  plan_count: 0
  slug: asap-cool-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: ASAP Rate Limits
  slug: asap-cool-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: ASAP API Rules
  rule_count: 60
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 19
  slug: asap-cool-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 40.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.31
  coverage:
    artifact_dirs: 35
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 33.0
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: ASAP Authentication
  slug: asap-cool-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ASAP Domain Security
  slug: asap-cool-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ASAP Vulnerability Disclosure
  slug: asap-cool-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: getting-started
  slug: asap-cool-getting-started
  url: https://artifacts.apis.io/asap-cool/skills/asap-cool-getting-started.md
slug: asap-cool
tags:
- Freelance
- Billing
- CRM
- Productivity
website: https://asap.cool/
---
