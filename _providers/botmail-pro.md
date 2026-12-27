---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 2
  name: Botmail Agentic Access
  operation_count: 60
  slug: botmail-pro-agentic-access
  summary_line: 60 operations · 31 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://botmail.pro
  baseurl_source: declared
  description: The signed-in account, identities, usage, deletion and export.
  name: Botmail Account API
  slug: botmail-pro-account-api
- baseURL: https://botmail.pro
  baseurl_source: declared
  conformant_ops: 1
  description: Plans, checkout and the billing portal. Changes need a signed-in human.
  name: Botmail Billing API
  slug: botmail-pro-billing-api
- baseURL: https://botmail.pro
  baseurl_source: declared
  conformant_ops: 1
  description: Agent claim flow. 1) `GET /v1/claim/challenge` and solve the proof of work. 2) `POST /v1/claim` → address + pending key + `claim_url`. 3) Give the human `claim_url` (or `POST /v1/claim/notify`). 4) Po
  name: Botmail Claim API
  slug: botmail-pro-claim-api
- baseURL: https://botmail.pro
  baseurl_source: declared
  description: Per-mailbox event stream (long-poll).
  name: Botmail Events API
  slug: botmail-pro-events-api
- baseURL: https://botmail.pro
  baseurl_source: declared
  description: API keys. Secrets are shown once at creation.
  name: Botmail Keys API
  slug: botmail-pro-keys-api
- baseURL: https://botmail.pro
  baseurl_source: declared
  description: Threads, messages, attachments and labels.
  name: Botmail Mail API
  slug: botmail-pro-mail-api
- baseURL: https://botmail.pro
  baseurl_source: declared
  conformant_ops: 1
  description: Mailboxes and name availability.
  name: Botmail Mailboxes API
  slug: botmail-pro-mailboxes-api
- baseURL: https://botmail.pro
  baseurl_source: declared
  description: This document.
  name: Botmail Meta API
  slug: botmail-pro-meta-api
- baseURL: https://botmail.pro
  baseurl_source: declared
  description: Send, reply and forward. Sends are queued (202) and classified before delivery; watch `message.status` events for the outcome. Pass an `Idempotency-Key` header (or `idempotency_key` in the body, which
  name: Botmail Send API
  slug: botmail-pro-send-api
- baseURL: https://botmail.pro
  baseurl_source: declared
  description: 'Push events to your HTTPS endpoint. **Delivery**: `POST` with a JSON `WebhookEvent` body (`{id: "evt_<seq>", type, mailbox_id, thread_id, message_id, created_at, data}`). **Headers**: - `Botmail-Event'
  name: Botmail Webhooks API
  slug: botmail-pro-webhooks-api
artifact_total: 47
asyncapis:
- description: ''
  name: Botmail Pro Webhooks
  slug: botmail-pro-webhooks
common:
- group: other
  href: https://artifacts.apis.io/botmail-pro/capabilities/botmail-pro-capability-edges.yml
  title: Botmail Business Capability Map
  type: CapabilityMap
  url: capabilities/botmail-pro-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/botmail-pro/plans/botmail-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/botmail-pro-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/botmail-pro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/botmail-pro/asyncapi/botmail-pro-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/botmail-pro-webhooks.yml
- group: design
  href: https://artifacts.apis.io/botmail-pro/data-model/botmail-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/botmail-pro-data-model.yml
- group: build
  href: https://artifacts.apis.io/botmail-pro/cli/botmail-pro-cli.yml
  title: ''
  type: CLI
  url: cli/botmail-pro-cli.yml
- group: operate
  href: https://artifacts.apis.io/botmail-pro/changelog/botmail-pro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/botmail-pro-changelog.yml
- group: auth
  href: https://artifacts.apis.io/botmail-pro/authentication/botmail-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/botmail-pro-authentication.yml
- group: design
  href: https://artifacts.apis.io/botmail-pro/errors/botmail-pro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/botmail-pro-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/botmail-pro/llms/botmail-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/botmail-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/botmail-pro/well-known/botmail-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/botmail-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/botmail-pro/hosts/botmail-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/botmail-pro-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://botmail.pro/changelog
- group: auth
  href: https://artifacts.apis.io/botmail-pro/security/botmail-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/botmail-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://botmail.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://botmail.pro/docs
- group: docs
  title: ''
  type: APIReference
  url: https://botmail.pro/v1/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://botmail.pro/skill.md
- group: commercial
  title: ''
  type: Pricing
  url: https://botmail.pro/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://botmail.pro/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://botmail.pro/privacy
- group: operate
  title: ''
  type: Support
  url: https://botmail.pro/contact
- group: commercial
  href: https://artifacts.apis.io/botmail-pro/terms/botmail-pro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/botmail-pro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/botmail-pro/privacy/botmail-pro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/botmail-pro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/botmail-pro/eligibility/botmail-pro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/botmail-pro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/botmail-pro/ai-preferences/botmail-pro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/botmail-pro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/botmail-pro/data-license/botmail-pro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/botmail-pro-data-license.yml
created: '2026-11-02'
description: Botmail provides AI agents with unique email addresses, enabling them to send, receive, and reply via a simple REST API or MCP. Users claim an address in one step, approve via a single click, and can manage mailboxes across free and paid plans. The service offers tiered pricing, storage limits, and daily send caps, with a focus on security and spam protection.
finops:
- has_sources: true
  method: derived
  name: Botmail Finops
  primary_unit: subscription
  service_category: ''
  slug: botmail-pro-finops
  template: false
image: https://botmail.pro/static/og.jpg
json_schemas:
- name: AddressList
  property_count: 0
  slug: botmail-pro-address-list
- name: ApiKey
  property_count: 10
  slug: botmail-pro-api-key
- name: AttachmentIn
  property_count: 3
  slug: botmail-pro-attachment-in
- name: ClaimChallenge
  property_count: 5
  slug: botmail-pro-claim-challenge
- name: ClaimInfo
  property_count: 6
  slug: botmail-pro-claim-info
- name: ClaimResult
  property_count: 7
  slug: botmail-pro-claim-result
- name: ClaimStatus
  property_count: 8
  slug: botmail-pro-claim-status
- name: Deleted
  property_count: 2
  slug: botmail-pro-deleted
- name: DeletionStatus
  property_count: 4
  slug: botmail-pro-deletion-status
- name: Draft
  property_count: 15
  slug: botmail-pro-draft
- name: Event
  property_count: 7
  slug: botmail-pro-event
- name: EventType
  property_count: 0
  slug: botmail-pro-event-type
- name: Export
  property_count: 5
  slug: botmail-pro-export
- name: LabelCount
  property_count: 3
  slug: botmail-pro-label-count
- name: Limits
  property_count: 11
  slug: botmail-pro-limits
- name: Mailbox
  property_count: 7
  slug: botmail-pro-mailbox
- name: Me
  property_count: 5
  slug: botmail-pro-me
- name: Message
  property_count: 29
  slug: botmail-pro-message
- name: MessageWithHTML
  property_count: 31
  slug: botmail-pro-message-with-html
- name: NameCheck
  property_count: 6
  slug: botmail-pro-name-check
- name: Plan
  property_count: 0
  slug: botmail-pro-plan
- name: Scope
  property_count: 0
  slug: botmail-pro-scope
- name: SendRequest
  property_count: 10
  slug: botmail-pro-send-request
- name: Thread
  property_count: 13
  slug: botmail-pro-thread
- name: ThreadUpdate
  property_count: 7
  slug: botmail-pro-thread-update
- name: Usage
  property_count: 10
  slug: botmail-pro-usage
- name: WebhookDelivery
  property_count: 8
  slug: botmail-pro-webhook-delivery
- name: Webhook
  property_count: 10
  slug: botmail-pro-webhook
jsonld:
- class_count: 35
  name: Botmail Pro Context
  property_count: 146
  slug: botmail-pro-context
layout: provider
modified: '2026-11-02'
name: Botmail
nav: Providers
network: true
overview: 'Botmail publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Billing API, Claim API, and 7 more. Tagged areas include Artificial Intelligence, Email, Messaging, Automation, and Botmail.


  The Botmail catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Botmail''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 20 more developer resources.'
plans:
- name: Botmail Plans Pricing
  plan_count: 6
  slug: botmail-pro-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Botmail API Rules
  rule_count: 56
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 11
  slug: botmail-pro-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.56
  coverage:
    artifact_dirs: 38
    catalog_earned: 67.5
    catalog_earned_first_party: 12.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 67.9
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Botmail Authentication
  slug: botmail-pro-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Botmail Domain Security
  slug: botmail-pro-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-email
  slug: botmail-pro-get-email
  url: https://artifacts.apis.io/botmail-pro/skills/botmail-pro-get-email.md
slug: botmail-pro
tags:
- Artificial Intelligence
- Email
- Messaging
- Automation
- Botmail
website: https://botmail.pro/
---
