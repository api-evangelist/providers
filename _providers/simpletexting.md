---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    pagination_ratio: paginated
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
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: SimpleTexting Agentic Access
  operation_count: 38
  slug: simpletexting-agentic-access
  summary_line: 38 operations · 22 acting
api_count: 1
apis:
- baseURL: https://api-app2.simpletexting.com/v2
  baseurl_source: declared
  description: Create and retrieve bulk campaigns to lists and segments.
  name: SimpleTexting Campaigns API
  phrasing_intents:
  - id: getCampaigns
    intent: List my text campaigns
    question: Which text campaigns have I sent or scheduled?
  - id: createCampaign
    intent: Send a text campaign to a list
    question: How do I text a promotion to everyone on a customer list?
  - id: getCampaign
    intent: Look up one campaign
    question: How did a specific campaign go?
  phrasing_ops: 3
  slug: simpletexting-campaigns-api
- baseURL: https://api-app2.simpletexting.com/v2
  baseurl_source: declared
  description: Manage contact lists and list membership.
  name: SimpleTexting Contact Lists API
  phrasing_intents:
  - id: updateList
    intent: Rename a contact list
    question: How do I rename one of my customer lists?
  - id: getLists
    intent: List my contact lists
    question: What customer lists do I have?
  - id: createList
    intent: Create a contact list
    question: How do I start a new list of customers?
  - id: addContactToList
    intent: Add a contact to a list
    question: How do I put a customer on one of my lists?
  - id: getList
    intent: Look up one contact list
    question: What's in a specific list?
  - id: deleteList
    intent: Delete a contact list
    question: How do I delete a list I don't need?
  - id: removeContactFromGroup
    intent: Remove a contact from a list
    question: How do I take one customer off a list?
  phrasing_ops: 7
  slug: simpletexting-contact-lists-api
- baseURL: https://api-app2.simpletexting.com/v2
  baseurl_source: declared
  description: Read dynamic contact segments.
  name: SimpleTexting Contact Segments API
  phrasing_intents:
  - id: getSegments
    intent: List my contact segments
    question: What customer segments do I have set up?
  phrasing_ops: 1
  slug: simpletexting-contact-segments-api
- baseURL: https://api-app2.simpletexting.com/v2
  baseurl_source: declared
  description: Create, read, update, and delete individual contacts.
  name: SimpleTexting Contacts API
  phrasing_intents:
  - id: getContact
    intent: Look up one contact
    question: What do I have saved about a specific customer?
  - id: updateContact
    intent: Update an existing contact
    question: How do I change a customer's name or birthday on their existing contact?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a customer from my contacts?
  - id: getContacts
    intent: List my contacts
    question: Where can I see all my contacts?
  - id: createContact
    intent: Add a new contact
    question: How do I add a new customer with their phone and birthday?
  phrasing_ops: 5
  slug: simpletexting-contacts-api
- baseURL: https://api-app2.simpletexting.com/v2
  baseurl_source: declared
  description: Batch update and delete groups of contacts.
  name: SimpleTexting Contacts - Batch Operations API
  phrasing_intents:
  - id: processBatchUpdate
    intent: Update many contacts at once
    question: How do I update a whole group of contacts in one go?
  - id: processBatchDelete
    intent: Delete many contacts at once
    question: Can I delete a bunch of contacts by phone number at once?
  - id: getBatchUpdateResults
    intent: Check results of a bulk contact update
    question: Did my bulk contact update finish successfully?
  phrasing_ops: 3
  slug: simpletexting-contacts-batch-operations-api
- baseURL: https://api-app2.simpletexting.com/v2
  baseurl_source: declared
  description: Read account custom fields / merge tags.
  name: SimpleTexting Custom Fields API
  phrasing_intents:
  - id: getCustomFields
    intent: List my custom contact fields
    question: What custom fields do I store on contacts?
  phrasing_ops: 1
  slug: simpletexting-custom-fields-api
- baseURL: https://api-app2.simpletexting.com/v2
  baseurl_source: declared
  description: Upload and manage MMS media items.
  name: SimpleTexting Media Items API
  phrasing_intents:
  - id: upload
    intent: Upload an image file for texts
    question: How do I upload a picture from my computer to send in a text?
  - id: uploadByLink
    intent: Add media from a web link
    question: Can I add an image to my media library from a URL?
  - id: getMediaItems
    intent: List my uploaded media
    question: What images have I uploaded?
  - id: getMediaItem
    intent: Look up one media file
    question: What are the details of a specific uploaded image?
  - id: delete
    intent: Delete a media file
    question: How do I remove an image I uploaded?
  phrasing_ops: 5
  slug: simpletexting-media-items-api
- baseURL: https://api-app2.simpletexting.com/v2
  baseurl_source: declared
  description: Send and retrieve one-to-one SMS / MMS messages.
  name: SimpleTexting Messages API
  phrasing_intents:
  - id: getMessages
    intent: List my text messages
    question: Where can I see texts exchanged with a particular customer?
  - id: createMessage
    intent: Send a text to one customer
    question: How do I text a customer a reminder about their appointment?
  - id: evaluateMessage
    intent: Preview a message before sending
    question: Will my text be too long or cost extra credits before I send it?
  - id: getMessage
    intent: Look up one text message
    question: What's the status of a specific text?
  phrasing_ops: 4
  slug: simpletexting-messages-api
- baseURL: https://api-app2.simpletexting.com/v2
  baseurl_source: declared
  description: Account information and sending phone numbers.
  name: SimpleTexting Tenant API
  phrasing_intents:
  - id: getTenantInfo
    intent: View my account information
    question: What account information does SimpleTexting have for me?
  phrasing_ops: 1
  slug: simpletexting-tenant-api
- baseURL: https://api-app2.simpletexting.com/v2
  baseurl_source: declared
  description: Subscribe to platform events via HTTP callbacks.
  name: SimpleTexting Webhooks API
  phrasing_intents:
  - id: updateWebhook
    intent: Change an existing webhook
    question: How do I point an existing webhook to a new URL?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop sending events to a webhook?
  - id: getWebhooks
    intent: List my webhooks
    question: Which webhooks have I set up?
  - id: createWebhook
    intent: Set up a new webhook
    question: How do I get my other software notified when a customer texts back?
  phrasing_ops: 4
  slug: simpletexting-webhooks-api
- baseURL: https://api-app2.simpletexting.com/v2
  baseurl_source: declared
  description: The Tenant phones API from SimpleTexting — 1 operation(s) for tenant phones.
  name: SimpleTexting Tenant phones API
  phrasing_intents:
  - id: getTenantPhones
    intent: List my business phone numbers
    question: Which phone numbers does my account send from?
  phrasing_ops: 1
  slug: simpletexting-tenant-phones-api
- baseURL: https://api-app2.simpletexting.com/v2
  baseurl_source: declared
  description: 'Use webhooks to communicate between the SimpleTexting platform and your server. Webhooks can be used to forward messages as well as provide info about unsubscribes and message delivery. SimpleTexting '
  name: SimpleTexting Webhook Reports API
  phrasing_intents:
  - id: unsubscribeMessageReport
    intent: Receive unsubscribe notifications
    question: What does the notification look like when a customer opts out?
  - id: incomingMessageReport
    intent: Receive incoming or outgoing message notifications
    question: What data comes in when a customer texts me back?
  - id: deliveryMessageReport
    intent: Receive delivery status notifications
    question: How will I find out if a text failed to deliver?
  phrasing_ops: 3
  slug: simpletexting-webhook-reports-api
artifact_total: 39
asyncapis:
- description: ''
  name: Simpletexting Webhooks
  slug: simpletexting-webhooks
collections:
- collection_type: open
  name: SimpleTexting API Documentation Campaigns API
  slug: open-simpletexting-campaigns-api
- collection_type: open
  name: SimpleTexting API Documentation Contact Lists API
  slug: open-simpletexting-contact-lists-api
- collection_type: open
  name: SimpleTexting API Documentation Contact Segments API
  slug: open-simpletexting-contact-segments-api
- collection_type: open
  name: SimpleTexting API Documentation Contacts API
  slug: open-simpletexting-contacts-api
- collection_type: open
  name: SimpleTexting API Documentation Contacts - Batch Operations API
  slug: open-simpletexting-contacts-batch-operations-api
- collection_type: open
  name: SimpleTexting API Documentation Custom Fields API
  slug: open-simpletexting-custom-fields-api
- collection_type: open
  name: SimpleTexting API Documentation Media Items API
  slug: open-simpletexting-media-items-api
- collection_type: open
  name: SimpleTexting API Documentation Messages API
  slug: open-simpletexting-messages-api
- collection_type: open
  name: SimpleTexting API Documentation Tenant API
  slug: open-simpletexting-tenant-api
- collection_type: open
  name: SimpleTexting API Documentation Tenant phones API
  slug: open-simpletexting-tenant-phones-api
- collection_type: open
  name: SimpleTexting API Documentation Webhook Reports API
  slug: open-simpletexting-webhook-reports-api
- collection_type: open
  name: SimpleTexting API Documentation Webhooks API
  slug: open-simpletexting-webhooks-api
- collection_type: open
  name: SimpleTexting API Documentation
  slug: open-simpletexting
common:
- group: other
  href: https://artifacts.apis.io/simpletexting/capabilities/simpletexting-capability-edges.yml
  title: SimpleTexting Business Capability Map
  type: CapabilityMap
  url: capabilities/simpletexting-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/simpletexting/agentic-access/simpletexting-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simpletexting-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/simpletexting/security/simpletexting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simpletexting-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/simpletexting/authentication/simpletexting-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simpletexting-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://simpletexting.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simpletexting
- group: company
  title: ''
  type: Website
  url: https://simpletexting.com/
- group: docs
  title: ''
  type: Documentation
  url: https://simpletexting.com/api/docs/
- group: commercial
  href: https://artifacts.apis.io/simpletexting/plans/simpletexting-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simpletexting-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/simpletexting/rate-limits/simpletexting-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simpletexting-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simpletexting/finops/simpletexting-finops.yml
  title: ''
  type: FinOps
  url: finops/simpletexting-finops.yml
- group: build
  href: https://artifacts.apis.io/simpletexting/packages/simpletexting-packages.yml
  title: ''
  type: Packages
  url: packages/simpletexting-packages.yml
- group: agent
  href: https://artifacts.apis.io/simpletexting/llms/simpletexting-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simpletexting-llms.txt
- group: design
  href: https://artifacts.apis.io/simpletexting/conformance/simpletexting-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simpletexting-conformance.yml
- group: auth
  href: https://artifacts.apis.io/simpletexting/conformance/simpletexting-conformance.yml
  title: ''
  type: Compliance
  url: conformance/simpletexting-conformance.yml
- group: design
  href: https://artifacts.apis.io/simpletexting/errors/simpletexting-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simpletexting-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simpletexting/lifecycle/simpletexting-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simpletexting-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.simpletexting.com/
- group: design
  href: https://artifacts.apis.io/simpletexting/conventions/simpletexting-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simpletexting-conventions.yml
- group: design
  href: https://artifacts.apis.io/simpletexting/data-model/simpletexting-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simpletexting-data-model.yml
- group: design
  href: https://artifacts.apis.io/simpletexting/components/simpletexting-components.yml
  title: ''
  type: Components
  url: components/simpletexting-components.yml
- group: design
  href: https://artifacts.apis.io/simpletexting/asyncapi/simpletexting-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/simpletexting-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/simpletexting/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://simpletexting.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://api-doc.simpletexting.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.simpletexting.com/en/
- group: operate
  title: ''
  type: Support
  url: https://help.simpletexting.com/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://simpletexting.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app2.simpletexting.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app2.simpletexting.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simpletexting.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simpletexting.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/simpletexting/terms/simpletexting-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/simpletexting-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/simpletexting/privacy/simpletexting-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simpletexting-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/simpletexting/eligibility/simpletexting-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/simpletexting-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/simpletexting/ai-preferences/simpletexting-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/simpletexting-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/simpletexting/data-license/simpletexting-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/simpletexting-data-license.yml
created: '2026-06-20'
description: SimpleTexting is a business SMS and MMS marketing platform. Its v2 REST API lets developers send single text messages, run bulk campaigns to lists and segments, manage contacts and contact lists, upload MMS media, provision sending numbers, and subscribe to delivery and incoming-message webhooks, all authenticated with a bearer token.
finops:
- has_sources: true
  method: derived
  name: SimpleTexting Finops
  primary_unit: number
  service_category: ''
  slug: simpletexting-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simpletexting.png
layout: provider
modified: '2026-08-13'
name: SimpleTexting
nav: Providers
network: true
overview: 'SimpleTexting publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Campaigns API, Contact Lists API, Contact Segments API, and 9 more. Tagged areas include SMS, MMS, Messaging, Marketing, and Text Messaging.


  The SimpleTexting catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SimpleTexting''s developer surface includes authentication, engineering blog, documentation, API reference, support, pricing, signup flow, and 30 more developer resources.'
plans:
- name: SimpleTexting Plans Pricing
  plan_count: 8
  slug: simpletexting-plans-pricing
- name: SimpleTexting Price Estimates
  plan_count: 0
  slug: simpletexting-price-estimates
random_paper: 21
rate_limits:
- limit_count: 4
  name: SimpleTexting Rate Limits
  slug: simpletexting-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: SimpleTexting API Rules
  rule_count: 62
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 8
  slug: simpletexting-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 20.4
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 53.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.33
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 58.6
    developer_ergonomics: 40.1
    discoverability: 66.1
    operational_transparency: 50.0
  previous_composite: 54.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/simpletexting/simpletexting-2026-06-20T193933.png
security:
- kind: authentication
  name: SimpleTexting Authentication
  slug: simpletexting-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SimpleTexting Domain Security
  slug: simpletexting-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Build and maintain a contact list
  slug: simpletexting-build-a-contact-list
  url: https://artifacts.apis.io/simpletexting/skills/simpletexting-build-a-contact-list.md
- name: Run a bulk campaign to a list or segment
  slug: simpletexting-run-a-bulk-campaign
  url: https://artifacts.apis.io/simpletexting/skills/simpletexting-run-a-bulk-campaign.md
- name: Send a single SMS or MMS
  slug: simpletexting-send-a-text-message
  url: https://artifacts.apis.io/simpletexting/skills/simpletexting-send-a-text-message.md
- name: Send an MMS with uploaded media
  slug: simpletexting-send-an-mms-with-media
  url: https://artifacts.apis.io/simpletexting/skills/simpletexting-send-an-mms-with-media.md
- name: Subscribe to delivery and incoming-message events
  slug: simpletexting-subscribe-to-events
  url: https://artifacts.apis.io/simpletexting/skills/simpletexting-subscribe-to-events.md
slug: simpletexting
tags:
- SMS
- MMS
- Messaging
- Marketing
- Text Messaging
- SMS Marketing
- Communications
- Campaigns
- Contacts
- Webhook
- A2P 10DLC
website: https://simpletexting.com/
---
