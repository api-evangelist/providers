---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: eusend-dev Agentic Access
  operation_count: 67
  slug: eusend-dev-agentic-access
  summary_line: 67 operations · 41 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.eusend.dev
  baseurl_source: declared
  description: Mint and revoke credentials, including send-only and domain-scoped keys.
  name: eusend-dev API keys API
  phrasing_intents:
  - id: createApiKey
    intent: Create an API key
    question: How do I get a new API key to send email?
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys have I created?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I revoke an API key that leaked?
  phrasing_ops: 3
  slug: eusend-dev-api-keys-api
- baseURL: https://api.eusend.dev
  baseurl_source: declared
  description: Named contact lists a broadcast can be sent to.
  name: eusend-dev Audiences API
  phrasing_intents:
  - id: createAudience
    intent: Create a contact audience
    question: How do I create a named list of contacts to send to?
  - id: listAudiences
    intent: List contact audiences
    question: Which contact lists have I created?
  - id: getAudience
    intent: Get an audience
    question: How many contacts are in one audience?
  - id: updateAudience
    intent: Rename an audience
    question: Can I rename an audience without touching its contacts?
  - id: deleteAudience
    intent: Delete an audience and its contacts
    question: How do I delete an audience and all its contacts?
  phrasing_ops: 5
  slug: eusend-dev-audiences-api
- baseURL: https://api.eusend.dev
  baseurl_source: declared
  description: One message sent to a whole audience.
  name: eusend-dev Broadcasts API
  phrasing_intents:
  - id: createBroadcast
    intent: Create a draft email broadcast
    question: How do I draft a newsletter to an audience without sending it?
  - id: listBroadcasts
    intent: List email broadcasts
    question: Which email broadcasts have I sent?
  - id: getBroadcast
    intent: Get an email broadcast
    question: What status and recipient counts does a broadcast have?
  - id: updateBroadcast
    intent: Edit or schedule a broadcast
    question: How do I change the subject of a broadcast I already drafted?
  - id: deleteBroadcast
    intent: Delete a draft or cancelled broadcast
    question: Can I delete a broadcast I never sent?
  - id: sendBroadcast
    intent: Send, schedule or resume a broadcast
    question: How do I send a broadcast to its audience now?
  - id: testBroadcast
    intent: Send a test copy of a broadcast
    question: How do I preview a broadcast by sending it to myself?
  - id: cancelBroadcast
    intent: Cancel a scheduled or in-flight broadcast
    question: How do I stop a broadcast that is already in flight?
  phrasing_ops: 8
  slug: eusend-dev-broadcasts-api
- baseURL: https://api.eusend.dev
  baseurl_source: declared
  description: The custom fields contacts carry, and the fallbacks they render with.
  name: eusend-dev Contact properties API
  phrasing_intents:
  - id: createContactProperty
    intent: Declare a contact property
    question: How do I add a custom property to contacts?
  - id: listContactProperties
    intent: List contact properties
    question: Which custom properties are defined on my contacts?
  - id: getContactProperty
    intent: Get a contact property definition
    question: What type and fallback does a contact property have?
  - id: updateContactProperty
    intent: Change a contact property's fallback
    question: Can I change the fallback value of an existing contact property?
  - id: deleteContactProperty
    intent: Delete a contact property
    question: How do I remove a contact property from every contact?
  phrasing_ops: 5
  slug: eusend-dev-contact-properties-api
- baseURL: https://api.eusend.dev
  baseurl_source: declared
  description: The people in an audience, and their subscription state.
  name: eusend-dev Contacts API
  phrasing_intents:
  - id: createContact
    intent: Add or update a contact
    question: How do I add a new subscriber to an audience?
  - id: listContacts
    intent: List contacts in an audience
    question: Which contacts are in one of my audiences?
  - id: batchCreateContacts
    intent: Import many contacts into an audience
    question: Can I import a list of subscribers into an audience in one request?
  - id: batchDeleteContacts
    intent: Remove contacts from an audience
    question: How do I remove several contacts from an audience at once?
  - id: getContact
    intent: Get one contact
    question: What are the details of a single contact in an audience?
  - id: updateContact
    intent: Update a contact's name or subscription
    question: How do I change a contact's name or unsubscribe them?
  - id: deleteContact
    intent: Remove a contact from an audience
    question: How do I remove a contact from an audience without unsubscribing them?
  phrasing_ops: 7
  slug: eusend-dev-contacts-api
- baseURL: https://api.eusend.dev
  baseurl_source: declared
  description: Register sending domains and verify their DKIM, SPF and DMARC records.
  name: eusend-dev Domains API
  phrasing_intents:
  - id: createDomain
    intent: Register a sending domain
    question: How do I start sending email from a new domain?
  - id: listDomains
    intent: List sending domains
    question: Which domains have I registered for sending email?
  - id: getDomain
    intent: Get a sending domain's details
    question: What DKIM public key and DNS records does a domain have?
  - id: deleteDomain
    intent: Delete a sending domain
    question: How do I stop sending from a domain and rotate its DKIM key?
  - id: getDomainConnect
    intent: Check Domain Connect support for a domain
    question: Can my DNS provider write the eusend records for a domain automatically?
  - id: verifyDomain
    intent: Re-check a domain's DNS records now
    question: How do I force a domain's DNS verification to run right away?
  phrasing_ops: 6
  slug: eusend-dev-domains-api
- baseURL: https://api.eusend.dev
  baseurl_source: declared
  description: Send, schedule, inspect and cancel individual messages.
  name: eusend-dev Emails API
  phrasing_intents:
  - id: sendEmail
    intent: Send one email
    question: How do I send a password reset email to a user?
  - id: listEmails
    intent: List sent emails
    question: Which emails have I sent recently?
  - id: sendEmailBatch
    intent: Send up to 100 emails at once
    question: Can I send a batch of emails in one request?
  - id: getEmail
    intent: Get one sent email
    question: What was the delivery history of a specific email?
  - id: rescheduleEmail
    intent: Reschedule a scheduled email
    question: Can I move a scheduled email to a later time?
  - id: cancelEmail
    intent: Cancel a scheduled email
    question: How do I stop an email that hasn't been sent yet?
  phrasing_ops: 6
  slug: eusend-dev-emails-api
- baseURL: https://api.eusend.dev
  baseurl_source: declared
  description: Addresses this organization will not send to.
  name: eusend-dev Suppressions API
  phrasing_intents:
  - id: listSuppressions
    intent: List addresses on the suppression list
    question: Which email addresses is my organization suppressing?
  - id: createSuppression
    intent: Suppress an email address
    question: How do I stop sending to a customer's email address?
  - id: importSuppressions
    intent: Import a batch of suppressed addresses
    question: How do I carry over my suppression list from another provider?
  - id: exportSuppressions
    intent: Download the suppression list as CSV
    question: Can I download the suppression list as a CSV file?
  - id: deleteSuppression
    intent: Unsuppress an email address
    question: How do I start sending to an address I suppressed?
  phrasing_ops: 5
  slug: eusend-dev-suppressions-api
- baseURL: https://api.eusend.dev
  baseurl_source: declared
  conformant_ops: 2
  description: Unauthenticated liveness and readiness checks.
  name: eusend-dev System API
  phrasing_intents:
  - id: getHealth
    intent: Check that the API process is up
    question: Is the eusend API process currently serving?
  - id: getReadiness
    intent: Check that the API and its dependencies are ready
    question: Are Postgres and Valkey reachable before I send email?
  phrasing_ops: 2
  slug: eusend-dev-system-api
- baseURL: https://api.eusend.dev
  baseurl_source: declared
  description: Stored HTML bodies with variable placeholders.
  name: eusend-dev Templates API
  phrasing_intents:
  - id: createTemplate
    intent: Create an email template
    question: How do I save an HTML email body with placeholders?
  - id: listTemplates
    intent: List email templates
    question: Which email templates have I stored?
  - id: getTemplate
    intent: Get an email template
    question: What subject and HTML does a stored template have?
  - id: updateTemplate
    intent: Update an email template
    question: Can I change just the subject of an existing template?
  - id: deleteTemplate
    intent: Delete an email template
    question: Can I delete a template I no longer send from?
  - id: previewTemplate
    intent: Preview a template with variables
    question: How do I see how a template renders with sample variables?
  phrasing_ops: 6
  slug: eusend-dev-templates-api
- baseURL: https://api.eusend.dev
  baseurl_source: declared
  description: Kinds of email a contact can subscribe to and leave independently, so an unsubscribe can be a preference change.
  name: eusend-dev Topics API
  phrasing_intents:
  - id: createTopic
    intent: Create an email topic
    question: How do I create a new email topic that contacts can subscribe to?
  - id: listTopics
    intent: List email topics and opt-in counts
    question: Which email topics have I defined and how many contacts are subscribed to each?
  - id: getTopic
    intent: Get an email topic
    question: What is the default subscription and visibility of one topic?
  - id: updateTopic
    intent: Update a topic's name, description or visibility
    question: Can I rename an existing email topic?
  - id: deleteTopic
    intent: Delete an email topic
    question: How do I delete an email topic I no longer send?
  - id: setTopicSubscription
    intent: Subscribe a contact to a topic
    question: How do I make a contact receive a topic's emails?
  - id: clearTopicSubscription
    intent: Forget a contact's topic preference
    question: How do I remove a contact's explicit choice on a topic?
  phrasing_ops: 7
  slug: eusend-dev-topics-api
- baseURL: https://api.eusend.dev
  baseurl_source: declared
  description: HTTP callbacks for delivery, bounce, complaint, open and click events.
  name: eusend-dev Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Create a webhook
    question: How do I receive email events at my own HTTPS endpoint?
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are receiving eusend events?
  - id: getWebhook
    intent: Get a webhook and its recent deliveries
    question: Did my webhook endpoint receive recent events?
  - id: updateWebhook
    intent: Update a webhook's URL or events
    question: Can I point an existing webhook at a new endpoint?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop eusend from sending events to a webhook?
  - id: getWebhookSecret
    intent: Reveal a webhook's signing secret
    question: Where do I find the secret used to verify webhook deliveries?
  - id: rotateWebhookSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate a webhook's signing secret?
  phrasing_ops: 7
  slug: eusend-dev-webhooks-api
artifact_total: 65
common:
- group: other
  href: https://artifacts.apis.io/eusend-dev/capabilities/eusend-dev-capability-edges.yml
  title: eusend-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/eusend-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eusend-dev/agentic-access/eusend-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eusend-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/eusend-dev/plans/eusend-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eusend-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eusend-dev/rules/eusend-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/eusend-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/eusend-dev/json-ld/eusend-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eusend-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/eusend-dev/vocabulary/eusend-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eusend-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eusend-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eusend-dev/data-model/eusend-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eusend-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/eusend-dev/errors/eusend-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eusend-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eusend-dev/conformance/eusend-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eusend-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eusend-dev/mcp/eusend-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eusend-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eusend-dev/well-known/eusend-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eusend-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/eusend-dev/hosts/eusend-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eusend-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/eusend-dev/vendors/eusend-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eusend-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/eusend-dev/packages/eusend-dev-packages.yml
  title: ''
  type: Packages
  url: packages/eusend-dev-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://eusend.dev/features/webhooks
- group: auth
  title: ''
  type: Security
  url: https://eusend.dev/legal/security
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@eusend_dev/sdk
- group: start
  title: ''
  type: Login
  url: https://eusend.dev/login
- group: start
  title: ''
  type: GettingStarted
  url: https://eusend.dev/docs/dashboard/domain-setup
- group: auth
  href: https://artifacts.apis.io/eusend-dev/security/eusend-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eusend-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eusend.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://eusend.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://eusend.dev/blog
- group: operate
  title: ''
  type: Changelog
  url: https://eusend.dev/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://eusend.dev/pricing
- group: operate
  title: ''
  type: Support
  url: https://eusend.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eusend.dev/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eusend.dev/legal/terms
- group: docs
  title: ''
  type: APIReference
  url: https://eusend.dev/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eusend-dev
- group: commercial
  href: https://artifacts.apis.io/eusend-dev/terms/eusend-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eusend-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eusend-dev/privacy/eusend-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eusend-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eusend-dev/eligibility/eusend-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eusend-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eusend-dev/ai-preferences/eusend-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eusend-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eusend-dev/data-license/eusend-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eusend-dev-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eusend-dev/eusend-skill
created: '2026-10-30'
description: eusend is an EU‑native transactional and marketing email API. It processes, stores, and delivers email entirely within the European Union, offering GDPR‑friendly alternatives to Resend, SendGrid, and Postmark. The service provides robust features like DKIM signing, SPF alignment, detailed delivery events, and a developer‑focused dashboard, all hosted on EU data centres.
finops:
- has_sources: true
  method: derived
  name: eusend-dev Finops
  primary_unit: ''
  service_category: ''
  slug: eusend-dev-finops
  template: true
image: https://eusend.dev/opengraph-image.jpg
json_schemas:
- name: ApiKey
  property_count: 9
  slug: eusend-dev-api-key
- name: AudienceListItem
  property_count: 4
  slug: eusend-dev-audience-list-item
- name: Audience
  property_count: 5
  slug: eusend-dev-audience
- name: BatchContactsRequest
  property_count: 1
  slug: eusend-dev-batch-contacts-request
- name: Broadcast
  property_count: 23
  slug: eusend-dev-broadcast
- name: ClearTopicSubscriptionResponse
  property_count: 3
  slug: eusend-dev-clear-topic-subscription-response
- name: ContactProperty
  property_count: 6
  slug: eusend-dev-contact-property
- name: CreateApiKeyRequest
  property_count: 4
  slug: eusend-dev-create-api-key-request
- name: CreateApiKeyResponse
  property_count: 9
  slug: eusend-dev-create-api-key-response
- name: CreateAudienceRequest
  property_count: 1
  slug: eusend-dev-create-audience-request
- name: CreateContactPropertyRequest
  property_count: 3
  slug: eusend-dev-create-contact-property-request
- name: CreateSuppressionRequest
  property_count: 2
  slug: eusend-dev-create-suppression-request
- name: CreateTemplateRequest
  property_count: 4
  slug: eusend-dev-create-template-request
- name: CreateTopicRequest
  property_count: 4
  slug: eusend-dev-create-topic-request
- name: CreateWebhookRequest
  property_count: 2
  slug: eusend-dev-create-webhook-request
- name: CreateWebhookResponse
  property_count: 5
  slug: eusend-dev-create-webhook-response
- name: DeleteContactPropertyResponse
  property_count: 2
  slug: eusend-dev-delete-contact-property-response
- name: DeleteTopicResponse
  property_count: 2
  slug: eusend-dev-delete-topic-response
- name: DeletedCountResponse
  property_count: 1
  slug: eusend-dev-deleted-count-response
- name: Domain
  property_count: 11
  slug: eusend-dev-domain
- name: Email
  property_count: 16
  slug: eusend-dev-email
- name: EmptyResponse
  property_count: 0
  slug: eusend-dev-empty-response
- name: HealthResponse
  property_count: 2
  slug: eusend-dev-health-response
- name: ImportSuppressionsRequest
  property_count: 1
  slug: eusend-dev-import-suppressions-request
- name: ImportSuppressionsResponse
  property_count: 3
  slug: eusend-dev-import-suppressions-response
- name: ListAudiencesResponse
  property_count: 1
  slug: eusend-dev-list-audiences-response
- name: ListContactPropertiesResponse
  property_count: 1
  slug: eusend-dev-list-contact-properties-response
- name: ListSuppressionsResponse
  property_count: 2
  slug: eusend-dev-list-suppressions-response
- name: ListTemplatesResponse
  property_count: 1
  slug: eusend-dev-list-templates-response
- name: ListWebhooksResponse
  property_count: 1
  slug: eusend-dev-list-webhooks-response
- name: MessageResponse
  property_count: 1
  slug: eusend-dev-message-response
- name: ReadyResponse
  property_count: 3
  slug: eusend-dev-ready-response
- name: SendEmailRequest
  property_count: 16
  slug: eusend-dev-send-email-request
- name: Suppression
  property_count: 4
  slug: eusend-dev-suppression
- name: Template
  property_count: 8
  slug: eusend-dev-template
- name: Topic
  property_count: 8
  slug: eusend-dev-topic
- name: TopicSubscriptionResponse
  property_count: 3
  slug: eusend-dev-topic-subscription-response
- name: UpdateBroadcastRequest
  property_count: 13
  slug: eusend-dev-update-broadcast-request
- name: UpdateContactPropertyRequest
  property_count: 1
  slug: eusend-dev-update-contact-property-request
- name: UpdateTemplateRequest
  property_count: 4
  slug: eusend-dev-update-template-request
- name: UpdateTopicRequest
  property_count: 3
  slug: eusend-dev-update-topic-request
- name: UpdateWebhookRequest
  property_count: 2
  slug: eusend-dev-update-webhook-request
- name: Webhook
  property_count: 4
  slug: eusend-dev-webhook
- name: WebhookWithDeliveries
  property_count: 5
  slug: eusend-dev-webhook-with-deliveries
jsonld:
- class_count: 75
  name: Eusend Dev Context
  property_count: 125
  slug: eusend-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.eusend.dev.
  name: eusend-dev MCP Server
  slug: eusend-dev-mcp-yml
modified: '2026-10-30'
name: eusend-dev
nav: Providers
network: true
overview: 'eusend-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including API keys API, Audiences API, Broadcasts API, and 9 more. Tagged areas include Email, Transactional, Marketing, EU, and GDPR.


  The eusend-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  eusend-dev''s developer surface includes getting-started guide, documentation, engineering blog, changelog, pricing, support, API reference, and 30 more developer resources.'
plans:
- name: eusend-dev Plans Pricing
  plan_count: 9
  slug: eusend-dev-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: eusend-dev API Rules
  rule_count: 19
  severity_counts:
    error: 13
    hint: 0
    info: 3
    warn: 3
  slug: eusend-dev-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.49
  coverage:
    artifact_dirs: 41
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 48.1
    discoverability: 68.3
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/eusend-dev/eusend-dev-2026-11-03T131844.png
security:
- kind: authentication
  name: eusend-dev Authentication
  slug: eusend-dev-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: eusend-dev Domain Security
  slug: eusend-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: send-email
  slug: eusend-dev-send-email
  url: https://artifacts.apis.io/eusend-dev/skills/eusend-dev-send-email.md
slug: eusend-dev
tags:
- Email
- Transactional
- Marketing
- EU
- GDPR
website: https://eusend.dev/
---
