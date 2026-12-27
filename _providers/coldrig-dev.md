---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 2
  name: Coldrig Agentic Access
  operation_count: 64
  slug: coldrig-dev-agentic-access
  summary_line: 64 operations · 41 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.coldrig.dev
  baseurl_source: declared
  description: The account API from Coldrig — 8 operation(s) for account.
  name: Coldrig Account API
  slug: coldrig-dev-account-api
- baseURL: https://api.coldrig.dev
  baseurl_source: declared
  description: The bootstrap API from Coldrig — 1 operation(s) for bootstrap.
  name: Coldrig Bootstrap API
  slug: coldrig-dev-bootstrap-api
- baseURL: https://api.coldrig.dev
  baseurl_source: declared
  description: The byo-domains API from Coldrig — 6 operation(s) for byo-domains.
  name: Coldrig Byo Domains API
  slug: coldrig-dev-byo-domains-api
- baseURL: https://api.coldrig.dev
  baseurl_source: declared
  description: The campaigns API from Coldrig — 13 operation(s) for campaigns.
  name: Coldrig Campaigns API
  slug: coldrig-dev-campaigns-api
- baseURL: https://api.coldrig.dev
  baseurl_source: declared
  description: The compliance API from Coldrig — 1 operation(s) for compliance.
  name: Coldrig Compliance API
  slug: coldrig-dev-compliance-api
- baseURL: https://api.coldrig.dev
  baseurl_source: declared
  description: The dashboard API from Coldrig — 5 operation(s) for dashboard.
  name: Coldrig Dashboard API
  slug: coldrig-dev-dashboard-api
- baseURL: https://api.coldrig.dev
  baseurl_source: declared
  description: The inbox API from Coldrig — 6 operation(s) for inbox.
  name: Coldrig Inbox API
  slug: coldrig-dev-inbox-api
- baseURL: https://api.coldrig.dev
  baseurl_source: declared
  description: The infrastructure API from Coldrig — 3 operation(s) for infrastructure.
  name: Coldrig Infrastructure API
  slug: coldrig-dev-infrastructure-api
- baseURL: https://api.coldrig.dev
  baseurl_source: declared
  description: The leads API from Coldrig — 3 operation(s) for leads.
  name: Coldrig Leads API
  slug: coldrig-dev-leads-api
- baseURL: https://api.coldrig.dev
  baseurl_source: declared
  description: The messages API from Coldrig — 4 operation(s) for messages.
  name: Coldrig Messages API
  slug: coldrig-dev-messages-api
- baseURL: https://api.coldrig.dev
  baseurl_source: declared
  description: The sandbox API from Coldrig — 1 operation(s) for sandbox.
  name: Coldrig Sandbox API
  slug: coldrig-dev-sandbox-api
- baseURL: https://api.coldrig.dev
  baseurl_source: declared
  description: The webhooks API from Coldrig — 2 operation(s) for webhooks.
  name: Coldrig Webhooks API
  slug: coldrig-dev-webhooks-api
artifact_total: 70
common:
- group: other
  href: https://artifacts.apis.io/coldrig-dev/capabilities/coldrig-dev-capability-edges.yml
  title: Coldrig Business Capability Map
  type: CapabilityMap
  url: capabilities/coldrig-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coldrig-dev/agentic-access/coldrig-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coldrig-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/coldrig-dev/plans/coldrig-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coldrig-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coldrig-dev/rules/coldrig-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/coldrig-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/coldrig-dev/json-ld/coldrig-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coldrig-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/coldrig-dev/vocabulary/coldrig-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coldrig-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coldrig-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coldrig-dev/data-model/coldrig-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coldrig-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/coldrig-dev/conventions/coldrig-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coldrig-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/coldrig-dev/conventions/coldrig-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coldrig-dev-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://coldrig.dev/security
- group: auth
  href: https://artifacts.apis.io/coldrig-dev/authentication/coldrig-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coldrig-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/coldrig-dev/errors/coldrig-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coldrig-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coldrig-dev/conformance/coldrig-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coldrig-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coldrig-dev/llms/coldrig-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coldrig-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/coldrig-dev/well-known/coldrig-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coldrig-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/coldrig-dev/hosts/coldrig-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coldrig-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/coldrig-dev/vendors/coldrig-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coldrig-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coldrig.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://coldrig.dev/support
- group: operate
  title: ''
  type: StatusPage
  url: https://coldrig.dev/status
- group: start
  title: ''
  type: SignUp
  url: https://coldrig.dev/signup
- group: auth
  title: ''
  type: Security
  url: https://coldrig.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coldrig.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://coldrig.dev/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://coldrig.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://coldrig.dev/connect
- group: docs
  title: ''
  type: APIReference
  url: https://coldrig.dev/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/coldrig-dev/security/coldrig-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coldrig-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coldrig-dev/security/coldrig-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coldrig-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coldrig-dev/security/coldrig-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coldrig-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coldrig.dev/
- group: commercial
  href: https://artifacts.apis.io/coldrig-dev/terms/coldrig-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coldrig-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coldrig-dev/privacy/coldrig-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coldrig-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coldrig-dev/eligibility/coldrig-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coldrig-dev-eligibility.yml
created: '2026-11-04'
description: Coldrig provides AI-powered cold email infrastructure, enabling agents to manage domains, mailboxes, warmup, campaigns, and automated replies. The platform integrates with AI models like Codex, Claude Code, and Cursor, offering a unified system for outreach automation and response handling. It aims to simplify cold outreach for developers and marketers by leveraging advanced language models to generate personalized email content and manage campaign workflows.
finops:
- has_sources: true
  method: derived
  name: Coldrig Finops
  primary_unit: subscription
  service_category: ''
  slug: coldrig-dev-finops
  template: false
image: https://coldrig.dev/assets/og-image.png
json_schemas:
- name: AckMessageResult
  property_count: 2
  slug: coldrig-dev-ack-message-result
- name: ActivityPage
  property_count: 2
  slug: coldrig-dev-activity-page
- name: CampaignPreview
  property_count: 10
  slug: coldrig-dev-campaign-preview
- name: CancelResult
  property_count: 5
  slug: coldrig-dev-cancel-result
- name: CheckoutResult
  property_count: 4
  slug: coldrig-dev-checkout-result
- name: ContactOperatorInput
  property_count: 2
  slug: coldrig-dev-contact-operator-input
- name: ContactOperatorResult
  property_count: 3
  slug: coldrig-dev-contact-operator-result
- name: DashboardSessionInput
  property_count: 1
  slug: coldrig-dev-dashboard-session-input
- name: DashboardViewCreateInput
  property_count: 3
  slug: coldrig-dev-dashboard-view-create-input
- name: DashboardViewDetail
  property_count: 9
  slug: coldrig-dev-dashboard-view-detail
- name: DashboardViewSummary
  property_count: 7
  slug: coldrig-dev-dashboard-view-summary
- name: DashboardViewUpdateInput
  property_count: 4
  slug: coldrig-dev-dashboard-view-update-input
- name: LaunchCampaignInput
  property_count: 12
  slug: coldrig-dev-launch-campaign-input
- name: LaunchedCampaign
  property_count: 11
  slug: coldrig-dev-launched-campaign
- name: LeadDispositionView
  property_count: 6
  slug: coldrig-dev-lead-disposition-view
- name: LeadInput
  property_count: 5
  slug: coldrig-dev-lead-input
- name: LeadListPage
  property_count: 2
  slug: coldrig-dev-lead-list-page
- name: MailboxBilling
  property_count: 5
  slug: coldrig-dev-mailbox-billing
- name: MarkInput
  property_count: 1
  slug: coldrig-dev-mark-input
- name: MessageListPage
  property_count: 2
  slug: coldrig-dev-message-list-page
- name: ReplyInput
  property_count: 1
  slug: coldrig-dev-reply-input
- name: ReplyResult
  property_count: 2
  slug: coldrig-dev-reply-result
- name: SetupInfrastructureInput
  property_count: 13
  slug: coldrig-dev-setup-infrastructure-input
- name: SignupInput
  property_count: 3
  slug: coldrig-dev-signup-input
- name: SubmitFeedbackInput
  property_count: 2
  slug: coldrig-dev-submit-feedback-input
- name: SubmitFeedbackResult
  property_count: 2
  slug: coldrig-dev-submit-feedback-result
- name: SuppressLeadInput
  property_count: 3
  slug: coldrig-dev-suppress-lead-input
- name: SuppressLeadResult
  property_count: 2
  slug: coldrig-dev-suppress-lead-result
- name: ThreadLabelInput
  property_count: 1
  slug: coldrig-dev-thread-label-input
- name: UpdateLeadInput
  property_count: 6
  slug: coldrig-dev-update-lead-input
- name: WebhookCreateInput
  property_count: 4
  slug: coldrig-dev-webhook-create-input
- name: WebhookCreateResponse
  property_count: 10
  slug: coldrig-dev-webhook-create-response
- name: WebhookDetail
  property_count: 3
  slug: coldrig-dev-webhook-detail
- name: WebhookSummary
  property_count: 9
  slug: coldrig-dev-webhook-summary
- name: WebhookUpdateInput
  property_count: 4
  slug: coldrig-dev-webhook-update-input
- name: WebhookUpdateResponse
  property_count: 10
  slug: coldrig-dev-webhook-update-response
jsonld:
- class_count: 76
  name: Coldrig Dev Context
  property_count: 253
  slug: coldrig-dev-context
layout: provider
modified: '2026-11-04'
name: Coldrig
nav: Providers
network: true
overview: 'Coldrig publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Bootstrap API, Byo Domains API, and 9 more. Tagged areas include Cold Email, Outreach, AI Agents, and Email Infrastructure.


  The Coldrig catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coldrig''s developer surface includes authentication, support, signup flow, pricing, documentation, getting-started guide, API reference, and 28 more developer resources.'
plans:
- name: Coldrig Plans Pricing
  plan_count: 4
  slug: coldrig-dev-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Coldrig Rate Limits
  slug: coldrig-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Coldrig API Rules
  rule_count: 59
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 11
  slug: coldrig-dev-rules
scopes:
- name: Coldrig Scopes
  scope_count: 2
  slug: coldrig-dev-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 69.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 64.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.26
  coverage:
    artifact_dirs: 40
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 35.6
    contract_quality: 70.2
    developer_ergonomics: 55.2
    discoverability: 64.3
    operational_transparency: 52.4
  previous_composite: 69.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Coldrig Authentication
  slug: coldrig-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Coldrig Domain Security
  slug: coldrig-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Coldrig Vulnerability Disclosure
  slug: coldrig-dev-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Coldrig Trust Center
  slug: coldrig-dev-trust-center
  summary_line: trust center published
skill_count: 11
skills:
- name: bring-your-own-domain
  slug: coldrig-dev-bring-your-own-domain
  url: https://artifacts.apis.io/coldrig-dev/skills/coldrig-dev-bring-your-own-domain.md
- name: coldrig-dev-go-live-and-manage-billing
  slug: coldrig-dev-go-live-and-manage-billing
  url: https://artifacts.apis.io/coldrig-dev/skills/coldrig-dev-go-live-and-manage-billing.md
- name: coldrig-dev-handle-messages
  slug: coldrig-dev-handle-messages
  url: https://artifacts.apis.io/coldrig-dev/skills/coldrig-dev-handle-messages.md
- name: launch-and-monitor-campaign
  slug: coldrig-dev-launch-and-monitor-campaign
  url: https://artifacts.apis.io/coldrig-dev/skills/coldrig-dev-launch-and-monitor-campaign.md
- name: coldrig-dev-manage-webhook-subscription
  slug: coldrig-dev-manage-webhook-subscription
  url: https://artifacts.apis.io/coldrig-dev/skills/coldrig-dev-manage-webhook-subscription.md
- name: provision-sending-infrastructure
  slug: coldrig-dev-provision-sending-infrastructure
  url: https://artifacts.apis.io/coldrig-dev/skills/coldrig-dev-provision-sending-infrastructure.md
- name: push-events-to-webhook
  slug: coldrig-dev-push-events-to-webhook
  url: https://artifacts.apis.io/coldrig-dev/skills/coldrig-dev-push-events-to-webhook.md
- name: coldrig-dev-reply-to-thread
  slug: coldrig-dev-reply-to-thread
  url: https://artifacts.apis.io/coldrig-dev/skills/coldrig-dev-reply-to-thread.md
- name: coldrig-dev-run-the-test-mode-demo
  slug: coldrig-dev-run-the-test-mode-demo
  url: https://artifacts.apis.io/coldrig-dev/skills/coldrig-dev-run-the-test-mode-demo.md
- name: triage-replies
  slug: coldrig-dev-triage-replies
  url: https://artifacts.apis.io/coldrig-dev/skills/coldrig-dev-triage-replies.md
- name: coldrig-dev-view-billing
  slug: coldrig-dev-view-billing
  url: https://artifacts.apis.io/coldrig-dev/skills/coldrig-dev-view-billing.md
slug: coldrig-dev
tags:
- Cold Email
- Outreach
- AI Agents
- Email Infrastructure
website: https://coldrig.dev/
---
