---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Kard Agentic Access
  operation_count: 59
  slug: kard-agentic-access
  summary_line: 59 operations · 33 acting
api_count: 2
apis:
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The attributions API from Kard — 1 operation(s) for attributions.
  name: Kard Attributions API
  phrasing_intents:
  - id: create-attribution-events
    intent: Send rewards attribution events
    question: How do I send the attribution events from enrolled users to Kard?
  phrasing_ops: 1
  slug: kard-attributions-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The Files API from Kard — 2 operation(s) for files.
  name: Kard Files API
  phrasing_intents:
  - id: get-metadata
    intent: List files for an issuer
    question: Which files has an issuer received?
  - id: list
    intent: Get download links for eligibility or reconciliation files
    question: Where do I find download URLs for my users' eligibility files?
  phrasing_ops: 2
  slug: kard-files-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The notifications > Notifications API from Kard — 2 operation(s) for notifications > notifications.
  name: Kard notifications > Notifications API
  phrasing_intents:
  - id: list
    intent: List previously dispatched notifications
    question: Which notifications has Kard dispatched to my issuer?
  - id: replay
    intent: Re-deliver a dispatched notification
    question: How do I resend a notification that failed to deliver?
  phrasing_ops: 2
  slug: kard-notifications-notifications-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The notifications > Subscriptions API from Kard — 2 operation(s) for notifications > subscriptions.
  name: Kard notifications > Subscriptions API
  phrasing_intents:
  - id: get
    intent: List an issuer's notification subscriptions
    question: Which notification events is my issuer subscribed to?
  - id: create
    intent: Subscribe an issuer to notification events
    question: How do I get my issuer notified when certain events happen?
  - id: update
    intent: Update an issuer's notification subscription
    question: Can I change the endpoint or events of an existing subscription?
  phrasing_ops: 3
  slug: kard-notifications-subscriptions-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The Organizations API from Kard — 1 operation(s) for organizations.
  name: Kard Organizations API
  phrasing_intents:
  - id: get
    intent: Get the authenticated issuer's organization
    question: What are the details of the organization I'm authenticated as?
  phrasing_ops: 1
  slug: kard-organizations-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The Organizations > Children API from Kard — 2 operation(s) for organizations > children.
  name: Kard Organizations > Children API
  phrasing_intents:
  - id: list
    intent: List child organizations
    question: Which child organizations belong to my issuer?
  - id: create
    intent: Create a child organization
    question: How do I create a child organization by cloning my issuer?
  - id: get
    intent: Get a child organization
    question: What details are stored for one child organization?
  - id: update
    intent: Rename a child organization
    question: Can I change the name of a child organization?
  - id: delete
    intent: Delete a child organization
    question: How do I delete a child organization?
  phrasing_ops: 5
  slug: kard-organizations-children-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The Organizations > ContentStrategies API from Kard — 2 operation(s) for organizations > contentstrategies.
  name: Kard Organizations > ContentStrategies API
  phrasing_intents:
  - id: create
    intent: Create a content strategy
    question: How do I add a new content strategy to my organization?
  - id: list
    intent: List content strategies
    question: Which content strategies does my organization have?
  - id: get
    intent: Get a content strategy
    question: What are the details of one content strategy?
  - id: update
    intent: Replace a content strategy
    question: How do I overwrite a content strategy's fields?
  - id: delete
    intent: Delete a content strategy
    question: How do I delete a content strategy?
  phrasing_ops: 5
  slug: kard-organizations-contentstrategies-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The Organizations > Placements API from Kard — 2 operation(s) for organizations > placements.
  name: Kard Organizations > Placements API
  phrasing_intents:
  - id: create
    intent: Create a placement
    question: How do I create a standard placement with a name and slot count?
  - id: list
    intent: List an organization's placements
    question: Which placements does my organization have?
  - id: get
    intent: Get a placement
    question: What type and slots does a specific placement have?
  - id: update
    intent: Replace a placement
    question: How do I change the type of an existing placement?
  - id: delete
    intent: Delete a placement
    question: How do I remove a placement from my organization?
  phrasing_ops: 5
  slug: kard-organizations-placements-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The Ping API from Kard — 1 operation(s) for ping.
  name: Kard Ping API
  phrasing_intents:
  - id: ping
    intent: Check service connectivity
    question: Is the service up and reachable?
  phrasing_ops: 1
  slug: kard-ping-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The rewards API from Kard — 9 operation(s) for rewards.
  name: Kard Rewards API
  phrasing_intents:
  - id: get-merchants-by-user
    intent: List national merchants a user is eligible for
    question: Which national merchants does a particular user have eligible offers at?
  - id: get-merchant-by-id
    intent: Get a national merchant's details
    question: What are the details of one national merchant?
  - id: get-merchants
    intent: List all national and local merchants (legacy)
    question: Is there a legacy endpoint that returns every national and local merchant regardless of eligibility?
  - id: get-offers-by-user
    intent: List national offers a user is eligible for
    question: Which national offers is a specific user eligible for?
  - id: get-offers
    intent: List all national and local offers (legacy)
    question: Is there a legacy endpoint that returns every national and local offer regardless of eligibility?
  - id: get-locations-by-user
    intent: List offer-eligible merchant locations for a user
    question: Which store locations does a user have eligible in-store rewards offers at?
  - id: get-location-by-id
    intent: Get a store location's details
    question: What are the details of one store location?
  - id: get-locations-by-merchant-id
    intent: List all locations for a merchant
    question: Which store locations are associated with a given merchant?
  phrasing_ops: 9
  slug: kard-rewards-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The transactions API from Kard — 7 operation(s) for transactions.
  name: Kard Transactions API
  phrasing_intents:
  - id: create
    intent: Submit incoming transactions for a rewards program
    question: How do I send my enrolled users' transactions into Kard for matching?
  - id: create-bulk-transactions-upload-url
    intent: Get presigned URLs for bulk transaction uploads
    question: How do I upload a large file of transaction history to Kard?
  - id: create-audits
    intent: Request a transaction audit
    question: How do I open a system audit on a missing cashback claim?
  - id: get-earned-rewards
    intent: Get a user's earned rewards transactions
    question: How much cashback has a user earned in the last year?
  - id: create-incoming-transaction
    intent: Submit an incoming transaction
    question: How do I send an incoming transaction into Kard for matching?
  - id: create-audit
    intent: Request an audit of a transaction
    question: How do I report a transaction with the wrong cashback amount?
  - id: get-audit-by-id
    intent: Check a transaction audit's status
    question: Has my transaction audit been resolved yet?
  phrasing_ops: 7
  slug: kard-transactions-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The users API from Kard — 5 operation(s) for users.
  name: Kard Users API
  phrasing_intents:
  - id: create
    intent: Enroll a user into the rewards program (v2)
    question: How do I enroll a new user into my rewards program through the v2 API?
  - id: update
    intent: Update a user's rewards profile (v2)
    question: Can I change an existing user's details in the v2 API?
  - id: delete
    intent: Delete a user from the rewards program (v2)
    question: How do I remove a user from the rewards program through the v2 API?
  - id: get
    intent: Get a user's rewards profile (v2)
    question: Can I look up a user's profile by their ID in the v2 API?
  - id: create-user
    intent: Enroll a user into the rewards program (legacy)
    question: How do I enroll a new user into the rewards program through the legacy endpoint?
  - id: create-user-card
    intent: Add a card to an enrolled user
    question: How do I give a rewards card to a user who is already enrolled?
  - id: update-user
    intent: Update a linked cardholder's details
    question: How do I change a cardholder's phone number when they move?
  - id: delete-user-by-id
    intent: Delete a user from the rewards program (legacy)
    question: How do I remove a user from the rewards program through the legacy endpoint?
  phrasing_ops: 8
  slug: kard-users-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The users > attributions API from Kard — 4 operation(s) for users > attributions.
  name: Kard users > attributions API
  phrasing_intents:
  - id: create
    intent: Send attribution events for a user
    question: How do I record a user's attribution events for an offer?
  - id: activate
    intent: Record a user activating an offer
    question: How do I record that a user clicked on an offer?
  - id: boost
    intent: Record a user boosting an offer
    question: How do I record that a user boosted an offer?
  - id: activate-placement-slot
    intent: Activate a batch-activation placement slot
    question: How do I record a user activating a batch-activation slot?
  phrasing_ops: 4
  slug: kard-users-attributions-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The users > Rewards API from Kard — 2 operation(s) for users > rewards.
  name: Kard users > Rewards API
  phrasing_intents:
  - id: offers
    intent: List national offers a user is eligible for
    question: Which national brand offers is a user eligible for?
  - id: locations
    intent: List locations with offers for a user
    question: Where can a user redeem offers in-store?
  phrasing_ops: 2
  slug: kard-users-rewards-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The users > uploads API from Kard — 3 operation(s) for users > uploads.
  name: Kard users > uploads API
  phrasing_intents:
  - id: create
    intent: Create a historical transaction upload
    question: How do I start a bulk upload of a user's historical transactions?
  - id: create-part
    intent: Add parts to a transaction upload
    question: How do I add historical transactions to an upload I already started?
  - id: update
    intent: Complete or update a transaction upload
    question: How do I mark a transaction upload as complete?
  phrasing_ops: 3
  slug: kard-users-uploads-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The users > WebView API from Kard — 1 operation(s) for users > webview.
  name: Kard users > WebView API
  phrasing_intents:
  - id: get-web-view-token
    intent: Get a WebView token for a user
    question: How do I get a web view token for a user?
  phrasing_ops: 1
  slug: kard-users-webview-api
- baseURL: https://rewards-api.getkard.com
  baseurl_source: declared
  description: The API Reference API from Kard — 0 operation(s) for api reference.
  name: Kard API Reference API
  slug: kard-api-reference-api
artifact_total: 45
asyncapis:
- description: ''
  name: Kard Notifications Webhooks
  slug: kard-notifications-webhooks
collections:
- collection_type: open
  name: API Reference attributions API
  slug: open-kard-attributions-api
- collection_type: open
  name: API Reference attributions Files API
  slug: open-kard-files-api
- collection_type: open
  name: API Reference attributions notifications > Notifications API
  slug: open-kard-notifications-notifications-api
- collection_type: open
  name: API Reference attributions notifications > Subscriptions API
  slug: open-kard-notifications-subscriptions-api
- collection_type: open
  name: API Reference attributions Organizations API
  slug: open-kard-organizations-api
- collection_type: open
  name: API Reference attributions Organizations > Children API
  slug: open-kard-organizations-children-api
- collection_type: open
  name: API Reference attributions Organizations > ContentStrategies API
  slug: open-kard-organizations-contentstrategies-api
- collection_type: open
  name: API Reference attributions Organizations > Placements API
  slug: open-kard-organizations-placements-api
- collection_type: open
  name: API Reference attributions Ping API
  slug: open-kard-ping-api
- collection_type: open
  name: API Reference attributions rewards API
  slug: open-kard-rewards-api
- collection_type: open
  name: API Reference attributions transactions API
  slug: open-kard-transactions-api
- collection_type: open
  name: API Reference attributions users API
  slug: open-kard-users-api
- collection_type: open
  name: API Reference attributions users > attributions API
  slug: open-kard-users-attributions-api
- collection_type: open
  name: API Reference attributions users > Rewards API
  slug: open-kard-users-rewards-api
- collection_type: open
  name: API Reference attributions users > uploads API
  slug: open-kard-users-uploads-api
- collection_type: open
  name: API Reference attributions users > WebView API
  slug: open-kard-users-webview-api
common:
- group: other
  href: https://artifacts.apis.io/kard/capabilities/kard-capability-edges.yml
  title: Kard Business Capability Map
  type: CapabilityMap
  url: capabilities/kard-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/kard/overlays/kard-api-reference-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kard-api-reference-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://getkard.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.getkard.com/home
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getkard.com/home
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getkard.com/api/transactions/create
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getkard.com/api/integration-guides/getting-started
- group: start
  title: ''
  type: Quickstart
  url: https://www.getkard.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/kard/authentication/kard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kard-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kard/scopes/kard-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kard-scopes.yml
- group: build
  href: https://artifacts.apis.io/kard/packages/kard-packages.yml
  title: ''
  type: SDKs
  url: packages/kard-packages.yml
- group: build
  href: https://artifacts.apis.io/kard/packages/kard-packages.yml
  title: ''
  type: Packages
  url: packages/kard-packages.yml
- group: agent
  href: https://artifacts.apis.io/kard/mcp/kard-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kard-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kard/llms/kard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kard-llms.txt
- group: agent
  href: https://artifacts.apis.io/kard/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kard/well-known/kard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kard-well-known.yml
- group: other
  href: https://artifacts.apis.io/kard/well-known/kard-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/kard-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/kard/well-known/kard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kard-security.txt
- group: design
  href: https://artifacts.apis.io/kard/components/kard-components.yml
  title: ''
  type: Components
  url: components/kard-components.yml
- group: design
  href: https://artifacts.apis.io/kard/asyncapi/kard-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kard-notifications-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kard/errors/kard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kard/conventions/kard-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kard-conventions.yml
- group: design
  href: https://artifacts.apis.io/kard/conformance/kard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kard-conformance.yml
- group: design
  href: https://artifacts.apis.io/kard/lifecycle/kard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kard-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getkard.com/
- group: operate
  href: https://artifacts.apis.io/kard/lifecycle/kard-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kard-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/kard/security/kard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kard-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kard/security/kard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kard-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://getkard.com/security
- group: agent
  href: https://artifacts.apis.io/kard/agentic-access/kard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kard-agentic-access.yml
- group: build
  title: ''
  type: Postman
  url: https://github.com/kard-financial/kard-postman
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kard-financial
- group: company
  title: ''
  type: Blog
  url: https://www.getkard.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.getkard.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.getkard.com/demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getkard.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/kard/privacy/kard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kard-privacy-policy.yml
created: '2026-07-17'
description: Kard is an independent commerce media network and card-linked-offers (CLO) rewards platform. Its Rewards API lets fintechs, banks, and card issuers enroll cardholders, submit transactions for closed-loop offer matching, surface personalized offers and redemption locations, run attributions and placements, and receive earned-reward webhook notifications — powering embedded loyalty and cashback programs without building the matching infrastructure. Marketers use the same network to reach 47M+ cardholders with performance-based, transaction-driven offers.
image: https://cdn.prod.website-files.com/6501e86bc5fd522771731f1e/6900e3183a88a4d43e5f8952_Preview-image.png
layout: provider
mcp_servers:
- description: Official hosted MCP server exposing the Kard API documentation to AI clients (Claude Code, Cursor, etc.). Documentation-scoped MCP server (docs + spec navigation).
  name: Kard MCP Server
  slug: kard
modified: '2026-07-19'
name: Kard
nav: Providers
network: true
overview: 'Kard publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Attributions API, Files API, notifications > Notifications API, and 14 more. Tagged areas include Company, Rewards, Card-Linked Offers, Loyalty, and Fintech.


  The Kard catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kard''s developer surface includes documentation, API reference, getting-started guide, quickstart, authentication, engineering blog, support, and 30 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Kard API Rules
  rule_count: 53
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 8
  slug: kard-rules
scopes:
- name: Kard Scopes
  scope_count: 13
  slug: kard-scopes
  summary_line: 13 scopes · clientCredentials
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.08
      facet: regulatory
      mean: 19.5
      score: 33.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.14
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 58.8
    developer_ergonomics: 69.2
    discoverability: 71.7
    operational_transparency: 47.6
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 11.8
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kard/kard-2026-07-25T223510.png
security:
- kind: authentication
  name: Kard Authentication
  slug: kard-authentication
  summary_line: oauth2/http-bearer · 2 schemes
- kind: domain-security
  name: Kard Domain Security
  slug: kard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kard Vulnerability Disclosure
  slug: kard-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Embed the Kard WebView
  slug: kard-embed-webview
  url: https://artifacts.apis.io/kard/skills/kard-embed-webview.md
- name: Enroll a user and fetch their live offers
  slug: kard-enroll-user-and-fetch-offers
  url: https://artifacts.apis.io/kard/skills/kard-enroll-user-and-fetch-offers.md
- name: Submit transactions for reward matching
  slug: kard-submit-transactions
  url: https://artifacts.apis.io/kard/skills/kard-submit-transactions.md
- name: Subscribe to reward notifications
  slug: kard-subscribe-webhooks
  url: https://artifacts.apis.io/kard/skills/kard-subscribe-webhooks.md
slug: kard
tags:
- Company
- Rewards
- Card-Linked Offers
- Loyalty
- Fintech
- Commerce Media
- Advertising
- Transaction
- Cashback
- Webhook
- Loyalty & Incentives
website: https://getkard.com/
---
