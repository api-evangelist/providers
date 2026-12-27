---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: blinkinbox-club Agentic Access
  operation_count: 19
  slug: blinkinbox-club-agentic-access
  summary_line: 19 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.blinkinbox.club/api/v1
  baseurl_source: declared
  description: The Account API from blinkinbox-club — 1 operation(s) for account.
  name: blinkinbox-club Account API
  phrasing_intents:
  - id: getAccount
    intent: View my account plan and limits
    question: Which plan am I on and what are my limits?
  phrasing_ops: 1
  slug: blinkinbox-club-account-api
- baseURL: https://api.blinkinbox.club/api/v1
  baseurl_source: declared
  description: The Domains API from blinkinbox-club — 3 operation(s) for domains.
  name: blinkinbox-club Domains API
  phrasing_intents:
  - id: listDomains
    intent: List custom domains
    question: Which custom domains have I added?
  - id: addDomain
    intent: Add a custom domain
    question: How do I add a custom domain to BlinkInbox?
  - id: verifyDomain
    intent: Re-check a domain's DNS records
    question: How do I re-verify the DNS records of a domain?
  - id: deleteDomain
    intent: Remove a custom domain
    question: How do I remove a custom domain I no longer use?
  phrasing_ops: 4
  slug: blinkinbox-club-domains-api
- baseURL: https://api.blinkinbox.club/api/v1
  baseurl_source: declared
  description: The Inboxes API from blinkinbox-club — 2 operation(s) for inboxes.
  name: blinkinbox-club Inboxes API
  phrasing_intents:
  - id: createInbox
    intent: Create a disposable inbox
    question: How do I create a disposable inbox for testing signups?
  - id: listInboxes
    intent: List disposable inboxes
    question: Which disposable inboxes do I have?
  - id: getInbox
    intent: Get a disposable inbox
    question: What is the address of a disposable inbox?
  - id: deleteInbox
    intent: Delete a disposable inbox
    question: How do I permanently delete a disposable inbox and its mail?
  phrasing_ops: 4
  slug: blinkinbox-club-inboxes-api
- baseURL: https://api.blinkinbox.club/api/v1
  baseurl_source: declared
  description: The Messages API from blinkinbox-club — 5 operation(s) for messages.
  name: blinkinbox-club Messages API
  phrasing_intents:
  - id: listMessages
    intent: List messages in an inbox
    question: What emails have arrived in my disposable inbox?
  - id: waitForMessage
    intent: Wait for a matching email to arrive
    question: How do I pause until a verification email arrives in my disposable inbox?
  - id: getLatestOtp
    intent: Get the latest OTP code or verification link
    question: Where do I read the one-time code from a verification email?
  - id: getMessage
    intent: Get a full email message
    question: Can I read the full text of one email in a disposable inbox?
  - id: deleteMessage
    intent: Delete an email from a disposable inbox
    question: How do I clear an old verification email out of my disposable inbox?
  - id: downloadAttachment
    intent: Download an attachment from an email
    question: How do I download the file attached to a verification email?
  phrasing_ops: 6
  slug: blinkinbox-club-messages-api
- baseURL: https://api.blinkinbox.club/api/v1
  baseurl_source: declared
  description: The Webhooks API from blinkinbox-club — 3 operation(s) for webhooks.
  name: blinkinbox-club Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are set up to receive my inbox deliveries?
  - id: createWebhook
    intent: Create a webhook
    question: How do I get BlinkInbox deliveries sent to my own URL?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving deliveries?
  - id: testWebhook
    intent: Send a test event to a webhook
    question: Can I send a test delivery to check my webhook works?
  phrasing_ops: 4
  slug: blinkinbox-club-webhooks-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/blinkinbox-club/capabilities/blinkinbox-club-capability-edges.yml
  title: blinkinbox-club Business Capability Map
  type: CapabilityMap
  url: capabilities/blinkinbox-club-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blinkinbox-club/agentic-access/blinkinbox-club-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blinkinbox-club-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/blinkinbox-club/plans/blinkinbox-club-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blinkinbox-club-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blinkinbox-club/rules/blinkinbox-club-rules.yml
  title: ''
  type: Spectral
  url: rules/blinkinbox-club-rules.yml
- group: design
  href: https://artifacts.apis.io/blinkinbox-club/json-ld/blinkinbox-club-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blinkinbox-club-context.jsonld
- group: design
  href: https://artifacts.apis.io/blinkinbox-club/vocabulary/blinkinbox-club-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blinkinbox-club-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/blinkinbox-club/data-model/blinkinbox-club-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blinkinbox-club-data-model.yml
- group: design
  href: https://artifacts.apis.io/blinkinbox-club/errors/blinkinbox-club-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blinkinbox-club-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blinkinbox-club/conformance/blinkinbox-club-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blinkinbox-club-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blinkinbox-club/llms/blinkinbox-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blinkinbox-club-llms.txt
- group: agent
  href: https://artifacts.apis.io/blinkinbox-club/well-known/blinkinbox-club-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blinkinbox-club-well-known.yml
- group: other
  href: https://artifacts.apis.io/blinkinbox-club/hosts/blinkinbox-club-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blinkinbox-club-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blinkinbox.club/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blinkinbox.club/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://blinkinbox.club/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://blinkinbox.club/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://blinkinbox.club/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://blinkinbox.club/developers
- group: auth
  href: https://artifacts.apis.io/blinkinbox-club/authentication/blinkinbox-club-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blinkinbox-club-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blinkinbox-club/security/blinkinbox-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blinkinbox-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blinkinbox.club/
- group: commercial
  href: https://artifacts.apis.io/blinkinbox-club/terms/blinkinbox-club-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blinkinbox-club-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blinkinbox-club/privacy/blinkinbox-club-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blinkinbox-club-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blinkinbox-club/eligibility/blinkinbox-club-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blinkinbox-club-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blinkinbox-club/ai-preferences/blinkinbox-club-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blinkinbox-club-ai-preferences.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.blinkinbox.club/api/mcp
  - status: 200
    url: https://blinkinbox.club/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: BlinkInbox provides a free temporary disposable email service with an API and MCP server for developers. It offers instant inboxes without signup, OTP and magic‑link extraction, and tiered pricing for higher limits. The REST API enables end‑to‑end testing, while the MCP server supports AI agents. Features include customizable address prefixes, domain‑based inboxes for paid plans, and automatic email deletion after expiry.
finops:
- has_sources: true
  method: derived
  name: blinkinbox-club Finops
  primary_unit: seat
  service_category: ''
  slug: blinkinbox-club-finops
  template: false
image: https://blinkinbox.club/og-image.png
json_schemas:
- name: Domain
  property_count: 6
  slug: blinkinbox-club-domain
- name: Inbox
  property_count: 9
  slug: blinkinbox-club-inbox
- name: Message
  property_count: 15
  slug: blinkinbox-club-message
- name: MessageSummary
  property_count: 10
  slug: blinkinbox-club-message-summary
- name: Otp
  property_count: 6
  slug: blinkinbox-club-otp
- name: Webhook
  property_count: 8
  slug: blinkinbox-club-webhook
jsonld:
- class_count: 7
  name: Blinkinbox Club Context
  property_count: 32
  slug: blinkinbox-club-context
layout: provider
modified: '2026-10-30'
name: blinkinbox-club
nav: Providers
network: true
overview: 'blinkinbox-club publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Domains API, Inboxes API, and 2 more. Tagged areas include Email, MCP, Developer Tools, and Disposable.


  The blinkinbox-club catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  blinkinbox-club''s developer surface includes pricing, documentation, getting-started guide, API reference, authentication, and 20 more developer resources.'
plans:
- name: blinkinbox-club Plans Pricing
  plan_count: 4
  slug: blinkinbox-club-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: blinkinbox-club API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: blinkinbox-club-rules
score:
  band: developing
  composite: 48.3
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
    base: 48.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.34
  coverage:
    artifact_dirs: 32
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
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
screenshot: https://apis.io/screenshots/blinkinbox-club/blinkinbox-club-2026-11-03T121934.png
security:
- kind: authentication
  name: blinkinbox-club Authentication
  slug: blinkinbox-club-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: blinkinbox-club Domain Security
  slug: blinkinbox-club-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blinkinbox-club
tags:
- Email
- MCP
- Developer Tools
- Disposable
website: https://blinkinbox.club/
---
