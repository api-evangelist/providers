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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: EmailConnect by XADI Agentic Access
  operation_count: 25
  slug: emailconnect-agentic-access
  summary_line: 25 operations · 14 acting
api_count: 1
apis:
- baseURL: https://app.emailconnect.eu
  baseurl_source: declared
  description: 'Look up one email and its stored attachments with their fetch counts, or delete it after processing. Looking up requires the `logs:read` API key scope, which includes stored message content. Deleting '
  name: EmailConnect by XADI API v1 - Emails API
  phrasing_intents:
  - id: getApiV1EmailsByMessageId
    intent: Get one email's delivery log
    question: Did a specific email get delivered, and what was the last error?
  - id: deleteApiV1EmailsByMessageId
    intent: Delete an email and its attachments
    question: Can I permanently delete an email and all its attachments?
  - id: getApiV1EmailsByMessageIdAttachments
    intent: List an email's stored attachments
    question: Which attachments were stored for an email?
  - id: getApiV1AttachmentsByFileId
    intent: Get one stored attachment
    question: Where is a stored attachment and how many times was its link fetched?
  phrasing_ops: 4
  slug: emailconnect-api-v1-emails-api
- baseURL: https://app.emailconnect.eu
  baseurl_source: declared
  description: Programmatic access to email processing logs with filtering and retry capabilities. Requires `logs:read` or `logs:retry` API key scope. `logs:read` reads delivery logs, including stored message conten
  name: EmailConnect by XADI API v1 - Logs API
  phrasing_intents:
  - id: getApiV1Logs
    intent: List email delivery logs
    question: Which emails were rejected by an alias rule or spam score?
  - id: postApiV1LogsByMessageIdRetry
    intent: Retry or replay a webhook delivery
    question: How do I resend a webhook that failed or expired?
  phrasing_ops: 2
  slug: emailconnect-api-v1-logs-api
- baseURL: https://app.emailconnect.eu
  baseurl_source: declared
  description: Programmatic access to usage metrics and statistics. Requires `metrics:read` API key scope.
  name: EmailConnect by XADI API v1 - Metrics API
  phrasing_intents:
  - id: getApiV1Metrics
    intent: Get email usage metrics
    question: How many emails has my account processed this month?
  phrasing_ops: 1
  slug: emailconnect-api-v1-metrics-api
- baseURL: https://app.emailconnect.eu
  baseurl_source: declared
  description: Create and manage email aliases for your verified domains. Route specific email addresses to different webhooks.
  name: EmailConnect by XADI User Aliases API
  phrasing_intents:
  - id: getApiAliases
    intent: List email aliases for a domain
    question: Which email aliases are set up for one of my domains?
  - id: postApiAliases
    intent: Create an email alias
    question: How do I create a new email alias for a domain?
  - id: getApiAliasesByAliasId
    intent: Get an email alias's details
    question: What destination and settings does a specific alias have?
  - id: putApiAliasesByAliasId
    intent: Update an email alias
    question: How do I change where an existing alias forwards mail?
  - id: deleteApiAliasesByAliasId
    intent: Delete an email alias
    question: How do I delete an email alias I no longer need?
  phrasing_ops: 5
  slug: emailconnect-user-aliases-api
- baseURL: https://app.emailconnect.eu
  baseurl_source: declared
  description: Manage your email domains. Add domains, verify ownership, and configure email routing.
  name: EmailConnect by XADI User Domains API
  phrasing_intents:
  - id: getApiDomains
    intent: List domains on my account
    question: Which domains do I own on EmailConnect?
  - id: postApiDomains
    intent: Add a new domain to my account
    question: How do I add a new domain to my account?
  - id: getApiDomainsByDomainId
    intent: Get a domain's details and verification status
    question: Has my domain been verified yet?
  - id: deleteApiDomainsByDomainId
    intent: Delete a domain and its aliases
    question: How do I remove a domain and all its aliases?
  - id: putApiDomainsByDomainIdStatus
    intent: Turn a domain on or off
    question: Can I pause a domain without deleting it?
  - id: postApiDomainsByDomainIdVerify
    intent: Trigger verification of a domain
    question: My domain's DNS records are set, how do I verify it?
  - id: putApiDomainsByDomainIdWebhook
    intent: Change a domain's webhook
    question: Can I point a domain's webhook at a different URL?
  phrasing_ops: 7
  slug: emailconnect-user-domains-api
- baseURL: https://app.emailconnect.eu
  baseurl_source: declared
  description: Configure webhook endpoints to receive email data. Set up multiple webhooks per domain for different processing needs.
  name: EmailConnect by XADI User Webhooks API
  phrasing_intents:
  - id: getApiWebhooks
    intent: List my email data webhooks
    question: Which webhooks have I set up to receive email data?
  - id: postApiWebhooks
    intent: Create a webhook to receive email data
    question: How do I get email data pushed to my own server?
  - id: getApiWebhooksByWebhookId
    intent: Get one email data webhook
    question: What URL and description does one of my webhooks have?
  - id: putApiWebhooksByWebhookId
    intent: Update a webhook's URL or description
    question: Can I change the URL a webhook posts to?
  - id: deleteApiWebhooksByWebhookId
    intent: Delete an email data webhook
    question: How do I stop receiving email data by deleting a webhook?
  phrasing_ops: 5
  slug: emailconnect-user-webhooks-api
- baseURL: https://app.emailconnect.eu
  baseurl_source: declared
  description: Atomic operations for creating webhooks and aliases together. Ideal for n8n integrations and simplified setup workflows.
  name: EmailConnect by XADI Webhook Alias API
  phrasing_intents:
  - id: postApiWebhooksAlias
    intent: Create a catch-all or specific alias with a webhook
    question: How do I get every email sent to a domain delivered to my webhook?
  phrasing_ops: 1
  slug: emailconnect-webhook-alias-api
artifact_total: 24
asyncapis:
- description: ''
  name: Emailconnect Webhooks
  slug: emailconnect-webhooks
common:
- group: other
  href: https://artifacts.apis.io/emailconnect/capabilities/emailconnect-capability-edges.yml
  title: EmailConnect by XADI Business Capability Map
  type: CapabilityMap
  url: capabilities/emailconnect-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/emailconnect/agentic-access/emailconnect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emailconnect-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/emailconnect/plans/emailconnect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emailconnect-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/emailconnect/rules/emailconnect-rules.yml
  title: ''
  type: Spectral
  url: rules/emailconnect-rules.yml
- group: design
  href: https://artifacts.apis.io/emailconnect/json-ld/emailconnect-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emailconnect-context.jsonld
- group: design
  href: https://artifacts.apis.io/emailconnect/vocabulary/emailconnect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emailconnect-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/emailconnect/asyncapi/emailconnect-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/emailconnect-webhooks.yml
- group: design
  href: https://artifacts.apis.io/emailconnect/data-model/emailconnect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emailconnect-data-model.yml
- group: operate
  href: https://artifacts.apis.io/emailconnect/changelog/emailconnect-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/emailconnect-changelog.yml
- group: auth
  href: https://artifacts.apis.io/emailconnect/authentication/emailconnect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emailconnect-authentication.yml
- group: design
  href: https://artifacts.apis.io/emailconnect/errors/emailconnect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emailconnect-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emailconnect/conformance/emailconnect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emailconnect-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emailconnect/llms/emailconnect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emailconnect-llms.txt
- group: auth
  href: https://artifacts.apis.io/emailconnect/well-known/emailconnect-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/emailconnect-security.txt
- group: auth
  href: https://artifacts.apis.io/emailconnect/well-known/emailconnect-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/emailconnect-app-security.txt
- group: agent
  href: https://artifacts.apis.io/emailconnect/well-known/emailconnect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emailconnect-well-known.yml
- group: other
  href: https://artifacts.apis.io/emailconnect/hosts/emailconnect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emailconnect-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.emailconnect.eu/
- group: auth
  title: ''
  type: Security
  url: https://emailconnect.eu/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://emailconnect.eu/changelog/
- group: auth
  href: https://artifacts.apis.io/emailconnect/security/emailconnect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/emailconnect-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/emailconnect/security/emailconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emailconnect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emailconnect.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://emailconnect.eu/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://emailconnect.eu/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://emailconnect.eu/learn/guides/
- group: operate
  title: ''
  type: Support
  url: https://emailconnect.eu/help/
- group: company
  title: ''
  type: Blog
  url: https://emailconnect.eu/learn/
- group: commercial
  title: ''
  type: Pricing
  url: https://emailconnect.eu/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://emailconnect.eu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emailconnect.eu/privacy-promise/
- group: other
  href: https://artifacts.apis.io/emailconnect/privacy/emailconnect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emailconnect-privacy-policy.yml
created: '2026-10-16'
description: EmailConnect by XADI provides EU‑hosted inbound email processing that forwards messages to webhooks. It offers use‑case specific solutions such as enterprise calendar integration, centralized issue tracking, financial document automation, HOA support, and insurance claims intake. The platform emphasizes data residency, AI‑assisted ticket handling, and compliance with EU digital‑sovereignty regulations. Users can try the service for free, explore pricing, and access extensive guides, comparisons, and security documentation.
finops:
- has_sources: true
  method: derived
  name: EmailConnect by XADI Finops
  primary_unit: subscription
  service_category: ''
  slug: emailconnect-finops
  template: false
image: https://emailconnect.eu/og-image.png
json_schemas:
- name: Alias
  property_count: 10
  slug: emailconnect-alias
- name: AttachmentInfo
  property_count: 13
  slug: emailconnect-attachment-info
- name: CreateDomainPayload
  property_count: 7
  slug: emailconnect-create-domain-payload
- name: CreateWebhookAliasRequest
  property_count: 7
  slug: emailconnect-create-webhook-alias-request
- name: Domain
  property_count: 20
  slug: emailconnect-domain
- name: EmailLog
  property_count: 18
  slug: emailconnect-email-log
- name: Webhook
  property_count: 11
  slug: emailconnect-webhook
jsonld:
- class_count: 15
  name: Emailconnect Context
  property_count: 73
  slug: emailconnect-context
layout: provider
modified: '2026-10-16'
name: EmailConnect by XADI
nav: Providers
network: true
overview: 'EmailConnect by XADI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including API v1 - Emails API, API v1 - Logs API, API v1 - Metrics API, and 4 more. Tagged areas include Company, Email, Webhook, EU, and Compliance.


  The EmailConnect by XADI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  EmailConnect by XADI''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 25 more developer resources.'
plans:
- name: EmailConnect by XADI Plans Pricing
  plan_count: 4
  slug: emailconnect-plans-pricing
- name: EmailConnect by XADI Price Estimates
  plan_count: 0
  slug: emailconnect-price-estimates
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: EmailConnect by XADI API Rules
  rule_count: 16
  severity_counts:
    error: 13
    hint: 0
    info: 2
    warn: 1
  slug: emailconnect-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.09
  coverage:
    artifact_dirs: 32
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 77.0
    developer_ergonomics: 46.5
    discoverability: 83.9
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 62.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/emailconnect/emailconnect-2026-11-03T131444.png
security:
- kind: authentication
  name: EmailConnect by XADI Authentication
  slug: emailconnect-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EmailConnect by XADI Domain Security
  slug: emailconnect-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: EmailConnect by XADI Vulnerability Disclosure
  slug: emailconnect-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: emailconnect
tags:
- Company
- Email
- Webhook
- EU
- Compliance
website: https://emailconnect.eu/
---
