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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 0
  name: Switch Labs Agentic Access
  operation_count: 107
  slug: switchlabs-agentic-access
  summary_line: 107 operations · 62 acting
api_count: 1
apis:
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Analytics API from Switch Labs — 1 operation(s) for analytics.
  name: Switch Labs Analytics API
  phrasing_intents:
  - id: getAnalytics
    intent: Get analytics for a date range
    question: What analytics are available for a given date range?
  phrasing_ops: 1
  slug: switchlabs-analytics-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Articles API from Switch Labs — 2 operation(s) for articles.
  name: Switch Labs Articles API
  phrasing_intents:
  - id: getArticles
    intent: List knowledge base articles
    question: Which articles are published in my knowledge base?
  - id: postArticles
    intent: Create a knowledge base article
    question: How do I add a new article to the knowledge base?
  - id: getArticlesById
    intent: Get a knowledge base article
    question: How do I read one article by its ID?
  - id: patchArticlesById
    intent: Update a knowledge base article
    question: How do I edit an existing article?
  - id: deleteArticlesById
    intent: Delete a knowledge base article
    question: How do I remove an article from the knowledge base?
  phrasing_ops: 5
  slug: switchlabs-articles-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Attachments API from Switch Labs — 2 operation(s) for attachments.
  name: Switch Labs Attachments API
  phrasing_intents:
  - id: getAttachments
    intent: List attachments (deprecated)
    question: Can I list attachments through the API?
  - id: postAttachments
    intent: Create attachment metadata (deprecated)
    question: Can I create attachment metadata through the API?
  - id: getAttachmentsById
    intent: Get an attachment (deprecated)
    question: Can I fetch one attachment by ID?
  - id: deleteAttachmentsById
    intent: Delete an attachment (deprecated)
    question: Can I delete an attachment through the API?
  phrasing_ops: 4
  slug: switchlabs-attachments-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Automations API from Switch Labs — 2 operation(s) for automations.
  name: Switch Labs Automations API
  phrasing_intents:
  - id: getAutomations
    intent: List automations
    question: Which automations are set up in my Relay account?
  - id: postAutomations
    intent: Create an automation
    question: How do I create a new automation?
  - id: getAutomationsById
    intent: Get an automation
    question: What steps does a specific automation contain?
  - id: patchAutomationsById
    intent: Update an automation
    question: How do I change the steps of an existing automation?
  - id: deleteAutomationsById
    intent: Delete an automation
    question: How do I delete an automation?
  phrasing_ops: 5
  slug: switchlabs-automations-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Business Hours API from Switch Labs — 1 operation(s) for business hours.
  name: Switch Labs Business Hours API
  phrasing_intents:
  - id: getBusinessHours
    intent: Get business hours
    question: What are my business hours?
  - id: patchBusinessHours
    intent: Update business hours
    question: How do I change my business hours?
  phrasing_ops: 2
  slug: switchlabs-business-hours-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Campaigns API from Switch Labs — 7 operation(s) for campaigns.
  name: Switch Labs Campaigns API
  phrasing_intents:
  - id: getCampaigns
    intent: List email campaigns
    question: Which email campaigns are in progress or scheduled?
  - id: postCampaigns
    intent: Create an email campaign
    question: How do I create a new email campaign?
  - id: getCampaignsById
    intent: Get an email campaign
    question: What are the details of one email campaign?
  - id: patchCampaignsById
    intent: Update a draft or scheduled campaign
    question: Can I edit a campaign that is still a draft or scheduled?
  - id: deleteCampaignsById
    intent: Delete a draft campaign
    question: Can I delete a campaign draft before it's sent?
  - id: postCampaignsByIdSchedule
    intent: Schedule a campaign
    question: How do I schedule an email campaign for a future date?
  - id: postCampaignsByIdSend
    intent: Send a campaign now
    question: Can I send an email campaign immediately instead of scheduling it?
  - id: postCampaignsByIdCancel
    intent: Cancel a campaign
    question: Can I cancel a campaign before it goes out?
  phrasing_ops: 10
  slug: switchlabs-campaigns-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Collections API from Switch Labs — 2 operation(s) for collections.
  name: Switch Labs Collections API
  phrasing_intents:
  - id: getCollections
    intent: List saved search collections
    question: Which saved collections exist in my Relay account?
  - id: postCollections
    intent: Create a saved collection
    question: How do I save a search as a collection?
  - id: getCollectionsById
    intent: Get a saved collection
    question: What are the details of one saved collection?
  - id: patchCollectionsById
    intent: Update a saved collection
    question: Can I rename or edit a saved collection?
  - id: deleteCollectionsById
    intent: Delete a saved collection
    question: How do I remove a saved collection?
  phrasing_ops: 5
  slug: switchlabs-collections-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Conversations API from Switch Labs — 2 operation(s) for conversations.
  name: Switch Labs Conversations API
  phrasing_intents:
  - id: getConversations
    intent: List conversations
    question: How do I list all conversations in Relay?
  - id: postConversations
    intent: Create a conversation
    question: How do I create a new conversation?
  - id: getConversationsById
    intent: Get a conversation
    question: How do I look up one conversation by ID?
  phrasing_ops: 3
  slug: switchlabs-conversations-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Customers API from Switch Labs — 2 operation(s) for customers.
  name: Switch Labs Customers API
  phrasing_intents:
  - id: getCustomers
    intent: List customers
    question: How do I find a customer by email or phone number?
  - id: postCustomers
    intent: Create a customer
    question: How do I add a new customer to Relay?
  - id: getCustomersById
    intent: Get a customer
    question: How do I look up one customer by ID?
  - id: patchCustomersById
    intent: Update a customer
    question: How do I change a customer's email or phone?
  - id: deleteCustomersById
    intent: Delete a customer
    question: How do I remove a customer who left?
  phrasing_ops: 5
  slug: switchlabs-customers-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Deals API from Switch Labs — 2 operation(s) for deals.
  name: Switch Labs Deals API
  phrasing_intents:
  - id: getDeals
    intent: List deals
    question: Which deals are still in progress?
  - id: postDeals
    intent: Create a deal
    question: How do I create a new deal in Relay?
  - id: getDealsById
    intent: Get a deal
    question: What are the details of one deal?
  - id: patchDealsById
    intent: Update a deal
    question: How do I change the stage or amount of an existing deal?
  - id: deleteDealsById
    intent: Delete a deal (soft)
    question: Can I delete a deal without removing it permanently?
  phrasing_ops: 5
  slug: switchlabs-deals-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Events API from Switch Labs — 1 operation(s) for events.
  name: Switch Labs Events API
  phrasing_intents:
  - id: getEvents
    intent: List external events
    question: What external events have been relayed to Switch?
  phrasing_ops: 1
  slug: switchlabs-events-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Help Center API from Switch Labs — 1 operation(s) for help center.
  name: Switch Labs Help Center API
  phrasing_intents:
  - id: getHelpCenter
    intent: Get help center settings
    question: What are the current help center settings?
  - id: patchHelpCenter
    intent: Update help center settings
    question: How do I change the help center settings?
  phrasing_ops: 2
  slug: switchlabs-help-center-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Integrations API from Switch Labs — 2 operation(s) for integrations.
  name: Switch Labs Integrations API
  phrasing_intents:
  - id: getIntegrations
    intent: List external integrations
    question: Which external integrations are connected to my Relay account?
  - id: postIntegrations
    intent: Connect an external integration
    question: How do I connect a new external integration to Relay?
  - id: getIntegrationsById
    intent: Get an external integration
    question: What are the details of one external integration?
  - id: patchIntegrationsById
    intent: Update an external integration
    question: Can I change the settings of an existing integration?
  - id: deleteIntegrationsById
    intent: Disconnect an external integration
    question: How do I disconnect an external integration?
  phrasing_ops: 5
  slug: switchlabs-integrations-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Macros API from Switch Labs — 2 operation(s) for macros.
  name: Switch Labs Macros API
  phrasing_intents:
  - id: getMacros
    intent: List saved macros
    question: Which saved macros are available to use in my account?
  - id: postMacros
    intent: Create a saved macro
    question: How do I save a reusable message as a macro?
  - id: getMacrosById
    intent: Get a saved macro
    question: What does a particular saved macro contain?
  - id: patchMacrosById
    intent: Update a saved macro
    question: Can I edit the text of a macro I already saved?
  - id: deleteMacrosById
    intent: Delete a saved macro
    question: How do I remove a macro I no longer use?
  phrasing_ops: 5
  slug: switchlabs-macros-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Marketing Lists API from Switch Labs — 3 operation(s) for marketing lists.
  name: Switch Labs Marketing Lists API
  phrasing_intents:
  - id: getMarketingLists
    intent: List marketing lists
    question: Which email lists exist in my marketing system?
  - id: postMarketingLists
    intent: Create a marketing list
    question: How do I create a new email list for segmenting contacts?
  - id: getMarketingListsById
    intent: Get a marketing list
    question: What are the details of one marketing list?
  - id: patchMarketingListsById
    intent: Update a marketing list
    question: Can I rename or change an existing marketing list?
  - id: deleteMarketingListsById
    intent: Delete a marketing list
    question: How do I delete an email list I no longer use?
  - id: getMarketingListsByIdMembers
    intent: List members of a marketing list
    question: Who is on a particular email list?
  - id: postMarketingListsByIdMembers
    intent: Add members to a marketing list
    question: How do I add contacts to an email list?
  - id: deleteMarketingListsByIdMembers
    intent: Remove or unsubscribe members from a list
    question: How do I unsubscribe someone from an email list?
  phrasing_ops: 8
  slug: switchlabs-marketing-lists-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Notifications API from Switch Labs — 2 operation(s) for notifications.
  name: Switch Labs Notifications API
  phrasing_intents:
  - id: getNotifications
    intent: List notifications
    question: Which notifications have I not read yet?
  - id: postNotificationsByIdRead
    intent: Mark a notification read
    question: How do I mark a notification as read?
  phrasing_ops: 2
  slug: switchlabs-notifications-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Saved Views API from Switch Labs — 2 operation(s) for saved views.
  name: Switch Labs Saved Views API
  phrasing_intents:
  - id: getSavedViews
    intent: List saved views
    question: Which saved views do I have in Relay?
  - id: postSavedViews
    intent: Create a saved view
    question: How do I save a custom view of my records?
  - id: getSavedViewsById
    intent: Get a saved view
    question: How do I fetch one saved view by ID?
  - id: patchSavedViewsById
    intent: Update a saved view
    question: How do I rename or edit an existing saved view?
  - id: deleteSavedViewsById
    intent: Delete a saved view
    question: How do I delete a saved view?
  phrasing_ops: 5
  slug: switchlabs-saved-views-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Search API from Switch Labs — 1 operation(s) for search.
  name: Switch Labs Search API
  phrasing_intents:
  - id: getSearch
    intent: Search Relay CRM resources
    question: Can I search tickets, customers and articles in one query?
  phrasing_ops: 1
  slug: switchlabs-search-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Sequences API from Switch Labs — 6 operation(s) for sequences.
  name: Switch Labs Sequences API
  phrasing_intents:
  - id: getSequences
    intent: List sequences
    question: Which sequences are active in my CRM?
  - id: postSequences
    intent: Create a sequence
    question: How do I create a new sequence?
  - id: getSequencesById
    intent: Get a sequence with its steps
    question: What steps are in a particular sequence?
  - id: patchSequencesById
    intent: Update a sequence
    question: Can I rename or edit an existing sequence?
  - id: deleteSequencesById
    intent: Delete a sequence
    question: How do I delete a sequence?
  - id: postSequencesByIdEnroll
    intent: Enroll a contact in a sequence
    question: How do I enroll a contact in a sequence?
  - id: postSequencesByIdEnrollBulk
    intent: Bulk-enroll contacts in a sequence
    question: Can I enroll many contacts in a sequence at once?
  - id: getSequencesByIdEnrollments
    intent: List a sequence's enrollments
    question: Who is enrolled in a sequence?
  phrasing_ops: 10
  slug: switchlabs-sequences-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The SLA API from Switch Labs — 2 operation(s) for sla.
  name: Switch Labs SLA API
  phrasing_intents:
  - id: getSla
    intent: List SLA policies
    question: What SLA policies are configured for my account?
  - id: postSla
    intent: Create an SLA policy
    question: How do I create a new service-level agreement policy?
  - id: getSlaById
    intent: Get an SLA policy
    question: What are the details of one SLA policy?
  - id: patchSlaById
    intent: Update an SLA policy
    question: Can I change the hours or escalation steps of an existing SLA?
  - id: deleteSlaById
    intent: Delete an SLA policy
    question: How do I remove an SLA policy?
  phrasing_ops: 5
  slug: switchlabs-sla-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Tags API from Switch Labs — 2 operation(s) for tags.
  name: Switch Labs Tags API
  phrasing_intents:
  - id: getTags
    intent: List tags
    question: What tags exist in my Relay account?
  - id: postTags
    intent: Create a tag
    question: How do I create a new tag?
  - id: getTagsById
    intent: Get a tag
    question: How do I look up one tag by id?
  - id: patchTagsById
    intent: Update a tag
    question: How do I rename a tag?
  - id: deleteTagsById
    intent: Delete a tag
    question: How do I delete a tag?
  phrasing_ops: 5
  slug: switchlabs-tags-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Tickets API from Switch Labs — 2 operation(s) for tickets.
  name: Switch Labs Tickets API
  phrasing_intents:
  - id: getTickets
    intent: List support tickets
    question: How do I list support tickets in a customer's account?
  - id: postTickets
    intent: Create a ticket
    question: How do I open a support ticket programmatically?
  - id: getTicketsById
    intent: Get a support ticket
    question: How do I look up one support ticket by ID?
  - id: patchTicketsById
    intent: Update a support ticket
    question: How do I change the status or assignee of an existing ticket?
  - id: deleteTicketsById
    intent: Delete a support ticket
    question: How do I delete a support ticket?
  phrasing_ops: 5
  slug: switchlabs-tickets-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Users API from Switch Labs — 2 operation(s) for users.
  name: Switch Labs Users API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: Who are the users in my Relay account?
  - id: getUsersById
    intent: Get a user
    question: How do I look up one user by ID?
  - id: patchUsersById
    intent: Update a user's profile
    question: How do I change a user's name or avatar?
  phrasing_ops: 3
  slug: switchlabs-users-api
- baseURL: https://crm.switchlabs.dev
  baseurl_source: declared
  description: The Webhooks API from Switch Labs — 2 operation(s) for webhooks.
  name: Switch Labs Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are configured on my account?
  - id: postWebhooks
    intent: Create a webhook
    question: How do I subscribe to events with a webhook?
  - id: getWebhooksById
    intent: Get a webhook
    question: What URL and events does a specific webhook listen for?
  - id: patchWebhooksById
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhooksById
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 5
  slug: switchlabs-webhooks-api
artifact_total: 59
asyncapis:
- description: ''
  name: Switchlabs Webhooks
  slug: switchlabs-webhooks
common:
- group: other
  href: https://artifacts.apis.io/switchlabs/capabilities/switchlabs-capability-edges.yml
  title: Switch Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/switchlabs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/switchlabs/agentic-access/switchlabs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/switchlabs-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/switchlabs/rate-limits/switchlabs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/switchlabs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/switchlabs/plans/switchlabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/switchlabs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/switchlabs/rules/switchlabs-rules.yml
  title: ''
  type: Spectral
  url: rules/switchlabs-rules.yml
- group: design
  href: https://artifacts.apis.io/switchlabs/json-ld/switchlabs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/switchlabs-context.jsonld
- group: design
  href: https://artifacts.apis.io/switchlabs/vocabulary/switchlabs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/switchlabs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/switchlabs/asyncapi/switchlabs-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/switchlabs-webhooks.yml
- group: design
  href: https://artifacts.apis.io/switchlabs/data-model/switchlabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/switchlabs-data-model.yml
- group: operate
  href: https://artifacts.apis.io/switchlabs/changelog/switchlabs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/switchlabs-changelog.yml
- group: auth
  href: https://artifacts.apis.io/switchlabs/authentication/switchlabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/switchlabs-authentication.yml
- group: design
  href: https://artifacts.apis.io/switchlabs/errors/switchlabs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/switchlabs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/switchlabs/conformance/switchlabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/switchlabs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/switchlabs/llms/switchlabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/switchlabs-llms.txt
- group: other
  href: https://artifacts.apis.io/switchlabs/hosts/switchlabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/switchlabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/switchlabs/vendors/switchlabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/switchlabs-vendors.yml
- group: build
  href: https://artifacts.apis.io/switchlabs/packages/switchlabs-packages.yml
  title: ''
  type: SDKs
  url: packages/switchlabs-packages.yml
- group: build
  href: https://artifacts.apis.io/switchlabs/packages/switchlabs-packages.yml
  title: ''
  type: Packages
  url: packages/switchlabs-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verify.switchlabs.dev/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://verify.switchlabs.dev/status
- group: auth
  title: ''
  type: Security
  url: https://verify.switchlabs.dev/security
- group: start
  title: ''
  type: Sandbox
  url: https://www.switchlabs.dev/switchid/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verify.switchlabs.dev/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://verify.switchlabs.dev/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.switchlabs.dev/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://verify.switchlabs.dev/docs/api-reference/verify
- group: start
  title: ''
  type: GettingStarted
  url: https://verify.switchlabs.dev/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/switchlabs/security/switchlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/switchlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.switchlabs.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.switchlabs.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.switchlabs.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.switchlabs.dev/blog
- group: operate
  title: ''
  type: Support
  url: https://www.switchlabs.dev/about
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.switchlabs.dev/docs
- group: start
  title: ''
  type: Login
  url: https://www.switchlabs.dev/login
- group: commercial
  href: https://artifacts.apis.io/switchlabs/terms/switchlabs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/switchlabs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/switchlabs/privacy/switchlabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/switchlabs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/switchlabs/eligibility/switchlabs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/switchlabs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/switchlabs/ai-preferences/switchlabs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/switchlabs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/switchlabs/data-license/switchlabs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/switchlabs-data-license.yml
created: '2026-10-18'
description: Switch Labs provides AI‑native SaaS solutions for real‑world business operations, offering a suite of products such as fleet management, credit reporting, identity verification, and AI‑driven customer support. Their platform processes over 10 million API requests, supports 30 000+ vehicles, and delivers tools like SwitchID, VerifyAI, and BureauRelay via robust REST APIs and webhooks. The company emphasizes security, scalability, and developer-friendly documentation, aiming to simplify integration of complex services for enterprises.
finops:
- has_sources: true
  method: derived
  name: Switch Labs Finops
  primary_unit: ''
  service_category: ''
  slug: switchlabs-finops
  template: true
image: https://www.switchlabs.dev/og-image.png
json_schemas:
- name: Analytics
  property_count: 0
  slug: switchlabs-analytics
- name: Article
  property_count: 5
  slug: switchlabs-article
- name: Automation
  property_count: 4
  slug: switchlabs-automation
- name: BusinessHours
  property_count: 0
  slug: switchlabs-business-hours
- name: Campaign
  property_count: 14
  slug: switchlabs-campaign
- name: Collection
  property_count: 3
  slug: switchlabs-collection
- name: Conversation
  property_count: 5
  slug: switchlabs-conversation
- name: Customer
  property_count: 4
  slug: switchlabs-customer
- name: Deal
  property_count: 13
  slug: switchlabs-deal
- name: Event
  property_count: 3
  slug: switchlabs-event
- name: HelpCenter
  property_count: 0
  slug: switchlabs-help-center
- name: Integration
  property_count: 3
  slug: switchlabs-integration
- name: ListMembership
  property_count: 7
  slug: switchlabs-list-membership
- name: Macro
  property_count: 3
  slug: switchlabs-macro
- name: MarketingList
  property_count: 8
  slug: switchlabs-marketing-list
- name: Notification
  property_count: 3
  slug: switchlabs-notification
- name: PaginationMeta
  property_count: 3
  slug: switchlabs-pagination-meta
- name: SavedView
  property_count: 0
  slug: switchlabs-saved-view
- name: SearchResult
  property_count: 0
  slug: switchlabs-search-result
- name: SequenceEnrollment
  property_count: 9
  slug: switchlabs-sequence-enrollment
- name: Sequence
  property_count: 13
  slug: switchlabs-sequence
- name: SlaPolicy
  property_count: 3
  slug: switchlabs-sla-policy
- name: Tag
  property_count: 2
  slug: switchlabs-tag
- name: Ticket
  property_count: 6
  slug: switchlabs-ticket
- name: User
  property_count: 4
  slug: switchlabs-user
- name: Webhook
  property_count: 3
  slug: switchlabs-webhook
jsonld:
- class_count: 23
  name: Switchlabs Context
  property_count: 60
  slug: switchlabs-context
layout: provider
modified: '2026-10-18'
name: Switch Labs
nav: Providers
network: true
overview: 'Switch Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Analytics API, Articles API, Attachments API, and 21 more. Tagged areas include Company, Artificial Intelligence, Software-as-a-Service, Fleet Management, and Identity.


  The Switch Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Switch Labs'' developer surface includes changelog, authentication, sandbox, API reference, getting-started guide, documentation, pricing, and 33 more developer resources.'
plans:
- name: Switch Labs Plans Pricing
  plan_count: 7
  slug: switchlabs-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Switch Labs Rate Limits
  slug: switchlabs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Switch Labs API Rules
  rule_count: 14
  severity_counts:
    error: 8
    hint: 0
    info: 3
    warn: 3
  slug: switchlabs-rules
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.11
  coverage:
    artifact_dirs: 38
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 64.3
  previous_composite: 65.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/switchlabs/switchlabs-2026-11-03T144219.png
security:
- kind: authentication
  name: Switch Labs Authentication
  slug: switchlabs-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Switch Labs Domain Security
  slug: switchlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: switchlabs
tags:
- Company
- Artificial Intelligence
- Software-as-a-Service
- Fleet Management
- Identity
website: https://www.switchlabs.dev/
---
