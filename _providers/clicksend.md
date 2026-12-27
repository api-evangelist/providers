---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: ClickSend Agentic Access
  operation_count: 42
  slug: clicksend-agentic-access
  summary_line: 42 operations · 18 acting
api_count: 1
apis:
- baseURL: https://rest.clicksend.com/v3
  baseurl_source: declared
  description: Account details, usage, and balance.
  name: ClickSend Account API
  phrasing_intents:
  - id: accountGet
    intent: Check my account and credit balance
    question: How much credit is left in my account?
  - id: accountUsageBySubaccountGet
    intent: See monthly usage by subaccount
    question: How much did each of my team's subaccounts use last month?
  - id: subaccountsGet
    intent: List my subaccounts
    question: Which subaccounts exist under my account?
  phrasing_ops: 3
  slug: clicksend-account-api
- baseURL: https://rest.clicksend.com/v3
  baseurl_source: declared
  description: Manage contacts.
  name: ClickSend Contact API
  phrasing_intents:
  - id: listContactsGet
    intent: List contacts in a list
    question: Who is on a particular contact list?
  - id: listContactsPost
    intent: Add a contact to a list
    question: How do I add a new customer with their address to a list?
  phrasing_ops: 2
  slug: clicksend-contact-api
- baseURL: https://rest.clicksend.com/v3
  baseurl_source: declared
  description: Send and view transactional email.
  name: ClickSend Email API
  phrasing_intents:
  - id: emailSendPost
    intent: Send an email
    question: How do I email a customer an invoice reminder?
  - id: emailPricePost
    intent: Check what an email will cost
    question: How much will this email cost before I send it?
  - id: emailHistoryGet
    intent: List emails I have sent
    question: Which emails have I sent?
  - id: emailAddressesGet
    intent: List my verified sender email addresses
    question: Which email addresses am I allowed to send from?
  phrasing_ops: 4
  slug: clicksend-email-api
- baseURL: https://rest.clicksend.com/v3
  baseurl_source: declared
  description: Send and view MMS messages.
  name: ClickSend MMS API
  phrasing_intents:
  - id: mmsSendPost
    intent: Send a picture message
    question: How do I text customers a photo of our new product?
  - id: mmsPricePost
    intent: Check what picture messages will cost
    question: How much will an MMS blast cost before I send it?
  - id: mmsHistoryGet
    intent: List picture messages I have sent
    question: Which MMS messages have I sent?
  phrasing_ops: 3
  slug: clicksend-mms-api
- baseURL: https://rest.clicksend.com/v3
  baseurl_source: declared
  description: Print and mail physical letters.
  name: ClickSend Post Letter API
  phrasing_intents:
  - id: postLettersSendPost
    intent: Mail a printed letter
    question: How do I mail a printed letter to a customer from a PDF?
  - id: postLettersPricePost
    intent: Check what mailing a letter costs
    question: How much will it cost to post this letter?
  - id: postLettersHistoryGet
    intent: List letters I have mailed
    question: Which letters have I mailed?
  - id: postLettersDetectAddressPost
    intent: Check the address on a letter PDF
    question: Is the address on my letter PDF readable for mailing?
  - id: uploadsPost
    intent: Upload a file for mailing or MMS
    question: How do I upload a PDF to use for a letter or postcard?
  phrasing_ops: 5
  slug: clicksend-post-letter-api
- baseURL: https://rest.clicksend.com/v3
  baseurl_source: declared
  description: Print and mail physical postcards.
  name: ClickSend Post Postcard API
  phrasing_intents:
  - id: postPostcardsSendPost
    intent: Mail a postcard
    question: How do I mail postcards to my customers?
  - id: postPostcardsPricePost
    intent: Check what mailing a postcard costs
    question: How much will it cost to mail these postcards?
  - id: postPostcardsHistoryGet
    intent: List postcards I have mailed
    question: Which postcards have I sent?
  phrasing_ops: 3
  slug: clicksend-post-postcard-api
- baseURL: https://rest.clicksend.com/v3
  baseurl_source: declared
  description: Delivery receipts, inbound messages, and automations.
  name: ClickSend Receipts API
  phrasing_intents:
  - id: smsReceiptsGet
    intent: List text delivery receipts
    question: Did my texts get delivered?
  - id: smsReceiptsReadPut
    intent: Mark text delivery receipts as read
    question: Can I mark old SMS delivery receipts as read?
  - id: smsInboundGet
    intent: List texts customers sent me
    question: What texts have customers sent to my number?
  - id: voiceReceiptsGet
    intent: List voice call delivery receipts
    question: Did my voice messages get through?
  - id: mmsReceiptsGet
    intent: List picture message delivery receipts
    question: Were my picture messages delivered?
  - id: automationsSmsReceiptsGet
    intent: List delivery receipt forwarding rules
    question: Which rules forward SMS delivery receipts to my systems?
  - id: automationsSmsReceiptsPost
    intent: Forward text delivery receipts to a URL
    question: How do I get delivery updates sent to my own app?
  - id: automationsSmsInboundGet
    intent: List inbound text forwarding rules
    question: Which rules forward incoming texts to my systems?
  phrasing_ops: 9
  slug: clicksend-receipts-api
- baseURL: https://rest.clicksend.com/v3
  baseurl_source: declared
  description: Send and view SMS messages.
  name: ClickSend SMS API
  phrasing_intents:
  - id: smsSendPost
    intent: Send text messages
    question: How do I text customers a reminder about their appointment?
  - id: smsPricePost
    intent: Check what text messages will cost
    question: How much will these texts cost before I send them?
  - id: smsHistoryGet
    intent: List texts I have sent
    question: Which texts have I sent?
  - id: smsCancelPut
    intent: Cancel a queued text
    question: Can I stop a text that hasn't gone out yet?
  - id: smsTemplatesGet
    intent: List my saved text templates
    question: What saved SMS templates do I have?
  phrasing_ops: 5
  slug: clicksend-sms-api
- baseURL: https://rest.clicksend.com/v3
  baseurl_source: declared
  description: Send and view voice (text-to-speech) messages.
  name: ClickSend Voice API
  phrasing_intents:
  - id: voiceSendPost
    intent: Send a voice call message
    question: How do I phone customers with a spoken appointment reminder?
  - id: voicePricePost
    intent: Check what voice messages will cost
    question: How much will these voice calls cost?
  - id: voiceLangGet
    intent: List available voices and languages
    question: Which languages can my voice messages speak?
  - id: voiceCancelPut
    intent: Cancel a queued voice message
    question: Can I stop a voice call that hasn't gone out yet?
  phrasing_ops: 4
  slug: clicksend-voice-api
- baseURL: https://rest.clicksend.com/v3
  baseurl_source: declared
  description: Manage contact lists.
  name: ClickSend Contact List API
  phrasing_intents:
  - id: listsGet
    intent: List my contact lists
    question: What contact lists do I have?
  - id: listsPost
    intent: Create a contact list
    question: How do I start a new list of customers?
  - id: listImportPost
    intent: Import contacts from a file
    question: How do I import my customer spreadsheet into a list?
  - id: searchContactsLists
    intent: Search contacts and lists
    question: Can I find a customer or list by name?
  phrasing_ops: 4
  slug: clicksend-contact-list-api
artifact_total: 29
collections:
- collection_type: open
  name: ClickSend v3 Account API
  slug: open-clicksend-account-api
- collection_type: open
  name: ClickSend v3 Account Contact API
  slug: open-clicksend-contact-api
- collection_type: open
  name: ClickSend v3 Account ContactList API
  slug: open-clicksend-contactlist-api
- collection_type: open
  name: ClickSend v3 Account Email API
  slug: open-clicksend-email-api
- collection_type: open
  name: ClickSend v3 Account MMS API
  slug: open-clicksend-mms-api
- collection_type: open
  name: ClickSend v3 Account Post Letter API
  slug: open-clicksend-post-letter-api
- collection_type: open
  name: ClickSend v3 Account Post Postcard API
  slug: open-clicksend-post-postcard-api
- collection_type: open
  name: ClickSend v3 Account Receipts API
  slug: open-clicksend-receipts-api
- collection_type: open
  name: ClickSend v3 Account SMS API
  slug: open-clicksend-sms-api
- collection_type: open
  name: ClickSend v3 Account Voice API
  slug: open-clicksend-voice-api
- collection_type: open
  name: ClickSend v3 API
  slug: open-clicksend
common:
- group: other
  href: https://artifacts.apis.io/clicksend/capabilities/clicksend-capability-edges.yml
  title: ClickSend Business Capability Map
  type: CapabilityMap
  url: capabilities/clicksend-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clicksend/agentic-access/clicksend-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clicksend-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clicksend/security/clicksend-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clicksend-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clicksend/security/clicksend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clicksend-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clicksend/authentication/clicksend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clicksend-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ClickSend
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clicksend
- group: company
  title: ''
  type: Website
  url: https://www.clicksend.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.clicksend.com/
- group: commercial
  href: https://artifacts.apis.io/clicksend/plans/clicksend-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clicksend-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clicksend/rate-limits/clicksend-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clicksend-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clicksend/finops/clicksend-finops.yml
  title: ''
  type: FinOps
  url: finops/clicksend-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.clicksend.com/
- group: other
  href: https://artifacts.apis.io/clicksend/compliance/clicksend-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clicksend-compliance.yml
created: '2026-07-01'
description: ClickSend is a cloud communications company providing a single REST API for business messaging across SMS, MMS, voice / text-to-speech, transactional email, and physical post - letters and postcards printed and mailed globally. The v3 API (rest.clicksend.com/v3) uses HTTP Basic authentication with a username and API key and covers sending, delivery receipts, inbound handling, contacts and lists, and account balance.
finops:
- has_sources: true
  method: generated
  name: ClickSend Finops
  primary_unit: ''
  service_category: Communications
  slug: clicksend-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clicksend.png
layout: provider
modified: '2026-07-01'
name: ClickSend
nav: Providers
network: true
overview: 'ClickSend publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Contact API, Email API, and 7 more. Tagged areas include Communications, SMS, MMS, Voice, and Email.


  The ClickSend catalog on APIs.io includes 1 Spectral governance ruleset.


  ClickSend''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: ClickSend Plans Pricing
  plan_count: 3
  slug: clicksend-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: ClickSend Rate Limits
  slug: clicksend-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: ClickSend API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: clicksend-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.4
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.12
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clicksend/clicksend-2026-07-25T205619.png
security:
- kind: authentication
  name: ClickSend Authentication
  slug: clicksend-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ClickSend Domain Security
  slug: clicksend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ClickSend Trust Center
  slug: clicksend-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: clicksend
tags:
- Communications
- SMS
- MMS
- Voice
- Email
- Messaging
- CPaaS
- Fax
- Direct Mail
website: https://www.clicksend.com/
---
