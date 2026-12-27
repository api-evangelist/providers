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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Gorgias Agentic Access
  operation_count: 49
  slug: gorgias-agentic-access
  summary_line: 49 operations · 26 acting
api_count: 1
apis:
- description: Outbound webhook surface delivered through Gorgias HTTP Integrations. When configured triggers fire on a Gorgias account, Gorgias sends an HTTP request to the URL set on the TicketHttpIntegration, wit
  name: Gorgias Webhooks
  slug: webhooks
- baseURL: https://{subdomain}.gorgias.com/api
  baseurl_source: declared
  description: The Account API from Gorgias — 2 operation(s) for account.
  name: Gorgias Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account details
    question: Which account is my API key signed in to?
  - id: getAccountSettings
    intent: Get account settings
    question: What are my account settings?
  - id: updateAccountSettings
    intent: Update account settings
    question: How do I change my account settings?
  phrasing_ops: 3
  slug: gorgias-account-api
- baseURL: https://{subdomain}.gorgias.com/api
  baseurl_source: declared
  description: The Customers API from Gorgias — 2 operation(s) for customers.
  name: Gorgias Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: Which customers have been added to my account?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to Gorgias?
  - id: getCustomer
    intent: Retrieve a customer
    question: What are the details of a particular customer?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's email or name?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer from my account?
  phrasing_ops: 5
  slug: gorgias-customers-api
- baseURL: https://{subdomain}.gorgias.com/api
  baseurl_source: declared
  description: The Integrations API from Gorgias — 2 operation(s) for integrations.
  name: Gorgias Integrations API
  phrasing_intents:
  - id: listIntegrations
    intent: List integrations
    question: Which integrations are connected to my account?
  - id: createIntegration
    intent: Connect an integration
    question: How do I connect a new app integration?
  - id: getIntegration
    intent: Get an integration
    question: What settings does a specific integration have?
  - id: updateIntegration
    intent: Update an integration
    question: How do I change an existing integration's settings?
  - id: deleteIntegration
    intent: Disconnect an integration
    question: How do I disconnect an app integration?
  phrasing_ops: 5
  slug: gorgias-integrations-api
- baseURL: https://{subdomain}.gorgias.com/api
  baseurl_source: declared
  description: The Macros API from Gorgias — 2 operation(s) for macros.
  name: Gorgias Macros API
  phrasing_intents:
  - id: listMacros
    intent: List saved macros
    question: Which saved macros are available for my agents to use?
  - id: createMacro
    intent: Create a saved macro
    question: How do I save a reusable reply as a macro?
  - id: getMacro
    intent: Get a saved macro
    question: What actions does one specific macro contain?
  - id: updateMacro
    intent: Update a saved macro
    question: How do I change the actions in an existing macro?
  - id: deleteMacro
    intent: Delete a saved macro
    question: How do I remove a macro I no longer use?
  phrasing_ops: 5
  slug: gorgias-macros-api
- baseURL: https://{subdomain}.gorgias.com/api
  baseurl_source: declared
  description: The Messages API from Gorgias — 1 operation(s) for messages.
  name: Gorgias Messages API
  phrasing_intents:
  - id: listTicketMessages
    intent: List messages on a ticket
    question: What messages have been exchanged on a support ticket?
  - id: createTicketMessage
    intent: Add a message to a ticket
    question: How do I reply to a customer on a ticket?
  phrasing_ops: 2
  slug: gorgias-messages-api
- baseURL: https://{subdomain}.gorgias.com/api
  baseurl_source: declared
  description: The Rules API from Gorgias — 2 operation(s) for rules.
  name: Gorgias Rules API
  phrasing_intents:
  - id: listRules
    intent: List automation rules
    question: Which automation rules are set up in my account?
  - id: createRule
    intent: Create an automation rule
    question: How do I create a new automation rule?
  - id: getRule
    intent: Get an automation rule
    question: What conditions and actions does a specific rule have?
  - id: updateRule
    intent: Update an automation rule
    question: How do I change the conditions of an existing rule?
  - id: deleteRule
    intent: Delete an automation rule
    question: Can I delete an automation rule I no longer use?
  phrasing_ops: 5
  slug: gorgias-rules-api
- baseURL: https://{subdomain}.gorgias.com/api
  baseurl_source: declared
  description: The Surveys API from Gorgias — 1 operation(s) for surveys.
  name: Gorgias Surveys API
  phrasing_intents:
  - id: listSatisfactionSurveys
    intent: List satisfaction surveys
    question: Which satisfaction surveys have I created?
  - id: createSatisfactionSurvey
    intent: Create a satisfaction survey
    question: How do I add a new satisfaction survey?
  phrasing_ops: 2
  slug: gorgias-surveys-api
- baseURL: https://{subdomain}.gorgias.com/api
  baseurl_source: declared
  description: The Tags API from Gorgias — 3 operation(s) for tags.
  name: Gorgias Tags API
  phrasing_intents:
  - id: addTicketTags
    intent: Add tags to a ticket
    question: How do I tag a support ticket with a label?
  - id: listTags
    intent: List all ticket tags
    question: What tags are available for tagging tickets?
  - id: createTag
    intent: Create a ticket tag
    question: How do I create a new tag for labeling tickets?
  - id: getTag
    intent: Get a ticket tag
    question: What decoration is set on a particular tag?
  - id: updateTag
    intent: Update a ticket tag
    question: How do I change the name or color of an existing tag?
  - id: deleteTag
    intent: Delete a ticket tag
    question: How do I remove a tag we no longer use?
  phrasing_ops: 6
  slug: gorgias-tags-api
- baseURL: https://{subdomain}.gorgias.com/api
  baseurl_source: declared
  description: The Teams API from Gorgias — 1 operation(s) for teams.
  name: Gorgias Teams API
  phrasing_intents:
  - id: listTeams
    intent: List support teams
    question: Which support teams exist in my account?
  - id: createTeam
    intent: Create a support team
    question: How do I add a new support team?
  phrasing_ops: 2
  slug: gorgias-teams-api
- baseURL: https://{subdomain}.gorgias.com/api
  baseurl_source: declared
  description: The Tickets API from Gorgias — 2 operation(s) for tickets.
  name: Gorgias Tickets API
  phrasing_intents:
  - id: listTickets
    intent: List support tickets
    question: Which support tickets are open right now?
  - id: createTicket
    intent: Create a support ticket
    question: How do I open a new support ticket from my app?
  - id: getTicket
    intent: Retrieve a support ticket
    question: What is the status of a specific ticket?
  - id: updateTicket
    intent: Update a support ticket
    question: How do I change the status of an existing ticket?
  - id: deleteTicket
    intent: Delete a support ticket
    question: Can I delete a ticket I opened by mistake?
  phrasing_ops: 5
  slug: gorgias-tickets-api
- baseURL: https://{subdomain}.gorgias.com/api
  baseurl_source: declared
  description: The Users API from Gorgias — 2 operation(s) for users.
  name: Gorgias Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in the account
    question: Who are the users in my account?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to the account?
  - id: getUser
    intent: Get a user
    question: How do I look up one user by ID?
  phrasing_ops: 3
  slug: gorgias-users-api
- baseURL: https://{subdomain}.gorgias.com/api
  baseurl_source: declared
  description: The Views API from Gorgias — 2 operation(s) for views.
  name: Gorgias Views API
  phrasing_intents:
  - id: listViews
    intent: List saved views
    question: What saved views exist in my account?
  - id: createView
    intent: Create a saved view
    question: How do I save a search as a view?
  - id: searchViewItems
    intent: Search items in a saved view
    question: How do I see the items in a saved view?
  phrasing_ops: 3
  slug: gorgias-views-api
- baseURL: https://{subdomain}.gorgias.com/api
  baseurl_source: declared
  description: The Widgets API from Gorgias — 2 operation(s) for widgets.
  name: Gorgias Widgets API
  phrasing_intents:
  - id: listWidgets
    intent: List chat widgets
    question: Which chat widgets are set up on my account?
  - id: createWidget
    intent: Create a chat widget
    question: How do I add a new chat widget?
  - id: getWidget
    intent: Get a chat widget
    question: What are the settings of one chat widget?
  phrasing_ops: 3
  slug: gorgias-widgets-api
artifact_total: 35
asyncapis:
- description: Best-effort AsyncAPI 2.6 description of the Gorgias webhook surface, delivered through Gorgias HTTP Integrations. When the configured triggers fire inside a Gorgias account, Gorgias performs an HTTP r
  name: Gorgias Webhooks (HTTP Integrations)
  slug: gorgias-asyncapi
collections:
- collection_type: open
  name: Gorgias REST Account API
  slug: open-gorgias-account-api
- collection_type: open
  name: Gorgias REST Account Customers API
  slug: open-gorgias-customers-api
- collection_type: open
  name: Gorgias REST Account Integrations API
  slug: open-gorgias-integrations-api
- collection_type: open
  name: Gorgias REST Account Macros API
  slug: open-gorgias-macros-api
- collection_type: open
  name: Gorgias REST Account Messages API
  slug: open-gorgias-messages-api
- collection_type: open
  name: Gorgias REST Account Rules API
  slug: open-gorgias-rules-api
- collection_type: open
  name: Gorgias REST Account Surveys API
  slug: open-gorgias-surveys-api
- collection_type: open
  name: Gorgias REST Account Tags API
  slug: open-gorgias-tags-api
- collection_type: open
  name: Gorgias REST Account Teams API
  slug: open-gorgias-teams-api
- collection_type: open
  name: Gorgias REST Account Tickets API
  slug: open-gorgias-tickets-api
- collection_type: open
  name: Gorgias REST Account Users API
  slug: open-gorgias-users-api
- collection_type: open
  name: Gorgias REST Account Views API
  slug: open-gorgias-views-api
- collection_type: open
  name: Gorgias REST Account Widgets API
  slug: open-gorgias-widgets-api
- collection_type: open
  name: Gorgias REST API
  slug: open-gorgias
common:
- group: other
  href: https://artifacts.apis.io/gorgias/capabilities/gorgias-capability-edges.yml
  title: Gorgias Business Capability Map
  type: CapabilityMap
  url: capabilities/gorgias-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/gorgias/vendor-facets/gorgias-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/gorgias-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/gorgias/agentic-access/gorgias-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gorgias-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gorgias/security/gorgias-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gorgias-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gorgias/security/gorgias-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gorgias-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gorgias/authentication/gorgias-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gorgias-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gorgias/scopes/gorgias-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gorgias-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gorgias.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gorgias
- group: company
  title: ''
  type: Website
  url: https://www.gorgias.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.gorgias.com
- group: operate
  title: ''
  type: Help Center
  url: https://docs.gorgias.com/en-US
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gorgias.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.gorgias.com/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gorgias.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.gorgias.com/changelog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gorgiasio
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.gorgias.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gorgias/mcp-cookbook
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gorgias/carta
created: '2026-05-11'
description: Gorgias is a customer support and helpdesk platform purpose-built for ecommerce brands, with deep native integrations into Shopify, BigCommerce, Magento, and other commerce stacks to unify email, chat, social, SMS, and voice conversations alongside order data. The platform automates repetitive support tasks with AI agents and macros, surfaces revenue attribution for support interactions, and powers self-service flows on storefronts. The Gorgias REST API provides full CRUD access to tickets, customers, macros, integrations, and widgets using HTTP Basic authentication or OAuth2 for public apps.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gorgias.png
layout: provider
modified: '2026-05-30'
name: Gorgias
nav: Providers
network: true
overview: 'Gorgias publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Webhooks, Account API, Customers API, and 11 more. Tagged areas include Customer Service, Help Desk, E-Commerce, Shopify, and Ticketing.


  The Gorgias catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Gorgias'' developer surface includes authentication, engineering blog, documentation, pricing, signup flow, changelog, and 14 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Gorgias — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: gorgias-asyncapi-spectral-rules
scopes:
- name: Gorgias Scopes
  scope_count: 6
  slug: gorgias-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.43
  coverage:
    artifact_dirs: 21
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 11.4
    contract_quality: 54.6
    developer_ergonomics: 45.8
    discoverability: 64.3
    operational_transparency: 42.9
  previous_composite: 41.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gorgias/gorgias-2026-06-20T182307.png
security:
- kind: authentication
  name: Gorgias Authentication
  slug: gorgias-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Gorgias Domain Security
  slug: gorgias-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gorgias Vulnerability Disclosure
  slug: gorgias-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gorgias
tags:
- Customer Service
- Help Desk
- E-Commerce
- Shopify
- Ticketing
- Conversations
website: https://www.gorgias.com
---
