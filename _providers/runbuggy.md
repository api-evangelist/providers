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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: An OAuth-protected Model Context Protocol server RunBuggy operates on its application host. Discovered by probe — it is not referenced from the public developer documentation. tools/list returns 401 i
  name: RunBuggy Data Science MCP Server
  slug: mcp-datascience
- baseURL: https://apps.runbuggy.com/staging-v2/api
  baseurl_source: contract
  description: Companies operations.
  name: RunBuggy Companies API
  phrasing_intents:
  - id: getCompaniesThatAuthorizedCompanyUsingGET
    intent: List companies that authorized the user
    question: Which companies have authorized my account?
  - id: getCompaniesThatAuthorizedCompanyIdByUserIdUsingGET
    intent: List companies that authorized a user
    question: Which companies authorized a given user?
  phrasing_ops: 2
  slug: runbuggy-companies-api
- baseURL: https://ng-staging.runbuggy.com/staging/api
  baseurl_source: declared
  description: The Order operations.
  name: RunBuggy Orders API
  phrasing_intents:
  - id: createOrderUsingPOST
    intent: Place a vehicle transfer order
    question: How do I transfer a car from one owner to another?
  - id: findOrderPaginatedUsingGET
    intent: List vehicle transfer orders
    question: Which vehicle transfer orders have been placed?
  - id: getOrderUsingGET
    intent: Retrieve a vehicle transfer order
    question: What are the details of one transfer order?
  - id: patchOrderUsingPATCH
    intent: Update an order's notes or labels
    question: Can I add notes to an order after placing it?
  - id: cancelOrderUsingPOST
    intent: Cancel a vehicle transfer order
    question: Can I cancel a transfer order that hasn't shipped yet?
  - id: replaceOrderUsingPOST
    intent: Cancel and replace a transfer order
    question: Can I cancel an old transfer order and place a new one with the same vehicles?
  - id: getFullOrderWithIdUsingGET
    intent: Get an order with full vehicle transfers
    question: Can I see every vehicle transfer included in an order?
  - id: getPaginatedFullOrdersUsingGET
    intent: Search expanded transfer orders
    question: Which vehicle transfer orders were placed in a date range?
  phrasing_ops: 10
  slug: runbuggy-orders-api
- baseURL: https://ng-staging.runbuggy.com/staging/api
  baseurl_source: declared
  description: The Token API from RunBuggy — 1 operation(s) for token.
  name: RunBuggy Token API
  phrasing_intents:
  - id: login
    intent: Get a bearer token for the API
    question: How do I get a bearer token to call the Runbuggy API?
  phrasing_ops: 1
  slug: runbuggy-token-api
- baseURL: https://ng-staging.runbuggy.com/staging/api
  baseurl_source: declared
  description: The Vehicle Transfer Order operations.
  name: RunBuggy Vehicle Transfer Orders API
  phrasing_intents:
  - id: findVehicleTransferOrdersPaginatedUsingGET
    intent: List vehicle transfer orders
    question: Which vehicle transfer orders have been created?
  - id: getVehicleTransferOrderUsingGET
    intent: Get a vehicle transfer order
    question: What are the details of one vehicle transfer order?
  - id: updateVehicleTransferOrderUsingPATCH
    intent: Update a vehicle transfer order
    question: Can I change the directions on a vehicle transfer order?
  - id: getExpandedUsingGET
    intent: Get a transfer order with its vehicle
    question: Can I see the vehicle details along with a transfer order?
  - id: findVehicleTransferOrdersExpandedPaginatedUsingGET
    intent: List expanded vehicle transfer orders
    question: Can I page through transfer orders with vehicle details?
  - id: createGatePassUsingPOST
    intent: Create a gate pass
    question: How do I generate a gate pass for a vehicle transfer?
  - id: getGatePassesUsingGET
    intent: List gate passes on a transfer order
    question: What gate passes are attached to a transfer order?
  - id: addGatePassUsingPOST
    intent: Add a gate pass to a transfer order
    question: Can I attach a gate pass file to a transfer order?
  phrasing_ops: 9
  slug: runbuggy-vehicle-transfer-orders-api
- baseURL: https://ng-staging.runbuggy.com/staging/api
  baseurl_source: declared
  description: Webhook operations.
  name: RunBuggy Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook URL
    question: How do I receive order events by posting to my own URL?
  - id: getWebhooksPaginated
    intent: List webhooks
    question: Which webhooks are registered for my account?
  - id: testWebhook
    intent: Send a test event to a webhook
    question: Can I send a test event to a webhook I registered?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and authorization does a specific webhook use?
  - id: patchWebhook
    intent: Update a webhook URL
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 6
  slug: runbuggy-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Runbuggy Webhooks
  slug: runbuggy-webhooks
collections:
- collection_type: open
  name: Companies API
  slug: open-runbuggy-companies-api
- collection_type: open
  name: Orders API
  slug: open-runbuggy-orders-api
- collection_type: open
  name: Authentication Token API
  slug: open-runbuggy-token-api
- collection_type: open
  name: Orders Vehicle Transfer Orders API
  slug: open-runbuggy-vehicle-transfer-orders-api
- collection_type: open
  name: Orders Webhooks API
  slug: open-runbuggy-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/runbuggy/capabilities/runbuggy-capability-edges.yml
  title: RunBuggy Business Capability Map
  type: CapabilityMap
  url: capabilities/runbuggy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/runbuggy/overlays/runbuggy-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/runbuggy-authentication-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://runbuggy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.runbuggy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runbuggy.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.runbuggy.com/docs/shipping/1b7acf7f4d493-orders
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runbuggy.com/docs/shipping/e66c4d2e84e08-ship-vehicles
- group: auth
  href: https://artifacts.apis.io/runbuggy/authentication/runbuggy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runbuggy-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://support.runbuggy.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://runbuggy.com/runbuggy-blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://runbuggy.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runbuggyinc
- group: start
  title: ''
  type: SignUp
  url: https://apps.runbuggy.com/runbuggy/spa-v2/#/workflows/onboarding/SignupProcess/
- group: start
  title: ''
  type: Login
  url: https://apps.runbuggy.com/runbuggy/spa-v2/#/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runbuggy.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runbuggy.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.runbuggy.com/
- group: auth
  href: https://artifacts.apis.io/runbuggy/security/runbuggy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/runbuggy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/runbuggy/security/runbuggy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/runbuggy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/runbuggy/security/runbuggy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runbuggy-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/runbuggy/well-known/runbuggy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runbuggy-well-known.yml
- group: design
  href: https://artifacts.apis.io/runbuggy/lifecycle/runbuggy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/runbuggy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/runbuggy/changelog/runbuggy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/runbuggy-changelog.yml
- group: design
  href: https://artifacts.apis.io/runbuggy/conventions/runbuggy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runbuggy-conventions.yml
- group: design
  href: https://artifacts.apis.io/runbuggy/errors/runbuggy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runbuggy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runbuggy/conformance/runbuggy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runbuggy-conformance.yml
- group: design
  href: https://artifacts.apis.io/runbuggy/asyncapi/runbuggy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/runbuggy-webhooks.yml
- group: start
  href: https://artifacts.apis.io/runbuggy/sandbox/runbuggy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/runbuggy-sandbox.yml
- group: design
  href: https://artifacts.apis.io/runbuggy/components/runbuggy-components.yml
  title: ''
  type: Components
  url: components/runbuggy-components.yml
- group: design
  href: https://artifacts.apis.io/runbuggy/data-model/runbuggy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runbuggy-data-model.yml
- group: auth
  href: https://artifacts.apis.io/runbuggy/scopes/runbuggy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/runbuggy-scopes.yml
- group: agent
  href: https://artifacts.apis.io/runbuggy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/runbuggy/llms/runbuggy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runbuggy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/runbuggy/terms/runbuggy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/runbuggy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/runbuggy/privacy/runbuggy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/runbuggy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/runbuggy/eligibility/runbuggy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/runbuggy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/runbuggy/data-license/runbuggy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/runbuggy-data-license.yml
created: '2026-08-05'
description: RunBuggy is a Phoenix, Arizona based technology company operating an open, automotive-focused vehicle transportation marketplace and TMS that connects car shippers — dealers, auctions, OEMs, rental and fleet operators — with car haulers and transporters. Its products are the RunBuggy Marketplace (transportation-as-a-service for finding, moving and tracking a vehicle), RunBuggy HITCH (a cloud transportation management system that connects to an existing dealer or auction management system and transporter network), RunBuggy One (personal vehicle shipping) and RunBot (a generative-AI assistant applied to order resolution and delivery-exception prediction). RunBuggy publishes a public Shippers API — Swagger 2.0 definitions for Orders, Vehicle Transfer Orders, Gate Passes, Webhooks, Companies and Authentication — at docs.runbuggy.com, and operates an OAuth-protected Model Context Protocol server for its data-science surface.
image: https://runbuggy.com/wp-content/uploads/2019/05/logo.png
layout: provider
mcp_servers:
- description: 'RunBuggy runs a hosted, remote Model Context Protocol server called "mcp-datascience" in both production and staging. It was found by probe, not by documentation: nothing on runbuggy.com or docs.runbu'
  name: RunBuggy MCP Server
  slug: runbuggy-mcp-yml
modified: '2026-08-05'
name: RunBuggy
nav: Providers
network: true
overview: 'RunBuggy publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Companies API, Orders API, Token API, and 3 more. Tagged areas include Company, Automotive, Logistics, Transportation, and Vehicle Shipping.


  The RunBuggy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  RunBuggy''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, signup flow, and 30 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: RunBuggy API Rules
  rule_count: 69
  severity_counts:
    error: 56
    hint: 0
    info: 4
    warn: 9
  slug: runbuggy-rules
scopes:
- name: RunBuggy Scopes
  scope_count: 1
  slug: runbuggy-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 15.1
      score: 30.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.15
  coverage:
    artifact_dirs: 35
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 54.3
    developer_ergonomics: 62.2
    discoverability: 80.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/runbuggy/runbuggy-2026-08-17T081656.png
security:
- kind: authentication
  name: RunBuggy Authentication
  slug: runbuggy-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: RunBuggy Domain Security
  slug: runbuggy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RunBuggy Vulnerability Disclosure
  slug: runbuggy-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: RunBuggy Trust Center
  slug: runbuggy-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: runbuggy-attach-gate-passes
  slug: runbuggy-attach-gate-passes
  url: https://artifacts.apis.io/runbuggy/skills/runbuggy-attach-gate-passes.md
- name: runbuggy-order-for-another-company
  slug: runbuggy-order-for-another-company
  url: https://artifacts.apis.io/runbuggy/skills/runbuggy-order-for-another-company.md
- name: runbuggy-quote-and-place-order
  slug: runbuggy-quote-and-place-order
  url: https://artifacts.apis.io/runbuggy/skills/runbuggy-quote-and-place-order.md
- name: runbuggy-track-vehicle-transfer
  slug: runbuggy-track-vehicle-transfer
  url: https://artifacts.apis.io/runbuggy/skills/runbuggy-track-vehicle-transfer.md
slug: runbuggy
tags:
- Company
- Automotive
- Logistics
- Transportation
- Vehicle Shipping
- Marketplace
- Supply Chain
- Fleet Management
- TMS
- Freight
website: https://runbuggy.com/
---
