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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: przypominamy-com Agentic Access
  operation_count: 36
  slug: przypominamy-com-agentic-access
  summary_line: 36 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.przypominamy.com
  baseurl_source: declared
  description: Numery, na które konto nie wysyła; link opt-out
  name: przypominamy-com Czarna lista API
  phrasing_intents:
  - id: listBlacklist
    intent: List numbers on the blacklist
    question: Which phone numbers are currently blocked on my account?
  - id: addToBlacklist
    intent: Block phone numbers on the blacklist
    question: How do I block a number so it can't receive my SMS?
  - id: removeFromBlacklist
    intent: Remove a number from the blacklist
    question: How do I unblock a phone number I added to the blacklist?
  - id: optOutPage
    intent: Handle an opt-out link visit
    question: What happens when a recipient clicks the opt-out link in my SMS?
  phrasing_ops: 4
  slug: przypominamy-com-czarna-lista-api
- baseURL: https://api.przypominamy.com
  baseurl_source: declared
  description: Książka odbiorców, grupy do wysyłki, personalizacja
  name: przypominamy-com Kontakty i grupy API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: How do I find the contacts in my book?
  - id: upsertContacts
    intent: Create or update contacts
    question: How do I add a new contact or update an existing one by phone number?
  - id: getContact
    intent: Get a contact
    question: How do I look up one contact by ID?
  - id: updateContact
    intent: Update a contact
    question: How do I change an existing contact's name or email?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a contact from my book?
  - id: listGroups
    intent: List contact groups
    question: What contact groups do I have?
  - id: createGroup
    intent: Create a contact group
    question: How do I create a new group for my contacts?
  - id: getGroup
    intent: Get a contact group
    question: How many members are in a particular group?
  phrasing_ops: 12
  slug: przypominamy-com-kontakty-i-grupy-api
- baseURL: https://api.przypominamy.com
  baseurl_source: declared
  description: Saldo, nadpis, godziny wysyłki, webhook
  name: przypominamy-com Konto API
  phrasing_intents:
  - id: getAccount
    intent: Pokaż saldo, cennik i ustawienia konta
    question: Jaki mam aktualny balans i jaki jest cennik za sprawdzanie numerów?
  - id: updateAccount
    intent: Set an account's sender, window and reply prefix
    question: How do I change my account's default sender name?
  - id: listSenders
    intent: Pokaż dostępne nadpisy nadawcy
    question: Które nazwy nadawcy mogę używać w polu from?
  - id: setWebhook
    intent: Ustaw adres webhooka dla zdarzeń
    question: Jak skonfigurować webhook, który otrzyma statusy doręczenia?
  phrasing_ops: 4
  slug: przypominamy-com-konto-api
- baseURL: https://api.przypominamy.com
  baseurl_source: declared
  description: Śledzone linki {{link:…}} z licznikiem kliknięć
  name: przypominamy-com Linki API
  phrasing_intents:
  - id: listLinks
    intent: List tracked links and clicks
    question: Which links have been clicked and how many times?
  - id: getLink
    intent: Get a tracked link and its click history
    question: What was the click history of a specific tracked link?
  - id: linkRedirect
    intent: Open a tracked link and count a click
    question: How does a recipient open a tracked link from an SMS?
  phrasing_ops: 3
  slug: przypominamy-com-linki-api
- baseURL: https://api.przypominamy.com
  baseurl_source: declared
  description: 'HLR: sprawdzenie, czy numer jest aktywny i w jakiej sieci, bez wysyłania SMS-a'
  name: przypominamy-com Numery API
  phrasing_intents:
  - id: lookupNumber
    intent: Check if a phone number is active
    question: Is a given phone number still active on a network?
  phrasing_ops: 1
  slug: przypominamy-com-numery-api
- baseURL: https://api.przypominamy.com
  baseurl_source: declared
  description: SMS-y przychodzące od odbiorców - na życzenie, po uruchomieniu numeru odbiorczego w usłudze (do tego czasu `inbound_number` jest `null`)
  name: przypominamy-com Odpowiedzi (2-way) API
  phrasing_intents:
  - id: listInbound
    intent: List incoming customer replies
    question: What SMS replies have customers sent me?
  - id: getInbound
    intent: Get an incoming reply
    question: How do I read one incoming reply?
  phrasing_ops: 2
  slug: przypominamy-com-odpowiedzi-2-way-api
- baseURL: https://api.przypominamy.com
  baseurl_source: declared
  conformant_ops: 0
  description: Endpointy publiczne
  name: przypominamy-com Status API
  phrasing_intents:
  - id: getHealth
    intent: Check the service health status
    question: Is the Przypominamy service up and responding?
  phrasing_ops: 1
  slug: przypominamy-com-status-api
- baseURL: https://api.przypominamy.com
  baseurl_source: declared
  description: Szablony SMS/MMS/głosowe z placeholderami {{klucz}} - te same co w panelu
  name: przypominamy-com Szablony API
  phrasing_intents:
  - id: listTemplates
    intent: List my message templates
    question: Which SMS and MMS templates do I have saved?
  - id: createTemplate
    intent: Create a message template
    question: How do I save a reusable SMS template?
  - id: getTemplate
    intent: Get a message template
    question: What does one of my saved templates contain?
  - id: updateTemplate
    intent: Update a message template
    question: Can I change the text of an existing template?
  - id: deleteTemplate
    intent: Delete a message template
    question: How do I remove a template I no longer use?
  phrasing_ops: 5
  slug: przypominamy-com-szablony-api
- baseURL: https://api.przypominamy.com
  baseurl_source: declared
  description: Wysyłka SMS i historia wiadomości
  name: przypominamy-com Wiadomości API
  phrasing_intents:
  - id: sendMessage
    intent: Send an SMS to one or many recipients
    question: How do I send a personalized SMS to a group of contacts?
  - id: listMessages
    intent: List sent SMS messages
    question: What SMS messages have I sent recently?
  - id: getMessage
    intent: Get an SMS message
    question: What was the status of a specific SMS I sent?
  - id: cancelMessage
    intent: Cancel a scheduled SMS
    question: Can I cancel an SMS that hasn't been sent yet?
  phrasing_ops: 4
  slug: przypominamy-com-wiadomo-ci-api
artifact_total: 32
asyncapis:
- description: ''
  name: Przypominamy Com Webhooks
  slug: przypominamy-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/przypominamy-com/capabilities/przypominamy-com-capability-edges.yml
  title: przypominamy-com Business Capability Map
  type: CapabilityMap
  url: capabilities/przypominamy-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/przypominamy-com/agentic-access/przypominamy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/przypominamy-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/przypominamy-com/rate-limits/przypominamy-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/przypominamy-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/przypominamy-com/plans/przypominamy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/przypominamy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/przypominamy-com/rules/przypominamy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/przypominamy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/przypominamy-com/json-ld/przypominamy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/przypominamy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/przypominamy-com/vocabulary/przypominamy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/przypominamy-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/przypominamy-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/przypominamy-com/asyncapi/przypominamy-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/przypominamy-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/przypominamy-com/data-model/przypominamy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/przypominamy-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/przypominamy-com/changelog/przypominamy-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/przypominamy-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/przypominamy-com/conventions/przypominamy-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/przypominamy-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/przypominamy-com/conventions/przypominamy-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/przypominamy-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/przypominamy-com/authentication/przypominamy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/przypominamy-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/przypominamy-com/scopes/przypominamy-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/przypominamy-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/przypominamy-com/errors/przypominamy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/przypominamy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/przypominamy-com/conformance/przypominamy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/przypominamy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/przypominamy-com/llms/przypominamy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/przypominamy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/przypominamy-com/hosts/przypominamy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/przypominamy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/przypominamy-com/vendors/przypominamy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/przypominamy-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/przypominamy-com/packages/przypominamy-com-packages.yml
  title: ''
  type: Packages
  url: packages/przypominamy-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://przypominamy.com/sdk
- group: auth
  href: https://artifacts.apis.io/przypominamy-com/security/przypominamy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/przypominamy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://przypominamy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://przypominamy.com/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.przypominamy.com
- group: operate
  title: ''
  type: Support
  url: https://przypominamy.com/kontakt
- group: company
  title: ''
  type: Blog
  url: https://przypominamy.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://przypominamy.com/cennik
- group: commercial
  title: ''
  type: TermsOfService
  url: https://przypominamy.com/regulamin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://przypominamy.com/polityka-prywatnosci
- group: commercial
  href: https://artifacts.apis.io/przypominamy-com/terms/przypominamy-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/przypominamy-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/przypominamy-com/privacy/przypominamy-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/przypominamy-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/przypominamy-com/eligibility/przypominamy-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/przypominamy-com-eligibility.yml
created: '2026-10-31'
description: Przypominamy.com is a Polish SMS gateway platform offering businesses a web panel and a RESTful API for sending SMS, MMS, voice messages, and managing contacts. Founded in 2010, it provides prepaid pricing starting at 0.15 PLN per message, with volume discounts, webhook delivery reports signed with HMAC, and SDKs for Node.js and Python. The service supports two‑way SMS on request, number lookup, templates, and integrates with AI assistants via its MCP server. Documentation, pricing, and support are available in Polish.
finops:
- has_sources: true
  method: derived
  name: przypominamy-com Finops
  primary_unit: ''
  service_category: ''
  slug: przypominamy-com-finops
  template: true
image: https://przypominamy.com/przypominamy-logo.png
json_schemas:
- name: Account
  property_count: 21
  slug: przypominamy-com-account
- name: BlacklistEntry
  property_count: 4
  slug: przypominamy-com-blacklist-entry
- name: ContactInput
  property_count: 6
  slug: przypominamy-com-contact-input
- name: HlrResult
  property_count: 9
  slug: przypominamy-com-hlr-result
- name: InboundMessage
  property_count: 8
  slug: przypominamy-com-inbound-message
- name: Message
  property_count: 17
  slug: przypominamy-com-message
- name: SendMessageRequest
  property_count: 10
  slug: przypominamy-com-send-message-request
- name: TemplateInput
  property_count: 4
  slug: przypominamy-com-template-input
- name: Template
  property_count: 8
  slug: przypominamy-com-template
- name: TrackedLink
  property_count: 9
  slug: przypominamy-com-tracked-link
jsonld:
- class_count: 16
  name: Przypominamy Com Context
  property_count: 72
  slug: przypominamy-com-context
layout: provider
modified: '2026-10-31'
name: przypominamy-com
nav: Providers
network: true
overview: 'przypominamy-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Czarna lista API, Kontakty i grupy API, Konto API, and 6 more. Tagged areas include Company, SMS, Communications, Poland, and Messaging.


  The przypominamy-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  przypominamy-com''s developer surface includes changelog, authentication, documentation, API reference, support, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: przypominamy-com Plans Pricing
  plan_count: 5
  slug: przypominamy-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: przypominamy-com Rate Limits
  slug: przypominamy-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: przypominamy-com API Rules
  rule_count: 17
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 4
  slug: przypominamy-com-rules
scopes:
- name: przypominamy-com Scopes
  scope_count: 3
  slug: przypominamy-com-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 20.4
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.77
  coverage:
    artifact_dirs: 39
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 78.9
    developer_ergonomics: 48.1
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/przypominamy-com/przypominamy-com-2026-11-03T141659.png
security:
- kind: authentication
  name: przypominamy-com Authentication
  slug: przypominamy-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: przypominamy-com Domain Security
  slug: przypominamy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: account-info
  slug: przypominamy-com-account
  url: https://artifacts.apis.io/przypominamy-com/skills/przypominamy-com-account.md
- name: manage-contacts
  slug: przypominamy-com-contacts
  url: https://artifacts.apis.io/przypominamy-com/skills/przypominamy-com-contacts.md
- name: send-sms
  slug: przypominamy-com-send-sms
  url: https://artifacts.apis.io/przypominamy-com/skills/przypominamy-com-send-sms.md
slug: przypominamy-com
tags:
- Company
- SMS
- Communications
- Poland
- Messaging
website: https://przypominamy.com/
---
