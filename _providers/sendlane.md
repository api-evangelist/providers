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
  band: agent-aware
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
    event_surface_described: verified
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
  score: 28.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Automations API from Sendlane — 1 operation(s) for automations.
  name: Sendlane Automations API
  phrasing_intents:
  - id: post-automations-copy
    intent: Copy automations
    question: How do I duplicate a set of automations?
  phrasing_ops: 1
  slug: sendlane-automations-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Campaigns API from Sendlane — 3 operation(s) for campaigns.
  name: Sendlane Campaigns API
  phrasing_intents:
  - id: get-campaigns
    intent: List email campaigns
    question: Which email campaigns have I created?
  - id: get-campaigns-campaignId
    intent: Get one email campaign
    question: How do I view the details of a single campaign?
  - id: get-campaigns-report
    intent: Get a campaign's report
    question: How did a particular campaign perform?
  phrasing_ops: 3
  slug: sendlane-campaigns-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Contacts API from Sendlane — 18 operation(s) for contacts.
  name: Sendlane Contacts API
  phrasing_intents:
  - id: get-contacts
    intent: List contacts
    question: How do I get all my contacts?
  - id: get-contacts-contactId
    intent: Get a contact
    question: How do I look up one contact by ID?
  - id: delete-contacts-contactId
    intent: Delete a contact
    question: How do I remove a contact from my account?
  - id: get-contacts-unsubscribed
    intent: List unsubscribed contacts
    question: Which contacts have unsubscribed?
  - id: get-contacts-contactId-custom-fields
    intent: List a contact's custom fields
    question: What custom fields are set on a contact?
  - id: post-contacts-contactId-custom-fields
    intent: Set custom fields on a contact
    question: How do I add custom field values to a contact?
  - id: get-contacts-contactId-custom-fields-contactCustomFieldId
    intent: Get one custom field on a contact
    question: How do I read a single custom field value on a contact?
  - id: delete-contacts-contactId-custom-fields-contactCustomFieldId
    intent: Remove a custom field from a contact
    question: How do I clear one custom field value on a contact?
  phrasing_ops: 26
  slug: sendlane-contacts-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Custom Fields API from Sendlane — 2 operation(s) for custom fields.
  name: Sendlane Custom Fields API
  phrasing_intents:
  - id: get-custom-fields
    intent: List custom fields
    question: What custom fields have been added to my account?
  - id: post-custom-fields
    intent: Create a custom field
    question: How do I add a custom field to store extra subscriber data?
  - id: get-custom-fields-customFieldId
    intent: Get a custom field
    question: What type is a particular custom field?
  - id: patch-custom-fields-customFieldId
    intent: Update a custom field
    question: Can I rename an existing custom field?
  phrasing_ops: 4
  slug: sendlane-custom-fields-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Custom Integration Events API from Sendlane — 2 operation(s) for custom integration events.
  name: Sendlane Custom Integration Events API
  phrasing_intents:
  - id: index-custom-events
    intent: List custom events for an integration
    question: What custom events have been fired for my custom integration?
  - id: create-custom-event
    intent: Fire a custom event on an integration
    question: How do I fire a custom event from my own integration?
  - id: show-custom-event
    intent: Get one custom event on an integration
    question: How do I look up a single custom event fired on my integration?
  - id: delete-custom-event
    intent: Delete a custom event from an integration
    question: How do I delete a custom event my integration fired?
  phrasing_ops: 4
  slug: sendlane-custom-integration-events-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Custom Integration Webhooks API from Sendlane — 9 operation(s) for custom integration webhooks.
  name: Sendlane Custom Integration Webhooks API
  phrasing_intents:
  - id: post-tracking-added-to-cart
    intent: Track a product added to a cart
    question: How do I send a cart add event from my store to Sendlane?
  - id: post-tracking-back-in-stock
    intent: Track a back-in-stock alert
    question: How do I notify Sendlane when a back-ordered product comes back in stock?
  - id: post-tracking-category-added
    intent: Track a category added to a customer's account
    question: How do I record that a customer added a category to their account?
  - id: post-tracking-checkout-started
    intent: Track a checkout start
    question: How do I tell Sendlane a customer started checkout?
  - id: post-tracking-customer-added
    intent: Track a new customer added
    question: How do I send a new customer to Sendlane?
  - id: post-tracking-order-placed
    intent: Track an order placed
    question: How do I send an order to Sendlane when it's placed?
  - id: post-tracking-product-added
    intent: Track a product added to a cart
    question: How do I track a product being added to a cart?
  - id: post-tracking-product-viewed
    intent: Track a product viewed
    question: How do I track a customer viewing a product?
  phrasing_ops: 9
  slug: sendlane-custom-integration-webhooks-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Custom Integrations API from Sendlane — 2 operation(s) for custom integrations.
  name: Sendlane Custom Integrations API
  phrasing_intents:
  - id: list-custom-integrations
    intent: List custom integrations
    question: Which custom integrations are set up in my account?
  - id: create-custom-integration
    intent: Create a custom integration
    question: How do I connect a third-party system to Sendlane with a custom integration?
  - id: delete-custom-integration
    intent: Delete a custom integration
    question: How do I remove a custom integration I no longer use?
  phrasing_ops: 3
  slug: sendlane-custom-integrations-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The List Contacts API from Sendlane — 2 operation(s) for list contacts.
  name: Sendlane List Contacts API
  phrasing_intents:
  - id: post-lists-listId-contacts
    intent: Add contacts to a list
    question: How do I add a new contact to a list?
  - id: get-lists-listId-contacts
    intent: List contacts on a list
    question: Who is on a particular list?
  - id: get-lists-listId-contacts-contactId
    intent: Get a contact on a list
    question: What are the details of one contact on a list?
  - id: delete-lists-listId-contacts-contactId
    intent: Remove a contact from a list
    question: How do I remove a contact from a list?
  phrasing_ops: 4
  slug: sendlane-list-contacts-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Lists API from Sendlane — 3 operation(s) for lists.
  name: Sendlane Lists API
  phrasing_intents:
  - id: get-lists
    intent: List email lists
    question: Which email lists do I have in Sendlane?
  - id: post-lists
    intent: Create an email list
    question: How do I create a new email list?
  - id: delete-lists-listId
    intent: Delete an email list
    question: How do I delete an email list?
  - id: put-lists-listId
    intent: Rename or update an email list
    question: How do I rename an existing email list?
  - id: get-lists-listId
    intent: Get an email list
    question: What are the details of one email list?
  - id: get-lists-unsubscribed
    intent: List subscribers who unsubscribed from a list
    question: Who has unsubscribed from a list?
  phrasing_ops: 6
  slug: sendlane-lists-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Segments API from Sendlane — 3 operation(s) for segments.
  name: Sendlane Segments API
  phrasing_intents:
  - id: get-segments-segmentId-contacts
    intent: List contacts in a segment
    question: Who is in a particular segment?
  - id: get-segments
    intent: List all segments
    question: What segments do I have?
  - id: get-segments-segmentId
    intent: Get a segment
    question: What are the settings of one segment?
  phrasing_ops: 3
  slug: sendlane-segments-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Senders API from Sendlane — 2 operation(s) for senders.
  name: Sendlane Senders API
  phrasing_intents:
  - id: get-senders
    intent: List sender profiles
    question: Which sender profiles are set up for sending emails?
  - id: post-senders
    intent: Create a sender profile
    question: How do I add a new sender profile with a reply email?
  - id: get-senders-senderId
    intent: Get a sender profile
    question: What address and email does a sender profile use?
  - id: patch-senders-senderId
    intent: Update a sender profile
    question: Can I change the reply email on an existing sender profile?
  - id: delete-senders-senderId
    intent: Delete a sender profile
    question: How do I remove a sender profile?
  phrasing_ops: 5
  slug: sendlane-senders-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The SMS API from Sendlane — 3 operation(s) for sms.
  name: Sendlane SMS API
  phrasing_intents:
  - id: get-sms-messages
    intent: List SMS messages sent
    question: Which text messages have been sent through Sendlane?
  - id: get-sms-message
    intent: Get one SMS message
    question: What was the content of a specific text message?
  - id: get-sms-report
    intent: Get delivery report for an SMS
    question: Did my text message reach the recipient?
  phrasing_ops: 3
  slug: sendlane-sms-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Suppression API from Sendlane — 3 operation(s) for suppression.
  name: Sendlane Suppression API
  phrasing_intents:
  - id: delete-domain-suppression-suppressionId
    intent: Remove a domain from the suppression list
    question: How do I stop suppressing a whole domain?
  - id: get-domain-suppression-suppressionId
    intent: List domains on the suppression list
    question: Which domains are currently suppressed?
  - id: post-domain-suppression
    intent: Suppress a whole domain
    question: How do I suppress all emails from a domain?
  - id: get-suppression
    intent: List emails on the suppression list
    question: Which individual emails are suppressed?
  - id: post-suppression
    intent: Suppress a single email address
    question: How do I stop a single email address from receiving my emails?
  phrasing_ops: 5
  slug: sendlane-suppression-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Tags API from Sendlane — 3 operation(s) for tags.
  name: Sendlane Tags API
  phrasing_intents:
  - id: get-tags
    intent: List contact tags
    question: What tags have I created for my contacts?
  - id: post-tags
    intent: Create a contact tag
    question: How do I create a new tag for segmenting contacts?
  - id: get-tags-tagId
    intent: Get a contact tag
    question: How do I look up one tag by its ID?
  - id: patch-tags-tagId
    intent: Rename or update a contact tag
    question: How do I rename an existing tag?
  - id: delete-tags-tagId
    intent: Delete a contact tag
    question: How do I remove a tag I no longer use?
  - id: get-tags-tagId-contacts
    intent: List contacts in a tag
    question: Which contacts belong to a particular tag?
  phrasing_ops: 6
  slug: sendlane-tags-api
artifact_total: 28
asyncapis:
- description: ''
  name: Sendlane Webhooks
  slug: sendlane-webhooks
collections:
- collection_type: open
  name: Api Reference
  slug: open-sendlane
common:
- group: other
  href: https://artifacts.apis.io/sendlane/capabilities/sendlane-capability-edges.yml
  title: Sendlane Business Capability Map
  type: CapabilityMap
  url: capabilities/sendlane-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/sendlane/overlays/sendlane-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sendlane-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/sendlane/authentication/sendlane-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendlane-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sendlane/security/sendlane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendlane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sendlane.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sendlane.stoplight.io/docs/api-documentation/c53add3c8b16f-overview
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/sendlane
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sendlane/
- group: company
  title: ''
  type: Blog
  url: https://www.sendlane.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sendlane.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sendlane.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/sendlane
- group: commercial
  href: https://artifacts.apis.io/sendlane/plans/sendlane-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendlane-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sendlane/rate-limits/sendlane-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sendlane-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sendlane/finops/sendlane-finops.yml
  title: ''
  type: FinOps
  url: finops/sendlane-finops.yml
- group: design
  href: https://artifacts.apis.io/sendlane/conventions/sendlane-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendlane-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendlane/errors/sendlane-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendlane-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendlane/data-model/sendlane-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendlane-data-model.yml
- group: design
  href: https://artifacts.apis.io/sendlane/lifecycle/sendlane-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sendlane-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sendlane/conformance/sendlane-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendlane-conformance.yml
- group: design
  href: https://artifacts.apis.io/sendlane/asyncapi/sendlane-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sendlane-webhooks.yml
- group: start
  href: https://artifacts.apis.io/sendlane/sandbox/sendlane-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sendlane-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sendlane/components/sendlane-components.yml
  title: ''
  type: Components
  url: components/sendlane-components.yml
- group: operate
  href: https://artifacts.apis.io/sendlane/changelog/sendlane-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sendlane-changelog.yml
- group: build
  href: https://artifacts.apis.io/sendlane/packages/sendlane-packages.yml
  title: ''
  type: Packages
  url: packages/sendlane-packages.yml
- group: agent
  href: https://artifacts.apis.io/sendlane/mcp/sendlane-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sendlane-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sendlane/llms/sendlane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendlane-llms.txt
- group: agent
  href: https://artifacts.apis.io/sendlane/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sendlane/json-ld/sendlane-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/sendlane-context.jsonld
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sendlane.stoplight.io/docs/api-documentation/c53add3c8b16f-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sendlane.com/articles/3807111349-sendlane-custom-integration-setup-api-v2
- group: operate
  title: ''
  type: Support
  url: https://www.sendlane.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.sendlane.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sendlane
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/sendlane/sendlane-s-public-workspace
- group: start
  title: ''
  type: SignUp
  url: https://auth.sendlane.com/register
- group: start
  title: ''
  type: Login
  url: https://auth.sendlane.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sendlane.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sendlane.com/privacy
- group: commercial
  href: https://artifacts.apis.io/sendlane/terms/sendlane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sendlane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sendlane/privacy/sendlane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sendlane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sendlane/eligibility/sendlane-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sendlane-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sendlane/ai-preferences/sendlane-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sendlane-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sendlane/data-license/sendlane-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sendlane-data-license.yml
created: '2026-06-13'
description: Email and SMS marketing platform built for e-commerce brands, unifying email, SMS, reviews and forms in one account. The Sendlane v2 REST API manages contacts, lists, segments, tags, custom fields, sender profiles, suppression lists and email and SMS consent, returns campaign and SMS performance and revenue reporting, and ingests e-commerce behaviour events such as product views, cart abandonment and orders placed to drive automations and revenue attribution.
finops:
- has_sources: true
  method: derived
  name: Sendlane Finops
  primary_unit: sms credit
  service_category: ''
  slug: sendlane-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sendlane.png
jsonld:
- class_count: 4
  name: Sendlane Context
  property_count: 14
  slug: sendlane-context
layout: provider
modified: '2026-08-13'
name: Sendlane
nav: Providers
network: true
overview: 'Sendlane publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Automations API, Campaigns API, Contacts API, and 11 more. Tagged areas include Email Marketing, SMS Marketing, E-Commerce, Marketing Automation, and Contacts.


  The Sendlane catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sendlane''s developer surface includes authentication, documentation, engineering blog, pricing, sandbox, changelog, getting-started guide, and 37 more developer resources.'
plans:
- name: Sendlane Plans Pricing
  plan_count: 9
  slug: sendlane-plans-pricing
- name: Sendlane Price Estimates
  plan_count: 0
  slug: sendlane-price-estimates
random_paper: 2
rate_limits:
- limit_count: 1
  name: Sendlane Rate Limits
  slug: sendlane-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Sendlane API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 6
  slug: sendlane-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.24
  coverage:
    artifact_dirs: 41
    catalog_earned: 72.5
    catalog_earned_first_party: 20.0
    catalog_gap: 42.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 61.1
    developer_ergonomics: 69.2
    discoverability: 66.1
    operational_transparency: 59.5
  previous_composite: 62.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sendlane/sendlane-2026-06-20T193659.png
security:
- kind: authentication
  name: Sendlane Authentication
  slug: sendlane-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Sendlane Domain Security
  slug: sendlane-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: sendlane-manage-consent-and-suppression
  slug: sendlane-manage-consent-and-suppression
  url: https://artifacts.apis.io/sendlane/skills/sendlane-manage-consent-and-suppression.md
- name: sendlane-onboard-contacts
  slug: sendlane-onboard-contacts
  url: https://artifacts.apis.io/sendlane/skills/sendlane-onboard-contacts.md
- name: sendlane-pull-campaign-performance
  slug: sendlane-pull-campaign-performance
  url: https://artifacts.apis.io/sendlane/skills/sendlane-pull-campaign-performance.md
- name: sendlane-track-ecommerce-events
  slug: sendlane-track-ecommerce-events
  url: https://artifacts.apis.io/sendlane/skills/sendlane-track-ecommerce-events.md
slug: sendlane
tags:
- Email Marketing
- SMS Marketing
- E-Commerce
- Marketing Automation
- Contacts
- Campaigns
- Segmentation
- Consent Management
- Suppression
- Event Tracking
- Revenue Attribution
website: https://www.sendlane.com/
---
