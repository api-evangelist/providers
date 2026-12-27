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
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Weave Agentic Access
  operation_count: 38
  slug: weave-agentic-access
  summary_line: 38 operations · 10 acting
api_count: 1
apis:
- description: Weave's developer platform API for building apps and integrations against Weave communication, scheduling, and payments data. Authorized via OpenID Connect / OAuth 2.0 (authorization_code + client_cre
  name: Weave Platform API
  slug: weave-platform-api
- baseURL: https://api.weaveconnect.com
  baseurl_source: declared
  description: Patient/customer contacts and contact info.
  name: Weave Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List a location's contacts
    question: Who are the patients or customers at my practice?
  - id: searchContacts
    intent: Search a location's contacts
    question: How do I find a patient by phone number?
  - id: listContactInfos
    intent: List phone and email records for contacts
    question: What phone numbers and emails are on file for my patients?
  - id: blockContact
    intent: Block a contact from messaging
    question: How do I stop a patient from receiving text messages?
  - id: unblockContact
    intent: Unblock a previously blocked contact
    question: How do I let a blocked patient receive messages again?
  phrasing_ops: 5
  slug: weave-hq-contacts-api
- baseURL: https://api.weaveconnect.com
  baseurl_source: declared
  description: Platform events and subscription management.
  name: Weave Events API
  phrasing_intents:
  - id: listEvents
    intent: List events for a location
    question: What calls, messages, appointments and payments has a location had?
  - id: subscribe
    intent: Subscribe to an event stream
    question: How do I get live notifications when a patient appointment is booked?
  - id: subscribeMulti
    intent: Subscribe to several event streams
    question: Can I subscribe to multiple event topics in one request?
  - id: unsubscribe
    intent: Unsubscribe from an event stream
    question: How do I stop receiving notifications for one event topic?
  phrasing_ops: 4
  slug: weave-hq-events-api
- baseURL: https://api.weaveconnect.com
  baseurl_source: declared
  description: Weave Digital Forms - templates, links, and submissions.
  name: Weave Forms API
  phrasing_intents:
  - id: listForms
    intent: List a location's configured forms
    question: What digital forms are set up for a practice location?
  - id: listDigitalForms
    intent: List available digital form templates
    question: Which digital form templates can I choose from for a location?
  - id: createFormLinks
    intent: Generate patient links to forms
    question: How do I send patients a link to fill out a form?
  - id: retrieveForms
    intent: Retrieve submitted form documents
    question: Where do I download the forms patients submitted?
  - id: completeForm
    intent: Mark a form submission as complete
    question: How do I mark a submitted form as processed?
  phrasing_ops: 5
  slug: weave-hq-forms-api
- baseURL: https://api.weaveconnect.com
  baseurl_source: declared
  description: Two-way SMS/text messaging with patients.
  name: Weave Messaging API
  phrasing_intents:
  - id: listMessages
    intent: List text messages sent to patients
    question: How do I see the text messages sent to a patient at my practice?
  - id: sendMessage
    intent: Text a patient from the practice number
    question: How do I send a text message to a patient from my practice number?
  - id: listChartMessages
    intent: List messages in a patient chart thread
    question: How do I see the text messages exchanged with a patient in their chart?
  - id: getBulkMessageQuota
    intent: Check the remaining bulk text quota
    question: How many bulk text messages can I still send this month?
  - id: listSmsPhoneNumbers
    intent: List SMS-capable phone numbers for a location
    question: Which phone numbers can I text patients from?
  - id: sendQuickFillMessage
    intent: Text patients an open-appointment offer
    question: How do I text patients an open-appointment offer?
  - id: getQuickFillMessageHistory
    intent: Get the Quick Fill message history
    question: Which open-appointment texts has my practice sent?
  phrasing_ops: 7
  slug: weave-hq-messaging-api
- baseURL: https://api.weaveconnect.com
  baseurl_source: declared
  description: Weave Payments methods (text-to-pay, card-on-file).
  name: Weave Payments API
  phrasing_intents:
  - id: listPaymentMethods
    intent: List cards on file for patients
    question: Which cards have patients stored on file at my location?
  - id: listFinanceAccountPaymentMethods
    intent: List payment methods on the finance account
    question: What payment methods are attached to my location's finance account?
  phrasing_ops: 2
  slug: weave-hq-payments-api
- baseURL: https://api.weaveconnect.com
  baseurl_source: declared
  description: VoIP call records, recordings, voicemails, and call queues.
  name: Weave Phone & Calls API
  phrasing_intents:
  - id: listCallRecords
    intent: List inbound and outbound call records
    question: What calls went in and out of a practice location?
  - id: listCallRecordings
    intent: List available call recordings
    question: Where are the recorded calls for a location?
  - id: getCallRecordingSignedUrl
    intent: Get a download link for a call recording
    question: How do I download a recorded call?
  - id: listVoicemailMessages
    intent: List voicemail messages
    question: What voicemail messages are waiting for a location?
  - id: listCallQueues
    intent: List call queues
    question: Which call queues are set up for a location?
  - id: getCallQueueMetrics
    intent: Get call queue performance metrics
    question: How are the call queues performing?
  - id: listDepartmentPhoneNumbers
    intent: List phone numbers assigned to departments
    question: Which phone numbers are assigned to departments?
  phrasing_ops: 7
  slug: weave-hq-phone-calls-api
- baseURL: https://api.weaveconnect.com
  baseurl_source: declared
  description: Review generation, reputation, and business listings.
  name: Weave Reviews API
  phrasing_intents:
  - id: getProviderReview
    intent: Get review data for a provider
    question: What review data is available for a provider?
  - id: getReviewCompletion
    intent: Get review request completion
    question: What percentage of review requests have been completed?
  - id: getListingStatus
    intent: Check a location's online listing status
    question: Is a location's online business listing active?
  phrasing_ops: 3
  slug: weave-hq-reviews-api
- baseURL: https://api.weaveconnect.com
  baseurl_source: declared
  description: Appointments, appointment types, schedules, and calendar events.
  name: Weave Scheduling API
  phrasing_intents:
  - id: listAppointments
    intent: List appointments for a location
    question: What appointments are scheduled at a practice location this month?
  - id: listAppointmentTypes
    intent: List appointment types for a location
    question: Which appointment types are configured for a practice location?
  - id: listSchedules
    intent: List provider schedules for online booking
    question: Which provider and operatory schedules are available for online booking?
  - id: listCalendarEvents
    intent: List calendar events for a location
    question: What events are on a practice location's calendar?
  - id: createBookingEmailRequest
    intent: Submit an online booking request
    question: How do I submit an online booking request for a patient?
  phrasing_ops: 5
  slug: weave-hq-scheduling-api
artifact_total: 28
collections:
- collection_type: open
  name: Weave Contacts API
  slug: open-weave-contacts-api
- collection_type: open
  name: Weave Contacts Events API
  slug: open-weave-events-api
- collection_type: open
  name: Weave Contacts Forms API
  slug: open-weave-forms-api
- collection_type: open
  name: Weave API
  slug: open-weave-hq
- collection_type: open
  name: Weave Contacts Messaging API
  slug: open-weave-messaging-api
- collection_type: open
  name: Weave Contacts Payments API
  slug: open-weave-payments-api
- collection_type: open
  name: Weave Contacts Phone & Calls API
  slug: open-weave-phone-calls-api
- collection_type: open
  name: Weave Contacts Scheduling API
  slug: open-weave-scheduling-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.getweave.com/feed/
- group: other
  href: https://artifacts.apis.io/weave/capabilities/weave-capability-edges.yml
  title: Weave Business Capability Map
  type: CapabilityMap
  url: capabilities/weave-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/weave/security/weave-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/weave-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/weave/security/weave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getweave.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dp.getweave.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dp.getweave.com/docs
- group: start
  title: ''
  type: SignUp
  url: https://www.getweave.com/demo/
- group: start
  title: ''
  type: Login
  url: https://app.getweave.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getweave.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getweave.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getweave.com/legal/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.weavehelp.com/weavehelp/
- group: company
  title: ''
  type: Blog
  url: https://www.getweave.com/resource-center/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/weave-lab
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getweave.com/
- group: auth
  title: ''
  type: Security
  url: https://www.getweave.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.getweave.com/security/
- group: auth
  href: https://artifacts.apis.io/weave/authentication/weave-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weave-authentication.yml
- group: auth
  href: https://artifacts.apis.io/weave/scopes/weave-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/weave-scopes.yml
- group: agent
  href: https://artifacts.apis.io/weave/well-known/weave-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weave-well-known.yml
- group: auth
  href: https://artifacts.apis.io/weave/well-known/weave-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weave-security.txt
- group: auth
  href: https://artifacts.apis.io/weave/security/weave-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/weave-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/weave/conformance/weave-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weave-conformance.yml
- group: design
  href: https://artifacts.apis.io/weave/lifecycle/weave-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/weave-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/weave/llms/weave-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weave-llms.txt
- group: agent
  href: https://artifacts.apis.io/weave/agentic-access/weave-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weave-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/weave/security/weave-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/weave-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/weave/security/weave-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/weave-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/weave/security/weave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weave-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/weave/authentication/weave-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weave-authentication.yml
- group: auth
  href: https://artifacts.apis.io/weave/scopes/weave-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/weave-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getweave
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weavehq
- group: company
  title: ''
  type: Website
  url: https://www.getweave.com
- group: docs
  title: ''
  type: Documentation
  url: https://dp.getweave.com
- group: commercial
  href: https://artifacts.apis.io/weave/plans/weave-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weave-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/weave/rate-limits/weave-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weave-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/weave/finops/weave-finops.yml
  title: ''
  type: FinOps
  url: finops/weave-finops.yml
- group: agent
  href: https://artifacts.apis.io/weave/agentic-access/weave-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weave-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/weave/security/weave-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/weave-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/weave/security/weave-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/weave-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/weave/security/weave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weave-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/weave/authentication/weave-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weave-authentication.yml
- group: auth
  href: https://artifacts.apis.io/weave/scopes/weave-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/weave-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/weave/plans/weave-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weave-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/weave/rate-limits/weave-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weave-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/weave/finops/weave-finops.yml
  title: ''
  type: FinOps
  url: finops/weave-finops.yml
- group: commercial
  href: https://artifacts.apis.io/weave/terms/weave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/weave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/weave/privacy/weave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/weave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/weave/compliance/weave-compliance.yml
  title: ''
  type: Attestations
  url: compliance/weave-compliance.yml
- group: other
  href: https://artifacts.apis.io/weave/eligibility/weave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/weave-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/weave/ai-preferences/weave-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/weave-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/weave/data-license/weave-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/weave-data-license.yml
created: '2026-07-17'
description: 'Weave (Weave Communications, Inc., NYSE: WEAV) is an all-in-one customer communication and payments platform built for small and medium healthcare and services businesses — dental, optometry, veterinary, medical, and beyond. Weave brings together a cloud phone system (VoIP), two-way text messaging, appointment scheduling and reminders, online reviews, forms, and integrated payments so practices can automate front-office work, keep schedules full, get paid faster, and collect more reviews. For developers, Weave runs a Developer Platform at dp.getweave.com backed by an OpenID Connect / OAuth 2.0 authorization server (api.weaveconnect.com) that lets partners build apps and integrations against Weave data and events. A Y Combinator company (W14), Weave is HIPAA compliant and maintains ISO 27001 and SOC 2 Type 2 attestations.'
finops:
- has_sources: true
  method: derived
  name: Weave Finops
  primary_unit: subscription
  service_category: ''
  slug: weave-finops
  template: false
image: https://dp.getweave.com/weave-favicon.svg
layout: provider
modified: '2026-10-06'
name: Weave
nav: Providers
network: true
overview: 'Weave publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Contacts API, Events API, Forms API, and 6 more. Tagged areas include Company, Communications, Messaging, Payments, and Healthcare.


  The Weave catalog on APIs.io includes 1 Spectral governance ruleset.


  Weave''s developer surface includes documentation, signup flow, pricing, support, engineering blog, authentication, and 48 more developer resources.'
plans:
- name: Weave Plans Pricing
  plan_count: 4
  slug: weave-plans-pricing
- name: Weave Price Estimates
  plan_count: 0
  slug: weave-price-estimates
random_paper: 16
rate_limits:
- limit_count: 4
  name: Weave Rate Limits
  slug: weave-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Weave API Rules
  rule_count: 73
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 4
  slug: weave-rules
scopes:
- name: Weave Scopes
  scope_count: 3
  slug: weave-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 12.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.27
  coverage:
    artifact_dirs: 33
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 52.3
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/weave/weave-2026-08-17T082900.png
security:
- kind: authentication
  name: Weave Authentication
  slug: weave-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Weave Domain Security
  slug: weave-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Weave Vulnerability Disclosure
  slug: weave-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Weave Trust Center
  slug: weave-trust-center
  summary_line: HIPAA, ISO 27001, SOC 2 Type 2
slug: weave
tags:
- Company
- Communications
- Messaging
- Payments
- Healthcare
- VoIP
- Telephony
- Reviews
- Scheduling
- Small Business
- Developer Platform
- OAuth
- Authentication
website: https://www.getweave.com/
---
