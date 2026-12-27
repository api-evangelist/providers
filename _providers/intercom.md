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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Intercom Agentic Access
  operation_count: 18
  slug: intercom-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.intercom.io
  baseurl_source: declared
  description: Workspace teammates and admin information.
  name: Intercom Admins API
  phrasing_intents:
  - id: getMe
    intent: Identify the admin behind a token
    question: Which admin user does my access token belong to?
  - id: listAdmins
    intent: List all admins in the workspace
    question: Who are the other admins in our workspace?
  phrasing_ops: 2
  slug: intercom-admins-api
- baseURL: https://api.intercom.io
  baseurl_source: declared
  description: Manage Help Center articles.
  name: Intercom Articles API
  phrasing_intents:
  - id: listArticles
    intent: List help center articles
    question: What articles are published in my help center?
  - id: createArticle
    intent: Create a help center article
    question: How do I add a new article to the knowledge base?
  phrasing_ops: 2
  slug: intercom-articles-api
- baseURL: https://api.intercom.io
  baseurl_source: declared
  description: Manage company records associated with contacts.
  name: Intercom Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies
    question: Which companies are in my Intercom account?
  - id: createOrUpdateCompany
    intent: Create or update a company
    question: How do I add a company to Intercom by its company_id?
  phrasing_ops: 2
  slug: intercom-companies-api
- baseURL: https://api.intercom.io
  baseurl_source: declared
  description: Manage users and leads in your Intercom workspace.
  name: Intercom Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: Who are all the users and leads in my workspace?
  - id: createContact
    intent: Create a contact
    question: How do I add a new user or lead to Intercom?
  - id: getContact
    intent: Retrieve a contact
    question: What details are stored for one contact?
  phrasing_ops: 3
  slug: intercom-contacts-api
- baseURL: https://api.intercom.io
  baseurl_source: declared
  description: Manage conversations between contacts and admins.
  name: Intercom Conversations API
  phrasing_intents:
  - id: listConversations
    intent: List conversations
    question: What conversations are open with my customers?
  - id: createConversation
    intent: Start a new user-initiated conversation
    question: How do I start a new conversation with a user?
  - id: getConversation
    intent: Retrieve a conversation
    question: What is in a specific conversation?
  phrasing_ops: 3
  slug: intercom-conversations-api
- baseURL: https://api.intercom.io
  baseurl_source: declared
  description: Submit and retrieve user activity events.
  name: Intercom Data Events API
  phrasing_intents:
  - id: submitEvent
    intent: Track a custom data event
    question: How do I track a custom event like a purchase or login?
  - id: listEvents
    intent: List data events
    question: What data events have been recorded for a user?
  phrasing_ops: 2
  slug: intercom-data-events-api
- baseURL: https://api.intercom.io
  baseurl_source: declared
  description: Send outbound messages from Intercom to contacts.
  name: Intercom Messages API
  phrasing_intents:
  - id: createMessage
    intent: Send an outbound message to a contact
    question: How do I send a message to a customer through Intercom?
  phrasing_ops: 1
  slug: intercom-messages-api
- baseURL: https://api.intercom.io
  baseurl_source: declared
  description: Manage news items in the Help Desk.
  name: Intercom News API
  phrasing_intents:
  - id: listNewsItems
    intent: List news items
    question: What news items have been published?
  - id: createNewsItem
    intent: Create a news item
    question: How do I publish a company announcement?
  phrasing_ops: 2
  slug: intercom-news-api
- baseURL: https://api.intercom.io
  baseurl_source: declared
  description: Access user and company segments.
  name: Intercom Segments API
  phrasing_intents:
  - id: listSegments
    intent: List customer segments
    question: Which customer segments are set up in Intercom?
  phrasing_ops: 1
  slug: intercom-segments-api
artifact_total: 57
asyncapis:
- description: AsyncAPI description of Intercom's outbound webhook surface. Intercom delivers workspace events to a single subscriber URL configured per app under the Developer Hub > Webhooks settings. Each delivery
  name: Intercom Webhooks
  slug: intercom-webhooks-asyncapi
collections:
- collection_type: open
  name: Intercom Admins API
  slug: open-intercom-admins-api
- collection_type: open
  name: Intercom Admins Articles API
  slug: open-intercom-articles-api
- collection_type: open
  name: Intercom Admins Companies API
  slug: open-intercom-companies-api
- collection_type: open
  name: Intercom Admins Contacts API
  slug: open-intercom-contacts-api
- collection_type: open
  name: Intercom Admins Conversations API
  slug: open-intercom-conversations-api
- collection_type: open
  name: Intercom Admins Data Events API
  slug: open-intercom-data-events-api
- collection_type: open
  name: Intercom Admins Messages API
  slug: open-intercom-messages-api
- collection_type: open
  name: Intercom Admins News API
  slug: open-intercom-news-api
- collection_type: open
  name: Intercom Admins Segments API
  slug: open-intercom-segments-api
- collection_type: open
  name: Intercom API
  slug: open-intercom
common:
- group: commercial
  href: https://artifacts.apis.io/intercom/finops/intercom-finops.yml
  title: ''
  type: FinOps
  url: finops/intercom-finops.yml
- group: other
  href: https://artifacts.apis.io/intercom/vendor-facets/intercom-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/intercom-vendor-facets.yml
- group: operate
  href: https://artifacts.apis.io/intercom/rate-limits/intercom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intercom-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.intercom.com/pricing
- group: commercial
  href: https://artifacts.apis.io/intercom/plans/intercom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intercom-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/intercom/capabilities/intercom-capability-edges.yml
  title: Intercom Business Capability Map
  type: CapabilityMap
  url: capabilities/intercom-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/intercom/agentic-access/intercom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/intercom-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/intercom/security/intercom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intercom-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intercom/security/intercom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intercom-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/intercom/authentication/intercom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intercom-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intercom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/intercom
- group: start
  title: ''
  type: Portal
  url: https://developers.intercom.com/
- group: company
  title: ''
  type: Website
  url: https://www.intercom.com/
- group: company
  title: ''
  type: Blog
  url: https://www.intercom.com/blog/feed/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.intercom.com/docs/
- group: operate
  title: ''
  type: Support
  url: https://www.intercom.com/help/
- group: start
  title: ''
  type: Signup
  url: https://app.intercom.com/a/signup/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.intercom.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/intercom/2x-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/intercom/intercom-plugin
created: '2024-07-02'
description: Intercom is an AI-powered customer service platform that enables businesses to build seamless customized experiences through its Help Desk and Messenger. The Intercom API allows developers to integrate with the Intercom platform using RESTful APIs and SDKs.
features:
- Essential at $29/seat/mo with Fin Customer Agent and Messenger
- Advanced at $85/seat/mo with workflows automation and 20 free Lite seats
- Expert at $132/seat/mo with SSO, HIPAA, SLAs, multibrand
- Fin AI Agent standalone at $0.99 per resolved outcome
- Pro AI add-on at $99/mo (CX Score, Topics, Custom Scorecards)
- Copilot AI add-on at $29/agent/mo
- Proactive Support Plus add-on at $99/mo
- REST API at ~166 req/10s (1000/min) standard, 33/10s search, 16/10s bulk
- Conversations, Contacts, Companies, Tickets, Articles APIs
- Webhooks for real-time event delivery
- Outbound messaging via Posts, Surveys, Tours
- SMS and WhatsApp campaigns (usage-based)
- Phone Plus voice support (usage-based)
- Knowledge base and AI-powered help center
- OAuth 2.0 and personal access tokens
- Apps Framework for marketplace and embedded apps
finops:
- has_sources: true
  method: derived
  name: Intercom Finops
  primary_unit: seat
  service_category: ''
  slug: intercom-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/intercom.png
json_schemas:
- name: Admin
  property_count: 6
  slug: intercom-admin
- name: Article
  property_count: 9
  slug: intercom-article
- name: Company
  property_count: 8
  slug: intercom-company
- name: CompanyList
  property_count: 2
  slug: intercom-companylist
- name: Contact
  property_count: 9
  slug: intercom-contact
- name: ContactList
  property_count: 3
  slug: intercom-contactlist
- name: Conversation
  property_count: 8
  slug: intercom-conversation
- name: ConversationList
  property_count: 3
  slug: intercom-conversationlist
- name: Segment
  property_count: 6
  slug: intercom-segment
json_structures:
- name: Intercom Structure
  property_count: 0
  slug: intercom-structure
layout: provider
mcp_servers:
- description: Remote MCP server at developers.intercom.com over HTTP.
  name: Intercom MCP Server
  slug: intercom
modified: '2026-05-30'
name: Intercom
nav: Providers
network: true
overview: 'Intercom publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Admins API, Articles API, Companies API, and 6 more. Tagged areas include Artificial Intelligence, Customer Service, Messaging, Conversational AI, and Help Desk.


  The Intercom catalog on APIs.io includes 1 event-driven AsyncAPI specification and 2 Spectral governance rulesets.


  Intercom''s developer surface includes pricing, authentication, developer portal, engineering blog, documentation, support, signup flow, and 14 more developer resources.'
plans:
- name: Intercom Plans Pricing
  plan_count: 8
  slug: intercom-plans-pricing
- name: Intercom Price Estimates
  plan_count: 0
  slug: intercom-price-estimates
random_paper: 25
rate_limits:
- limit_count: 5
  name: Intercom Rate Limits
  slug: intercom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Intercom — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: intercom-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Intercom — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: intercom-jsonschema-spectral-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 17.9
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.88
  coverage:
    artifact_dirs: 32
    catalog_earned: 70.5
    catalog_earned_first_party: 24.0
    catalog_gap: 44.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 19.7
    contract_quality: 56.2
    developer_ergonomics: 43.5
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/intercom/intercom-2026-06-20T183440.png
security:
- kind: authentication
  name: Intercom Authentication
  slug: intercom-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Intercom Domain Security
  slug: intercom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Intercom Vulnerability Disclosure
  slug: intercom-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: intercom
tags:
- Artificial Intelligence
- Customer Service
- Messaging
- Conversational AI
- Help Desk
- Chatbots
website: https://www.intercom.com/
---
