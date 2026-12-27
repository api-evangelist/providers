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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Thanks.io Agentic Access
  operation_count: 52
  slug: thanks-io-agentic-access
  summary_line: 52 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.thanks.io/api/v2
  baseurl_source: declared
  description: 'Your Creatives library: saved pairings of an image template and a message template. Sending one by `creative_id` is the recommended way to send. Creatives are designed in your dashboard; these endpoin'
  name: Thanks.io Creatives Library API
  phrasing_intents:
  - id: getCreatives
    intent: List creatives in the library
    question: What postcard and letter templates are in my Creatives library?
  - id: getCreative
    intent: Get one creative with its templates
    question: What image and message templates make up a specific creative?
  phrasing_ops: 2
  slug: thanks-io-creatives-library-api
- baseURL: https://api.thanks.io/api/v2
  baseurl_source: declared
  description: The Dynamic Images API from Thanks.io — 1 operation(s) for dynamic images.
  name: Thanks.io Dynamic Images API
  phrasing_intents:
  - id: getBuildImageTemplate
    intent: Build a postcard front image
    question: How do I generate a personalized postcard front image with dynamic fields?
  phrasing_ops: 1
  slug: thanks-io-dynamic-images-api
- baseURL: https://api.thanks.io/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Giftcards API from Thanks.io — 2 operation(s) for giftcards.
  name: Thanks.io Giftcards API
  phrasing_intents:
  - id: listGiftcardBrands
    intent: List giftcard brands
    question: Which giftcard brands can I send?
  - id: listGiftcardBrandsAsList
    intent: List giftcard brands as a flat list
    question: Can I get the giftcard brands as a flat list?
  phrasing_ops: 2
  slug: thanks-io-giftcards-api
- baseURL: https://api.thanks.io/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Handwriting Styles API from Thanks.io — 1 operation(s) for handwriting styles.
  name: Thanks.io Handwriting Styles API
  phrasing_intents:
  - id: listHandwritingStyles
    intent: List handwriting styles for letters
    question: Which handwriting styles can I use for a personalized letter?
  phrasing_ops: 1
  slug: thanks-io-handwriting-styles-api
- baseURL: https://api.thanks.io/api/v2
  baseurl_source: declared
  description: The Image Templates API from Thanks.io — 1 operation(s) for image templates.
  name: Thanks.io Image Templates API
  phrasing_intents:
  - id: getImageTemplates
    intent: List image templates
    question: What image templates are available for postcards and letters?
  phrasing_ops: 1
  slug: thanks-io-image-templates-api
- baseURL: https://api.thanks.io/api/v2
  baseurl_source: declared
  description: The Mailing Lists API from Thanks.io — 5 operation(s) for mailing lists.
  name: Thanks.io Mailing Lists API
  phrasing_intents:
  - id: getMailingLists
    intent: List mailing lists
    question: What mailing lists do I have for sending postcards?
  - id: createMailingList
    intent: Create a mailing list
    question: How do I create a new mailing list for a campaign?
  - id: getMailingListDetails
    intent: Get a mailing list's details
    question: What is the description and QR code of a mailing list?
  - id: deleteMailingList
    intent: Delete a mailing list
    question: How do I delete a mailing list I no longer use?
  - id: getMailingListsUtilsRecipientsByMailingListId
    intent: List recipients of a mailing list
    question: Who are the recipients on a mailing list?
  - id: postMailingListsUtilsBuyRadiusSearch
    intent: Buy a radius search mailing list
    question: How do I buy a radius search mailing list around an address?
  - id: postMailingListsUtilsCountRadiusSearch
    intent: Count records a radius search would find
    question: How many records would a radius search return before I buy it?
  phrasing_ops: 7
  slug: thanks-io-mailing-lists-api
- baseURL: https://api.thanks.io/api/v2
  baseurl_source: declared
  description: The Message Templates API from Thanks.io — 2 operation(s) for message templates.
  name: Thanks.io Message Templates API
  phrasing_intents:
  - id: getMessageTemplates
    intent: List message templates
    question: What message templates are available for my account?
  - id: createMessageTemplate
    intent: Create a message template
    question: How do I create a new postcard template with a handwritten style?
  - id: getMessageTemplate
    intent: Get a message template
    question: How do I view the content of one message template?
  - id: updateMessageTemplate
    intent: Update a message template
    question: Can I change the handwriting style on an existing template?
  - id: deleteMessageTemplate
    intent: Delete a message template
    question: How do I delete a template I no longer use?
  phrasing_ops: 5
  slug: thanks-io-message-templates-api
- baseURL: https://api.thanks.io/api/v2
  baseurl_source: declared
  description: The Order Estimates API from Thanks.io — 6 operation(s) for order estimates.
  name: Thanks.io Order Estimates API
  phrasing_intents:
  - id: postEstimatePostcard
    intent: Estimate the cost of a postcard
    question: How much will a personalized handwritten postcard cost before I send it?
  - id: postEstimateWindowedletter
    intent: Estimate a windowed letter
    question: What is the price of a windowed letter with a handwritten cover?
  - id: postEstimateWindowlessletter
    intent: Estimate a windowless letter
    question: How much does a windowless letter cost to mail?
  - id: postEstimateNotecard
    intent: Estimate a notecard
    question: What does a personalized notecard cost before I mail it?
  - id: postEstimateMagnacard
    intent: Estimate a magnacard
    question: How much will a magnacard cost to send?
  - id: postEstimateGiftcard
    intent: Estimate a giftcard
    question: What is the cost of a giftcard with a specific face value?
  phrasing_ops: 6
  slug: thanks-io-order-estimates-api
- baseURL: https://api.thanks.io/api/v2
  baseurl_source: declared
  description: The Orders API from Thanks.io — 6 operation(s) for orders.
  name: Thanks.io Orders API
  phrasing_intents:
  - id: getOrdersList
    intent: List recent mailings
    question: What postcards and letters have I sent recently?
  - id: getOrdersByOrderIdTrack
    intent: Track a mailing's delivery status
    question: Has my mailing been delivered yet?
  - id: getOrdersByOrderIdItems
    intent: List the pieces in an order
    question: Which recipient got each piece in my mailing?
  - id: putOrdersByOrderIdCancel
    intent: Cancel a mailing
    question: Can I cancel a mailing that's still in reviewing?
  - id: postOrdersByOrderIdReplay
    intent: Re-mail a previously sent order
    question: Can I send the same creative to a different audience?
  - id: putOrderItemsByOrderItemIdInvalidateGiftcard
    intent: Invalidate a gift card
    question: Can I invalidate a gift card that was sent by mistake?
  phrasing_ops: 6
  slug: thanks-io-orders-api
- baseURL: https://api.thanks.io/api/v2
  baseurl_source: declared
  description: The Recipients API from Thanks.io — 4 operation(s) for recipients.
  name: Thanks.io Recipients API
  phrasing_intents:
  - id: getRecipientsDetails
    intent: Get a recipient's details
    question: What are the mailing address and phone number on file for a recipient?
  - id: updateRecipientDetails
    intent: Update a recipient's details
    question: How do I change a recipient's mailing address?
  - id: deleteRecipient
    intent: Delete a recipient
    question: How do I remove a recipient from my mailing list?
  - id: createRecipient
    intent: Add a recipient
    question: How do I add a new person to my mailing list?
  - id: createMultipleRecipients
    intent: Add many recipients at once
    question: Can I bulk add several recipients in one request?
  - id: deleteRecipientByAddress
    intent: Delete a recipient by address or email
    question: How do I remove a recipient when I only have their address?
  phrasing_ops: 6
  slug: thanks-io-recipients-api
- baseURL: https://api.thanks.io/api/v2
  baseurl_source: declared
  description: The Send Mailer API from Thanks.io — 6 operation(s) for send mailer.
  name: Thanks.io Send Mailer API
  phrasing_intents:
  - id: postSendPostcard
    intent: Send a printed postcard
    question: How do I send a handwritten postcard to a mailing list?
  - id: postSendMagnacard
    intent: Send a Magnacard
    question: What is a Magnacard and how do I send one?
  - id: postSendWindowedletter
    intent: Send a letter in a windowed envelope
    question: How do I send a letter with a window so the recipient's name shows through?
  - id: postSendWindowlessletter
    intent: Send a letter in a windowless envelope
    question: How do I send a letter sealed in a windowless envelope?
  - id: postSendNotecard
    intent: Send a folded notecard
    question: How do I send a folded notecard with a handwritten message inside?
  - id: postSendGiftcard
    intent: Send a gift card
    question: How do I send a gift card to someone?
  phrasing_ops: 6
  slug: thanks-io-send-mailer-api
- baseURL: https://api.thanks.io/api/v2
  baseurl_source: declared
  description: The Webhook Events API from Thanks.io — 0 operation(s) for webhook events.
  name: Thanks.io Webhook Events API
  slug: thanks-io-webhook-events-api
- baseURL: https://api.thanks.io/api/v2
  baseurl_source: declared
  description: The Webhooks API from Thanks.io — 2 operation(s) for webhooks.
  name: Thanks.io Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List configured webhooks
    question: Which webhook destinations are configured on my account?
  - id: createWebhook
    intent: Create a webhook destination
    question: How do I get a webhook to notify my server when a mailing is scanned?
  - id: updateWebhook
    intent: Update a webhook destination
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook destination
    question: How do I stop a webhook from firing?
  phrasing_ops: 4
  slug: thanks-io-webhooks-api
- baseURL: https://api.thanks.io/api/v2
  baseurl_source: declared
  description: The Subaccounts API from Thanks.io — 2 operation(s) for subaccounts.
  name: Thanks.io Subaccounts API
  phrasing_intents:
  - id: getSubAccounts
    intent: List sub-accounts
    question: Which sub-accounts exist under my account?
  - id: createSubAccount
    intent: Create a sub-account
    question: How do I create a sub-account for a team member?
  - id: getSubAccountDetails
    intent: Get a sub-account's details
    question: What return address is set on a sub-account?
  - id: updateSubAccount
    intent: Update a sub-account
    question: Can I change the return name on an existing sub-account?
  - id: deleteSubAccount
    intent: Delete a sub-account
    question: How do I delete a sub-account I no longer use?
  phrasing_ops: 5
  slug: thanks-io-subaccounts-api
artifact_total: 47
asyncapis:
- description: ''
  name: Thanks Io Webhooks
  slug: thanks-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/thanks-io/capabilities/thanks-io-capability-edges.yml
  title: Thanks.io Business Capability Map
  type: CapabilityMap
  url: capabilities/thanks-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thanks-io/mcp/thanks-io-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/thanks-io-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/thanks-io/agentic-access/thanks-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thanks-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/thanks-io/rate-limits/thanks-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thanks-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thanks-io/plans/thanks-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thanks-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thanks-io/rules/thanks-io-rules.yml
  title: ''
  type: Spectral
  url: rules/thanks-io-rules.yml
- group: design
  href: https://artifacts.apis.io/thanks-io/json-ld/thanks-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thanks-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/thanks-io/vocabulary/thanks-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thanks-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thanks-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thanks-io/asyncapi/thanks-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/thanks-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/thanks-io/data-model/thanks-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thanks-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://thanks.io/security
- group: auth
  href: https://artifacts.apis.io/thanks-io/authentication/thanks-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thanks-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/thanks-io/errors/thanks-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thanks-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thanks-io/conformance/thanks-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thanks-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thanks-io/llms/thanks-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thanks-io-llms.txt
- group: other
  href: https://artifacts.apis.io/thanks-io/a2a/thanks-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/thanks-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/thanks-io/well-known/thanks-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thanks-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/thanks-io/hosts/thanks-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thanks-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/thanks-io/vendors/thanks-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thanks-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/thanks-io/packages/thanks-io-packages.yml
  title: ''
  type: SDKs
  url: packages/thanks-io-packages.yml
- group: build
  href: https://artifacts.apis.io/thanks-io/packages/thanks-io-packages.yml
  title: ''
  type: Packages
  url: packages/thanks-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://thanks.io/security
- group: start
  title: ''
  type: Login
  url: https://api.thanks.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thanks-io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.thanks.io/quickstart
- group: auth
  href: https://artifacts.apis.io/thanks-io/security/thanks-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/thanks-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/thanks-io/security/thanks-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thanks-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thanks.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thanks.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.thanks.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://thanks.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thanks.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thanks.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://help.thanks.io
- group: commercial
  href: https://artifacts.apis.io/thanks-io/terms/thanks-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thanks-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thanks-io/privacy/thanks-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thanks-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thanks-io/compliance/thanks-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/thanks-io-compliance.yml
- group: other
  href: https://artifacts.apis.io/thanks-io/eligibility/thanks-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thanks-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thanks-io/ai-preferences/thanks-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thanks-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thanks-io/data-license/thanks-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thanks-io-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.thanks.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.thanks.io/.well-known/skills/index.json
created: '2026-10-28'
description: Thanks.io provides AI‑powered direct‑mail automation, letting businesses send handwritten‑style postcards, letters and gift cards via an API. Users can design mail with AI, add QR tracking, and integrate with e‑commerce platforms. Free samples and a $10 credit are offered for new accounts.
finops:
- has_sources: true
  method: derived
  name: Thanks.io Finops
  primary_unit: subscription
  service_category: ''
  slug: thanks-io-finops
  template: false
image: https://thanks.io/og-image.jpg?v=2
json_schemas:
- name: creative
  property_count: 18
  slug: thanks-io-creative
- name: Estimate Response
  property_count: 2
  slug: thanks-io-estimate-response
- name: giftcard-group-list
  property_count: 1
  slug: thanks-io-giftcard-group-list
- name: giftcard-group
  property_count: 2
  slug: thanks-io-giftcard-group
- name: image-template
  property_count: 9
  slug: thanks-io-image-template
- name: links
  property_count: 4
  slug: thanks-io-links
- name: message-template-create
  property_count: 15
  slug: thanks-io-message-template-create
- name: message-template
  property_count: 22
  slug: thanks-io-message-template
- name: message-template-update
  property_count: 15
  slug: thanks-io-message-template-update
- name: meta
  property_count: 7
  slug: thanks-io-meta
- name: order-item
  property_count: 9
  slug: thanks-io-order-item
- name: recipient-create
  property_count: 31
  slug: thanks-io-recipient-create
- name: recipient
  property_count: 28
  slug: thanks-io-recipient
- name: send-mailer-base
  property_count: 18
  slug: thanks-io-send-mailer-base
- name: Send Mailer Order Submitted Response
  property_count: 40
  slug: thanks-io-send-mailer-order-response
- name: sub-account-create
  property_count: 7
  slug: thanks-io-sub-account-create
- name: sub-account
  property_count: 9
  slug: thanks-io-sub-account
- name: webhook-type
  property_count: 0
  slug: thanks-io-webhook-type
jsonld:
- class_count: 26
  name: Thanks Io Context
  property_count: 174
  slug: thanks-io-context
layout: provider
modified: '2026-10-28'
name: Thanks.io
nav: Providers
network: true
overview: 'Thanks.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Creatives Library API, Dynamic Images API, Giftcards API, and 11 more. Tagged areas include Company, Artificial Intelligence, Direct Mail, and Automation.


  The Thanks.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Thanks.io''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, support, and 37 more developer resources.'
plans:
- name: Thanks.io Plans Pricing
  plan_count: 3
  slug: thanks-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: Thanks.io Rate Limits
  slug: thanks-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Thanks.io API Rules
  rule_count: 62
  severity_counts:
    error: 45
    hint: 0
    info: 7
    warn: 10
  slug: thanks-io-rules
score:
  band: exemplar
  composite: 67.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.52
  coverage:
    artifact_dirs: 40
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 52.9
    discoverability: 66.7
    operational_transparency: 50.0
  previous_composite: 67.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thanks-io/thanks-io-2026-11-03T144531.png
security:
- kind: authentication
  name: Thanks.io Authentication
  slug: thanks-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Thanks.io Domain Security
  slug: thanks-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Thanks.io Trust Center
  slug: thanks-io-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 5
skills:
- name: thanks-io-create-and-retrieve-message-template
  slug: thanks-io-create-and-retrieve-message-template
  url: https://artifacts.apis.io/thanks-io/skills/thanks-io-create-and-retrieve-message-template.md
- name: thanks-io-create-and-retrieve-recipient
  slug: thanks-io-create-and-retrieve-recipient
  url: https://artifacts.apis.io/thanks-io/skills/thanks-io-create-and-retrieve-recipient.md
- name: thanks-io-create-sub-account
  slug: thanks-io-create-sub-account
  url: https://artifacts.apis.io/thanks-io/skills/thanks-io-create-sub-account.md
- name: thanks-io-manage-mailing-list
  slug: thanks-io-manage-mailing-list
  url: https://artifacts.apis.io/thanks-io/skills/thanks-io-manage-mailing-list.md
- name: thanks-io-manage-webhook
  slug: thanks-io-manage-webhook
  url: https://artifacts.apis.io/thanks-io/skills/thanks-io-manage-webhook.md
slug: thanks-io
tags:
- Company
- Artificial Intelligence
- Direct Mail
- Automation
website: https://thanks.io/
---
