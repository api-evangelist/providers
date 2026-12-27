---
access_model:
  confidence: medium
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
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Help Scout Agentic Access
  operation_count: 17
  slug: helpscout-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 17
apis:
- description: Read custom field definitions on inboxes and read / update custom field values on conversations.
  name: Help Scout Custom Fields API
  slug: helpscout-custom-fields-api
- description: Upload and download attachment data for conversation threads.
  name: Help Scout Attachments API
  slug: helpscout-attachments-api
- description: Read customer satisfaction ratings (great / okay / not good) attached to conversation threads.
  name: Help Scout Ratings API
  slug: helpscout-ratings-api
- description: Aggregated reports across company performance, conversations, happiness ratings, productivity, and user/team statistics.
  name: Help Scout Reports API
  slug: helpscout-reports-api
- description: Manage knowledge-base sites, collections, categories, articles, and search/related content for Help Scout Docs.
  name: Help Scout Docs API
  slug: helpscout-docs-api
- description: Embed Beacon (live chat, help docs, customer portal) into web and mobile applications and pre-fill or update Beacon context via the Beacon JS API.
  name: Help Scout Beacon API
  slug: helpscout-beacon-api
- description: Read and write live chat conversations and messages alongside the email Mailbox API for unified ticketing.
  name: Help Scout Chat API
  slug: helpscout-chat-api
- description: Build sidebar applications that render custom content within the Help Scout Inbox UI for partner integrations.
  name: Help Scout Apps API
  slug: helpscout-apps-api
- baseURL: https://api.helpscout.net/v2
  baseurl_source: spec
  description: The Conversations API from Help Scout — 2 operation(s) for conversations.
  name: Help Scout Conversations API
  phrasing_intents:
  - id: listConversations
    intent: List conversations
    question: Which conversations are still open in my mailbox?
  - id: createConversation
    intent: Create a conversation
    question: How do I open a new conversation for a customer?
  - id: getConversation
    intent: Get a conversation
    question: What are the details of one conversation?
  - id: updateConversation
    intent: Update a conversation
    question: Can I change the status of an existing conversation?
  - id: deleteConversation
    intent: Delete a conversation
    question: How do I delete a conversation?
  phrasing_ops: 5
  slug: helpscout-conversations-api
- baseURL: https://api.helpscout.net/v2
  baseurl_source: spec
  description: Manage customer profiles including addresses, emails, phone numbers, chat handles, social profiles, websites, and properties.
  name: Help Scout Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: Who are my customers?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer?
  - id: getCustomer
    intent: Get a customer
    question: How do I look up a customer by ID?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's name?
  phrasing_ops: 4
  slug: helpscout-customers-api
- baseURL: https://api.helpscout.net/v2
  baseurl_source: spec
  description: Read mailbox / inbox configuration including routing settings, saved replies, custom fields, and folders.
  name: Help Scout Mailboxes API
  phrasing_intents:
  - id: listMailboxes
    intent: List mailboxes
    question: Which mailboxes exist in my account?
  phrasing_ops: 1
  slug: helpscout-mailboxes-api
- baseURL: https://api.helpscout.net/v2
  baseurl_source: spec
  description: List, create, and apply tags to conversations for categorization, automation, and reporting.
  name: Help Scout Tags API
  phrasing_intents:
  - id: listTags
    intent: List mailbox tags
    question: What tags are available in my mailbox?
  phrasing_ops: 1
  slug: helpscout-tags-api
- baseURL: https://api.helpscout.net/v2
  baseurl_source: spec
  description: Manage teams that group users for routing and assignment within shared inboxes.
  name: Help Scout Teams API
  phrasing_intents:
  - id: listTeams
    intent: List mailbox teams
    question: Which teams exist in my mailbox?
  phrasing_ops: 1
  slug: helpscout-teams-api
- baseURL: https://api.helpscout.net/v2
  baseurl_source: spec
  description: Append customer replies, agent replies, internal notes, phone, chat, and forwards to an existing conversation as new threads.
  name: Help Scout Threads API
  phrasing_intents:
  - id: createThread
    intent: Add a reply to a conversation
    question: How do I reply to a customer conversation?
  phrasing_ops: 1
  slug: helpscout-threads-api
- baseURL: https://api.helpscout.net/v2
  baseurl_source: spec
  description: Retrieve Help Scout user accounts (agents) including roles, permissions, and online/offline status.
  name: Help Scout Users API
  phrasing_intents:
  - id: listUsers
    intent: List mailbox users
    question: Which users have access to our mailboxes?
  phrasing_ops: 1
  slug: helpscout-users-api
- baseURL: https://api.helpscout.net/v2
  baseurl_source: spec
  description: Subscribe to Help Scout events (convo.created, convo.assigned, convo.tag, customer.created, rating.received) for downstream automation. Webhooks include HMAC signatures for verification.
  name: Help Scout Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured on my account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I get notified when a conversation is created?
  phrasing_ops: 2
  slug: helpscout-webhooks-api
- baseURL: https://api.helpscout.net/v2
  baseurl_source: spec
  description: List automation workflows and trigger them manually against a conversation.
  name: Help Scout Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List mail workflows
    question: What workflows are set up in my mailbox?
  phrasing_ops: 1
  slug: helpscout-workflows-api
artifact_total: 65
asyncapis:
- description: 'Help Scout publishes webhook events from the Mailbox, Beacon, Docs, and organization surfaces to subscriber-configured URLs. Each delivery is an HTTP POST containing a JSON body, an X-HelpScout-Event '
  name: Help Scout Webhooks
  slug: helpscout-webhooks-asyncapi
- description: ''
  name: Helpscout Webhooks
  slug: helpscout-webhooks
collections:
- collection_type: postman
  name: Help Scout Mailbox Conversations API
  slug: postman-helpscout-conversations-api
- collection_type: postman
  name: Help Scout Mailbox Conversations Customers API
  slug: postman-helpscout-customers-api
- collection_type: postman
  name: Help Scout Mailbox Conversations Mailboxes API
  slug: postman-helpscout-mailboxes-api
- collection_type: postman
  name: Help Scout Mailbox Conversations Tags API
  slug: postman-helpscout-tags-api
- collection_type: postman
  name: Help Scout Mailbox Conversations Teams API
  slug: postman-helpscout-teams-api
- collection_type: postman
  name: Help Scout Mailbox Conversations Threads API
  slug: postman-helpscout-threads-api
- collection_type: postman
  name: Help Scout Mailbox Conversations Users API
  slug: postman-helpscout-users-api
- collection_type: postman
  name: Help Scout Mailbox Conversations Webhooks API
  slug: postman-helpscout-webhooks-api
- collection_type: postman
  name: Help Scout Mailbox Conversations Workflows API
  slug: postman-helpscout-workflows-api
- collection_type: open
  name: Help Scout Mailbox Conversations API
  slug: open-helpscout-conversations-api
- collection_type: open
  name: Help Scout Mailbox Conversations Customers API
  slug: open-helpscout-customers-api
- collection_type: open
  name: Help Scout Mailbox Conversations Mailboxes API
  slug: open-helpscout-mailboxes-api
- collection_type: open
  name: Help Scout Mailbox Conversations Tags API
  slug: open-helpscout-tags-api
- collection_type: open
  name: Help Scout Mailbox Conversations Teams API
  slug: open-helpscout-teams-api
- collection_type: open
  name: Help Scout Mailbox Conversations Threads API
  slug: open-helpscout-threads-api
- collection_type: open
  name: Help Scout Mailbox Conversations Users API
  slug: open-helpscout-users-api
- collection_type: open
  name: Help Scout Mailbox Conversations Webhooks API
  slug: open-helpscout-webhooks-api
- collection_type: open
  name: Help Scout Mailbox Conversations Workflows API
  slug: open-helpscout-workflows-api
- collection_type: open
  name: Help Scout Mailbox API
  slug: open-helpscout
common:
- group: agent
  href: https://artifacts.apis.io/helpscout/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/helpscout/asyncapi/helpscout-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/helpscout-webhooks.yml
- group: design
  href: https://artifacts.apis.io/helpscout/rules/helpscout-rules.yml
  title: ''
  type: Spectral
  url: rules/helpscout-rules.yml
- group: design
  href: https://artifacts.apis.io/helpscout/rules/helpscout-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/helpscout-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/helpscout/json-ld/helpscout-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/helpscout-context.jsonld
- group: design
  href: https://artifacts.apis.io/helpscout/vocabulary/helpscout-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/helpscout-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/helpscout/asyncapi/helpscout-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/helpscout-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/helpscout/data-model/helpscout-data-model.yml
  title: ''
  type: DataModel
  url: data-model/helpscout-data-model.yml
- group: operate
  href: https://artifacts.apis.io/helpscout/changelog/helpscout-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/helpscout-changelog.yml
- group: design
  href: https://artifacts.apis.io/helpscout/conformance/helpscout-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helpscout-conformance.yml
- group: other
  href: https://artifacts.apis.io/helpscout/overlays/helpscout-conversations-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/helpscout-conversations-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/helpscout/llms/helpscout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helpscout-llms.txt
- group: agent
  href: https://artifacts.apis.io/helpscout/well-known/helpscout-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helpscout-well-known.yml
- group: other
  href: https://artifacts.apis.io/helpscout/hosts/helpscout-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helpscout-hosts.yml
- group: build
  href: https://artifacts.apis.io/helpscout/integrations/helpscout-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/helpscout-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/helpscout/vendors/helpscout-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helpscout-vendors.yml
- group: build
  href: https://artifacts.apis.io/helpscout/packages/helpscout-packages.yml
  title: ''
  type: SDKs
  url: packages/helpscout-packages.yml
- group: build
  href: https://artifacts.apis.io/helpscout/packages/helpscout-packages.yml
  title: ''
  type: Packages
  url: packages/helpscout-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.helpscout.com/company/legal/security/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.helpscout.com/apps/getting-started/
- group: other
  href: https://artifacts.apis.io/helpscout/capabilities/helpscout-capability-edges.yml
  title: Help Scout Business Capability Map
  type: CapabilityMap
  url: capabilities/helpscout-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/helpscout/vendor-facets/helpscout-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/helpscout-vendor-facets.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/help-scout/overview
- group: agent
  href: https://artifacts.apis.io/helpscout/agentic-access/helpscout-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/helpscout-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/helpscout/security/helpscout-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/helpscout-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/helpscout/security/helpscout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helpscout-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/helpscout/authentication/helpscout-authentication.yml
  title: ''
  type: Authentication
  url: authentication/helpscout-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/help-scout
- group: company
  title: ''
  type: Website
  url: https://www.helpscout.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.helpscout.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.helpscout.com/mailbox-api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.helpscout.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.helpscout.com/
- group: company
  title: ''
  type: Blog
  url: https://www.helpscout.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.helpscout.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/helpscout
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helpscout.com/company/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.helpscout.com/company/legal/terms-of-service/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.helpscout.com/mailbox-api/overview/authentication/
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.helpscout.com/mailbox-api/overview/rate-limiting/
- group: design
  title: ''
  type: Webhooks
  url: https://developer.helpscout.com/webhooks/
- group: commercial
  href: https://artifacts.apis.io/helpscout/plans/helpscout-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helpscout-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/helpscout/rate-limits/helpscout-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/helpscout-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/helpscout/finops/helpscout-finops.yml
  title: ''
  type: FinOps
  url: finops/helpscout-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.helpscout.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/helpscout/terms/helpscout-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/helpscout-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/helpscout/privacy/helpscout-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/helpscout-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/helpscout/eligibility/helpscout-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/helpscout-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/helpscout/ai-preferences/helpscout-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/helpscout-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/helpscout/data-license/helpscout-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/helpscout-data-license.yml
created: '2026-05-08'
description: Help Scout is an email-first help desk platform with shared inboxes, live chat, knowledge bases, and a customer portal. The Help Scout APIs expose conversations, customers, inboxes, users, workflows, ratings, reports, Docs (knowledge base), Beacon (in-app messaging), and webhooks.
features:
- REST API at https://api.helpscout.net/v2 with OAuth 2 authentication
- JSON-only request/response format with HATEOAS resource links
- Free plan up to 5 users, 1 inbox, 1 Docs site
- Standard $25/user/mo, Plus $45/user/mo, Pro $75/user/mo (16% off annual)
- AI Answers add-on at $0.75 per resolution
- Additional inbox $10/month, additional Docs site $20/month
- Account-shared rate limit; write requests count double
- X-RateLimit-Limit-Minute / Remaining-Minute / Retry-After headers
- Webhooks with HMAC signatures
- PHP SDK and Laravel/Lumen adapter
finops:
- has_sources: true
  method: derived
  name: Help Scout Finops
  primary_unit: user
  service_category: ''
  slug: helpscout-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/helpscout.png
json_schemas:
- name: Conversation
  property_count: 5
  slug: helpscout-conversation
- name: Customer
  property_count: 4
  slug: helpscout-customer
- name: Thread
  property_count: 3
  slug: helpscout-thread
- name: Webhook
  property_count: 3
  slug: helpscout-webhook
jsonld:
- class_count: 4
  name: Helpscout Context
  property_count: 13
  slug: helpscout-context
layout: provider
modified: '2026-05-30'
name: Help Scout
nav: Providers
network: true
overview: 'Help Scout is listed with 17 APIs on the [APIs.io](https://apis.io/) network, including Conversations API, Customers API, Mailboxes API, and 14 more. Tagged areas include Customer Service, Help Desk, Email, Live Chat, and Knowledge Base.


  The Help Scout catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Help Scout''s developer surface includes changelog, getting-started guide, authentication, documentation, API reference, pricing, engineering blog, and 43 more developer resources.'
plans:
- name: Help Scout Plans Pricing
  plan_count: 5
  slug: helpscout-plans-pricing
- name: Help Scout Price Estimates
  plan_count: 0
  slug: helpscout-price-estimates
random_paper: 23
rate_limits:
- limit_count: 3
  name: Help Scout Rate Limits
  slug: helpscout-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Help Scout — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: helpscout-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Help Scout API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: helpscout-rules
scopes:
- name: Help Scout Scopes
  scope_count: 0
  slug: helpscout-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.45
      facet: regulatory
      mean: 15.1
      score: 38.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.38
  coverage:
    artifact_dirs: 46
    catalog_earned: 67.2
    catalog_earned_first_party: 12.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 54.1
    discoverability: 71.4
    operational_transparency: 57.1
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/helpscout/helpscout-2026-06-20T182635.png
security:
- kind: authentication
  name: Help Scout Authentication
  slug: helpscout-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Help Scout Domain Security
  slug: helpscout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Help Scout Trust Center
  slug: helpscout-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: helpscout-webhook-setup
  slug: helpscout-webhook-setup
  url: https://artifacts.apis.io/helpscout/skills/helpscout-webhook-setup.md
slug: helpscout
tags:
- Customer Service
- Help Desk
- Email
- Live Chat
- Knowledge Base
- Software-as-a-Service
website: https://www.helpscout.com/
---
