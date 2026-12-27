---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: verified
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
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Ometria Agentic Access
  operation_count: 39
  slug: ometria-agentic-access
  summary_line: 39 operations · 10 acting
api_count: 2
apis:
- baseURL: https://api.ometria.com/v2
  baseurl_source: declared
  description: The Contacts API from Ometria — 3 operation(s) for contacts.
  name: Ometria Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List contact collections
    question: Which contact collections do I have and how many contacts are in each?
  - id: getContactsByCollection
    intent: List contacts in a collection
    question: How do I pull the contacts in one of my contact collections?
  - id: getContactsByCollectionByContactId
    intent: Get one contact record
    question: What does a single contact record contain?
  phrasing_ops: 3
  slug: ometria-contacts-api
- baseURL: https://api.ometria.com/v2
  baseurl_source: declared
  description: The Custom Event API from Ometria — 3 operation(s) for custom event.
  name: Ometria Custom Event API
  phrasing_intents:
  - id: getCustomEvents
    intent: List all custom events
    question: How do I see every custom event recorded in Ometria?
  - id: getCustomEventsByEventType
    intent: List custom events of one type
    question: How do I see all custom events of a particular type?
  - id: getCustomEventsByEventTypeByEventId
    intent: Get one custom event
    question: How do I look up a single custom event by its ID?
  phrasing_ops: 3
  slug: ometria-custom-event-api
- baseURL: https://api.ometria.com/v2
  baseurl_source: declared
  description: The Custom Fields API from Ometria — 2 operation(s) for custom fields.
  name: Ometria Custom Fields API
  phrasing_intents:
  - id: getCustomFields
    intent: List custom fields
    question: What custom fields are defined in my account?
  - id: postCustomFields
    intent: Create a custom field
    question: How do I add a new custom field to a category?
  - id: putCustomFields
    intent: Update a custom field
    question: How do I rename an existing custom field?
  - id: deleteCustomFieldsByCategoryById
    intent: Delete a custom field
    question: How do I remove a custom field?
  phrasing_ops: 4
  slug: ometria-custom-fields-api
- baseURL: https://api.ometria.com/v2
  baseurl_source: declared
  description: The Field forget (email / phone erasure) API from Ometria — 3 operation(s) for field forget (email / phone erasure).
  name: Ometria Field forget (email / phone erasure) API
  phrasing_intents:
  - id: getFieldForget
    intent: List field forget requests
    question: Which email and phone erasure requests have I filed?
  - id: postFieldForget
    intent: Erase a profile's email or phone
    question: How do I erase a customer's email address from their profile?
  - id: postFieldForgetBulk
    intent: Erase email or phone across many profiles
    question: Can I erase a field across up to 100 profiles in one call?
  - id: getFieldForgetById
    intent: Check a field forget request
    question: Has my field forget request completed?
  phrasing_ops: 4
  slug: ometria-field-forget-email-phone-erasure-api
- baseURL: https://api.ometria.com/v2
  baseurl_source: declared
  description: The GDPR anonymisation requests API from Ometria — 2 operation(s) for gdpr anonymisation requests.
  name: Ometria GDPR anonymisation requests API
  phrasing_intents:
  - id: getDataDeletionRequests
    intent: List GDPR data anonymisation requests
    question: Which GDPR data anonymisation requests have been filed?
  - id: postDataDeletionRequests
    intent: Request anonymisation of a customer's data
    question: How do I anonymise a customer's data under GDPR?
  - id: getDataDeletionRequestsById
    intent: Get a GDPR anonymisation request
    question: What is the status of a specific anonymisation request?
  phrasing_ops: 3
  slug: ometria-gdpr-anonymisation-requests-api
- baseURL: https://api.ometria.com/v2
  baseurl_source: declared
  description: The Lists API from Ometria — 5 operation(s) for lists.
  name: Ometria Lists API
  phrasing_intents:
  - id: getLists
    intent: List saved segments (lists)
    question: Which saved segments have I created in Ometria?
  - id: getListsByListId
    intent: Get a saved segment
    question: What are the details of one saved segment?
  - id: getListsByListIdChanges
    intent: See who entered or left a segment
    question: Who has entered or left a saved segment recently?
  - id: getListsByListIdContacts
    intent: List members of a segment
    question: Who is currently in a saved segment?
  - id: getListsByListIdContactsExport
    intent: Export segment members as JSON lines
    question: Can I download segment members as one JSON object per line?
  phrasing_ops: 5
  slug: ometria-lists-api
- baseURL: https://api.ometria.com/v2
  baseurl_source: declared
  description: The Orders API from Ometria — 2 operation(s) for orders.
  name: Ometria Orders API
  phrasing_intents:
  - id: getOrders
    intent: List orders
    question: Which orders have been placed since a certain date?
  - id: getOrdersByOrderId
    intent: Get one order
    question: How do I look up a single order by its ID?
  phrasing_ops: 2
  slug: ometria-orders-api
- baseURL: https://api.ometria.com/v2
  baseurl_source: declared
  description: The Products API from Ometria — 2 operation(s) for products.
  name: Ometria Products API
  phrasing_intents:
  - id: getProducts
    intent: List products
    question: Which products are in my catalog?
  - id: getProductsByProductId
    intent: Get a product
    question: What are the details of one product?
  phrasing_ops: 2
  slug: ometria-products-api
- baseURL: https://api.ometria.com/v2
  baseurl_source: declared
  description: The Profiles API from Ometria — 4 operation(s) for profiles.
  name: Ometria Profiles API
  phrasing_intents:
  - id: getProfiles
    intent: List profiles
    question: How do I get all the profiles in my account?
  - id: getProfilesByProfileId
    intent: Get a profile
    question: How do I look up one profile by its ID?
  - id: postMergeProfile
    intent: Merge profiles into one
    question: How do I merge several profiles into one survivor profile?
  - id: getMergeProfile
    intent: List profile merge jobs
    question: Which profile merge jobs have been run?
  - id: getMergeProfileByJobId
    intent: Check the status of a profile merge job
    question: Has my customer merge job finished yet?
  phrasing_ops: 5
  slug: ometria-profiles-api
- baseURL: https://api.ometria.com/v2
  baseurl_source: declared
  description: The Push API from Ometria — 2 operation(s) for push.
  name: Ometria Push API
  phrasing_intents:
  - id: postPush
    intent: Push customer and order data
    question: How do I send contact, order or product data to Ometria in one request?
  - id: getPushErrors
    intent: List push errors
    question: Which records failed when I pushed data to Ometria?
  phrasing_ops: 2
  slug: ometria-push-api
- baseURL: https://api.ometria.com/v2
  baseurl_source: declared
  description: The Transactional Email API from Ometria — 1 operation(s) for transactional email.
  name: Ometria Transactional Email API
  phrasing_intents:
  - id: postTransactionalEmailSend
    intent: Send a transactional email
    question: How do I send a one-off transactional email to a customer?
  phrasing_ops: 1
  slug: ometria-transactional-email-api
- baseURL: https://api.ometria.com/v2
  baseurl_source: declared
  description: The Translation Requests API from Ometria — 4 operation(s) for translation requests.
  name: Ometria Translation Requests API
  phrasing_intents:
  - id: getTranslationsRequests
    intent: List translation requests
    question: Which translation requests are still pending?
  - id: getTranslationsRequestsByRequestId
    intent: Get a translation request
    question: What's the status of a specific translation request?
  - id: getTranslationsRequestsByRequestIdPreview
    intent: Preview a translation request in the source language
    question: Can I see how a translation request will render in the original language before submitting?
  - id: postTranslationsSubmit
    intent: Submit a translation for a pending request
    question: How do I submit my translations for a pending translation request?
  phrasing_ops: 4
  slug: ometria-translation-requests-api
- baseURL: https://api.ometria.com/v2
  baseurl_source: declared
  description: The Unsubscribes API from Ometria — 1 operation(s) for unsubscribes.
  name: Ometria Unsubscribes API
  phrasing_intents:
  - id: getUnsubscribes
    intent: List unsubscribe events
    question: How do I get all email and SMS unsubscribes from a time range?
  phrasing_ops: 1
  slug: ometria-unsubscribes-api
artifact_total: 43
common:
- group: other
  href: https://artifacts.apis.io/ometria/capabilities/ometria-capability-edges.yml
  title: Ometria Business Capability Map
  type: CapabilityMap
  url: capabilities/ometria-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/ometria/well-known/ometria-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ometria-status-security.txt
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ometria.com/reference
- group: other
  href: https://artifacts.apis.io/ometria/vendors/ometria-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ometria-vendors.yml
- group: agent
  href: https://artifacts.apis.io/ometria/agentic-access/ometria-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ometria-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ometria/rules/ometria-rules.yml
  title: ''
  type: Spectral
  url: rules/ometria-rules.yml
- group: design
  href: https://artifacts.apis.io/ometria/json-ld/ometria-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ometria-context.jsonld
- group: design
  href: https://artifacts.apis.io/ometria/vocabulary/ometria-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ometria-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ometria/data-model/ometria-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ometria-data-model.yml
- group: design
  href: https://artifacts.apis.io/ometria/errors/ometria-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ometria-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ometria/conformance/ometria-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ometria-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ometria/llms/ometria-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ometria-llms.txt
- group: auth
  href: https://artifacts.apis.io/ometria/well-known/ometria-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ometria-security.txt
- group: auth
  href: https://artifacts.apis.io/ometria/well-known/ometria-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ometria-portal-security.txt
- group: agent
  href: https://artifacts.apis.io/ometria/well-known/ometria-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ometria-well-known.yml
- group: other
  href: https://artifacts.apis.io/ometria/hosts/ometria-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ometria-hosts.yml
- group: build
  href: https://artifacts.apis.io/ometria/packages/ometria-packages.yml
  title: ''
  type: SDKs
  url: packages/ometria-packages.yml
- group: build
  href: https://artifacts.apis.io/ometria/packages/ometria-packages.yml
  title: ''
  type: Packages
  url: packages/ometria-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.ometria.com/hc/en-gb
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ometria.com/
- group: auth
  title: ''
  type: Security
  url: https://ometria.com/use-cases/security
- group: start
  title: ''
  type: Login
  url: https://app.ometria.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.ometria.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ometria.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ometria
- group: auth
  href: https://artifacts.apis.io/ometria/authentication/ometria-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ometria-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ometria/security/ometria-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ometria-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ometria/security/ometria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ometria-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ometria.com/
- group: company
  title: ''
  type: Blog
  url: https://ometria.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ometria.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ometria.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/ometria/terms/ometria-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ometria-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ometria/privacy/ometria-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ometria-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ometria/eligibility/ometria-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ometria-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ometria/ai-preferences/ometria-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ometria-ai-preferences.yml
created: '2026-10-28'
description: Ometria provides a customer data and experience platform (CDXP) tailored for retail brands, leveraging AI to deliver personalized, cross‑channel marketing and commerce experiences. The platform unifies data ingestion, identity resolution, segmentation, predictive insights, and orchestration across email, SMS, push, web, in‑store and more, helping retailers increase repeat rates, revenue and efficiency.
image: https://ometria.cachely.io/ometria/ZobPRh5LeNNTwzQP_homepage.jpg?auto=format%2Ccompress&rect=0%2C1%2C800%2C418&w=1200&h=627
json_schemas:
- name: Contact
  property_count: 30
  slug: ometria-contact
- name: Custom Event
  property_count: 10
  slug: ometria-custom-event
- name: CustomFieldCreate
  property_count: 4
  slug: ometria-custom-field-create
- name: CustomFieldListResponse
  property_count: 5
  slug: ometria-custom-field-list-response
- name: CustomFieldResponse
  property_count: 7
  slug: ometria-custom-field-response
- name: CustomFieldUpdate
  property_count: 4
  slug: ometria-custom-field-update
- name: DataDeletionGetResponse
  property_count: 8
  slug: ometria-data-deletion-get-response
- name: DataDeletionPostResponse
  property_count: 1
  slug: ometria-data-deletion-post-response
- name: DataDeletionSubmission
  property_count: 6
  slug: ometria-data-deletion-submission
- name: FieldForgetBulkResponse
  property_count: 5
  slug: ometria-field-forget-bulk-response
- name: FieldForgetBulkSubmission
  property_count: 1
  slug: ometria-field-forget-bulk-submission
- name: FieldForgetPostResponse
  property_count: 1
  slug: ometria-field-forget-post-response
- name: FieldForgetRequestPage
  property_count: 4
  slug: ometria-field-forget-request-page
- name: FieldForgetRequest
  property_count: 7
  slug: ometria-field-forget-request
- name: FieldForgetSubmission
  property_count: 2
  slug: ometria-field-forget-submission
- name: Order Extended
  property_count: 19
  slug: ometria-order-extended
- name: Order
  property_count: 24
  slug: ometria-order
- name: Product
  property_count: 17
  slug: ometria-product
- name: Profile
  property_count: 27
  slug: ometria-profile
- name: TransactionalEmail
  property_count: 12
  slug: ometria-transactional-email
- name: TranslationRequestDetails
  property_count: 8
  slug: ometria-translation-request-details
- name: TranslationRequest
  property_count: 6
  slug: ometria-translation-request
- name: TranslationSubmit
  property_count: 3
  slug: ometria-translation-submit
- name: Unsubscribes
  property_count: 7
  slug: ometria-unsubscribes
jsonld:
- class_count: 62
  name: Ometria Context
  property_count: 187
  slug: ometria-context
layout: provider
modified: '2026-10-28'
name: Ometria
nav: Providers
network: true
overview: 'Ometria publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Contacts API, Custom Event API, Custom Fields API, and 10 more. Tagged areas include Company, Retail, Customer Data Platform, Artificial Intelligence, and Marketing.


  The Ometria catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ometria''s developer surface includes API reference, support, documentation, authentication, engineering blog, and 31 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Ometria API Rules
  rule_count: 62
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 13
  slug: ometria-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.07
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 47.7
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ometria/ometria-2026-11-03T140538.png
security:
- kind: authentication
  name: Ometria Authentication
  slug: ometria-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ometria Domain Security
  slug: ometria-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ometria Vulnerability Disclosure
  slug: ometria-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ometria
tags:
- Company
- Retail
- Customer Data Platform
- Artificial Intelligence
- Marketing
website: https://ometria.com/
---
