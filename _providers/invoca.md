---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://invoca.net
  baseurl_source: declared
  description: Messages
  name: Invoca Messages API
  phrasing_intents:
  - id: getMessages
    intent: List SMS messages
    question: How do I see all the text messages sent through Invoca?
  - id: postMessages
    intent: Send an SMS message
    question: How do I send a text message to a contact?
  - id: getMessagesPhoneNumberByPhoneNumber
    intent: List messages sent to a phone number
    question: Which SMS messages have been sent to a particular phone number?
  - id: getMessagesPhoneNumberByPhoneNumberUsage
    intent: Get SMS usage for a phone number
    question: How many SMS messages have been sent to a phone number?
  - id: deleteMessagesUuidByMessageUuid
    intent: Delete an SMS message
    question: How do I delete a text message I sent?
  - id: getMessagesUuidByMessageUuid
    intent: Get an SMS message by ID
    question: How do I look up one SMS message by its ID?
  - id: getMessagesUuidByMessageUuidDeliveryReports
    intent: Get delivery reports for an SMS message
    question: Did my text message get delivered to the recipient?
  - id: getMessagesUuidByMessageUuidDeliveryReportsUuidByDeliveryReportUuid
    intent: Get one delivery report for an SMS message
    question: How do I check a single delivery report for a text message?
  phrasing_ops: 8
  slug: invoca-messages-api
- baseURL: https://invoca.net
  baseurl_source: declared
  description: Phone Numbers
  name: Invoca Phone Numbers API
  phrasing_intents:
  - id: getPhoneNumbers
    intent: List SMS messaging phone numbers
    question: Which phone numbers in my network can receive SMS messages?
  - id: deletePhoneNumbersByPhoneNumber
    intent: Remove a phone number from SMS messaging
    question: How do I stop SMS messaging on a phone number?
  - id: getPhoneNumbersByPhoneNumber
    intent: Get SMS messaging metadata for a number
    question: What is the SMS messaging configuration of a specific phone number?
  - id: postPhoneNumbersByPhoneNumber
    intent: Add a phone number to SMS messaging
    question: How do I start sending SMS messages to a new phone number?
  phrasing_ops: 4
  slug: invoca-phone-numbers-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/invoca/capabilities/invoca-capability-edges.yml
  title: Invoca Business Capability Map
  type: CapabilityMap
  url: capabilities/invoca-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/invoca/overlays/invoca-sms-messaging-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/invoca-sms-messaging-overlay.yaml
- group: company
  title: ''
  type: Website
  url: http://www.invoca.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.invoca.net/en/latest/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.invoca.net/en/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.invoca.net/en/latest/api_documentation/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.invoca.net/en/latest/basics/index.html
- group: operate
  title: ''
  type: Support
  url: https://community.invoca.com/
- group: company
  title: ''
  type: Blog
  url: https://www.invoca.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Invoca
- group: commercial
  title: ''
  type: Pricing
  url: https://www.invoca.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.invoca.com/trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.invoca.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.invoca.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.invoca.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.invoca.com
- group: auth
  title: ''
  type: Compliance
  url: https://www.invoca.com/product/security-compliance
- group: auth
  href: https://artifacts.apis.io/invoca/authentication/invoca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/invoca-authentication.yml
- group: design
  href: https://artifacts.apis.io/invoca/conventions/invoca-conventions.yml
  title: ''
  type: Conventions
  url: conventions/invoca-conventions.yml
- group: design
  href: https://artifacts.apis.io/invoca/conventions/invoca-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/invoca-conventions.yml
- group: design
  href: https://artifacts.apis.io/invoca/lifecycle/invoca-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/invoca-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/invoca/lifecycle/invoca-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/invoca-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/invoca/conformance/invoca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invoca-conformance.yml
- group: design
  href: https://artifacts.apis.io/invoca/errors/invoca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/invoca-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/invoca/mcp/invoca-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/invoca-mcp.yml
- group: auth
  href: https://artifacts.apis.io/invoca/security/invoca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invoca-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/invoca/llms/invoca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invoca-llms.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.invoca.com/latest-releases
- group: operate
  href: https://artifacts.apis.io/invoca/changelog/invoca-changelog.yml
  title: Invoca product release feed (structured)
  type: ChangeLog
  url: changelog/invoca-changelog.yml
- group: build
  href: https://artifacts.apis.io/invoca/packages/invoca-packages.yml
  title: ''
  type: Packages
  url: packages/invoca-packages.yml
- group: commercial
  href: https://artifacts.apis.io/invoca/plans/invoca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invoca-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/invoca/rate-limits/invoca-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/invoca-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/invoca/components/invoca-components.yml
  title: ''
  type: Components
  url: components/invoca-components.yml
- group: start
  href: https://artifacts.apis.io/invoca/sandbox/invoca-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/invoca-sandbox.yml
- group: design
  href: https://artifacts.apis.io/invoca/data-model/invoca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/invoca-data-model.yml
- group: agent
  href: https://artifacts.apis.io/invoca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/invoca/terms/invoca-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/invoca-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/invoca/privacy/invoca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/invoca-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/invoca/compliance/invoca-compliance.yml
  title: ''
  type: Attestations
  url: compliance/invoca-compliance.yml
- group: other
  href: https://artifacts.apis.io/invoca/eligibility/invoca-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/invoca-eligibility.yml
created: '2026-07-17'
description: Invoca is an AI-powered revenue execution platform that connects marketing and sales teams by tracking and analyzing inbound phone calls across the buying journey. Its call tracking, conversation intelligence, and signal analytics attribute phone conversations back to the paid media, campaigns, and digital touchpoints that drove them, so revenue teams can optimize ad spend and improve buyer experiences. For developers, Invoca publishes a REST developer platform (developers.invoca.net) with date-versioned APIs covering call transactions, signals, call ingestion, RingPool number allocation, network integration, and pre-call insight, authenticated with self-serve Invoca API tokens or HTTP Basic.
finops:
- has_sources: true
  method: derived
  name: Invoca Finops
  primary_unit: ''
  service_category: ''
  slug: invoca-finops
  template: true
image: https://www.invoca.com/favicon.ico
layout: provider
modified: '2026-08-13'
name: Invoca
nav: Providers
network: true
overview: 'Invoca publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Messages API and Phone Numbers API. Tagged areas include Company, Artificial Intelligence, Call Tracking, Conversation Intelligence, and Marketing.


  The Invoca catalog on APIs.io includes 1 Spectral governance ruleset.


  Invoca''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Invoca Plans Pricing
  plan_count: 5
  slug: invoca-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Invoca Rate Limits
  slug: invoca-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Invoca API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: invoca-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.13
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 47.3
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 54.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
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
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/invoca/invoca-2026-07-25T222753.png
security:
- kind: authentication
  name: Invoca Authentication
  slug: invoca-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Invoca Domain Security
  slug: invoca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Invoca Trust Center
  slug: invoca-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, PCI DSS, HIPAA, GDPR, CCPA, FSQS, TRUSTe
skill_count: 3
skills:
- name: Ingest an externally originated call into Invoca
  slug: invoca-ingest-call
  url: https://artifacts.apis.io/invoca/skills/invoca-ingest-call.md
- name: Report a conversion Signal against an Invoca call
  slug: invoca-report-signal
  url: https://artifacts.apis.io/invoca/skills/invoca-report-signal.md
- name: Send and track SMS through the Invoca SMS Messaging API
  slug: invoca-sms-messaging
  url: https://artifacts.apis.io/invoca/skills/invoca-sms-messaging.md
slug: invoca
tags:
- Company
- Artificial Intelligence
- Call Tracking
- Conversation Intelligence
- Marketing
- Attribution
- Revenue
- Telephony
- Analytics
website: http://www.invoca.com
---
