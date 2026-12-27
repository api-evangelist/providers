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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    pagination_ratio: false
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
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Ostrom Agentic Access
  operation_count: 18
  slug: ostrom-agentic-access
  summary_line: 18 operations · 6 acting
api_count: 1
apis:
- baseURL: https://production.ostrom-api.io
  baseurl_source: declared
  description: Describe how to authenticate in the api
  name: Ostrom Auth API
  phrasing_intents:
  - id: createOAuth2Token
    intent: Get an OAuth2 access token
    question: How do I get an access token for the Ostrom platform?
  phrasing_ops: 1
  slug: ostrom-auth-api
- baseURL: https://production.ostrom-api.io
  baseurl_source: declared
  description: Describe how to fetch information related with contracts
  name: Ostrom Contracts API
  phrasing_intents:
  - id: getContracts
    intent: List my energy contracts
    question: Which energy contracts do I have?
  - id: getContractEnergyConsumption
    intent: Get smart meter consumption for a contract
    question: How much energy did my contract use over a period?
  - id: getContractsByExternalUserId
    intent: List contracts for a partner user
    question: Can a partner see all contracts for one of their users?
  - id: getContractByExternalUserId
    intent: Get one contract for a partner user
    question: Can a partner look up a single contract by its ID?
  - id: getContractEnergyConsumptionByExternalUserId
    intent: Get smart meter data for a partner user's contract
    question: Can a partner pull smart meter usage for one of their users?
  phrasing_ops: 5
  slug: ostrom-contracts-api
- baseURL: https://production.ostrom-api.io
  baseurl_source: declared
  description: Describe how to fetch information related with orders
  name: Ostrom Orders API
  phrasing_intents:
  - id: getOrdersByExternalUserId
    intent: List a user's orders
    question: Which orders have been placed by a partner user?
  - id: getOrderByExternalUserId
    intent: Get one user order
    question: What is the status of a specific order for a partner user?
  phrasing_ops: 2
  slug: ostrom-orders-api
- baseURL: https://production.ostrom-api.io
  baseurl_source: declared
  description: Describe how to fetch information related with prices
  name: Ostrom Prices API
  phrasing_intents:
  - id: getSpotPrices
    intent: Get day-ahead electricity spot prices
    question: What is the electricity spot price for my zip code tomorrow?
  phrasing_ops: 1
  slug: ostrom-prices-api
- baseURL: https://production.ostrom-api.io
  baseurl_source: declared
  description: Describe how to fetch information related with products
  name: Ostrom Products API
  phrasing_intents:
  - id: getProductPrices
    intent: Get smart energy product prices
    question: What would a smart energy product cost for my household?
  phrasing_ops: 1
  slug: ostrom-products-api
- baseURL: https://production.ostrom-api.io
  baseurl_source: declared
  description: Describe how to fetch information related with users
  name: Ostrom Users API
  phrasing_intents:
  - id: getMe
    intent: Get the signed-in user's profile
    question: Which user am I signed in as on Ostrom?
  - id: linkUser
    intent: Link a partner user to Ostrom
    question: How do I connect a partner user to Ostrom?
  - id: disconnectUser
    intent: Disconnect a partner user from Ostrom
    question: How do I unlink a partner user from Ostrom?
  phrasing_ops: 3
  slug: ostrom-users-api
- baseURL: https://production.ostrom-api.io
  baseurl_source: declared
  description: Describe how to create webhooks and receive notifications from our system.
  name: Ostrom Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook
    question: How do I register a URL to receive Ostrom events?
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are registered on my account?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and secret does a specific webhook have?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: testWebhook
    intent: Send a test event to a webhook
    question: Can I send a test event to a webhook to check it works?
  phrasing_ops: 5
  slug: ostrom-webhooks-api
artifact_total: 22
asyncapis:
- description: ''
  name: Ostrom Webhooks
  slug: ostrom-webhooks
collections:
- collection_type: open
  name: Ostrom Auth API
  slug: open-ostrom-auth-api
- collection_type: open
  name: Ostrom Auth Contracts API
  slug: open-ostrom-contracts-api
- collection_type: open
  name: Ostrom Auth Orders API
  slug: open-ostrom-orders-api
- collection_type: open
  name: Ostrom Auth Prices API
  slug: open-ostrom-prices-api
- collection_type: open
  name: Ostrom Auth Products API
  slug: open-ostrom-products-api
- collection_type: open
  name: Ostrom Auth Users API
  slug: open-ostrom-users-api
- collection_type: open
  name: Ostrom Auth Webhooks API
  slug: open-ostrom-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/ostrom/capabilities/ostrom-capability-edges.yml
  title: Ostrom Business Capability Map
  type: CapabilityMap
  url: capabilities/ostrom-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ostrom/overlays/ostrom-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ostrom-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ostrom-api.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ostrom-api.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ostrom-api.io/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ostrom-api.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.ostrom.de/
- group: company
  title: ''
  type: Blog
  url: https://ostrom.de/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ostrom.de/en/strompreis
- group: start
  title: ''
  type: SignUp
  url: https://ostrom.de/en/calculate-tariff
- group: start
  title: ''
  type: Login
  url: https://join.ostrom.de
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ostrom.de/en/terms-and-conditions-overview
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ostrom.de/en/privacy-policy
- group: auth
  href: https://artifacts.apis.io/ostrom/authentication/ostrom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ostrom-authentication.yml
- group: start
  href: https://artifacts.apis.io/ostrom/sandbox/ostrom-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ostrom-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ostrom/conventions/ostrom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ostrom-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ostrom/changelog/ostrom-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ostrom-changelog.yml
- group: design
  href: https://artifacts.apis.io/ostrom/lifecycle/ostrom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ostrom-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ostrom/errors/ostrom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ostrom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ostrom/data-model/ostrom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ostrom-data-model.yml
- group: design
  href: https://artifacts.apis.io/ostrom/conformance/ostrom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ostrom-conformance.yml
- group: design
  href: https://artifacts.apis.io/ostrom/asyncapi/ostrom-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ostrom-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ostrom/mcp/ostrom-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ostrom-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ostrom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ostrom/llms/ostrom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ostrom-llms.txt
- group: auth
  href: https://artifacts.apis.io/ostrom/security/ostrom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ostrom-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ostrom/agentic-access/ostrom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ostrom-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://ostrom.de
- group: other
  href: https://artifacts.apis.io/ostrom/privacy/ostrom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ostrom-privacy-policy.yml
created: '2026-07-17'
description: 'Ostrom is a fully digital green-energy provider based in Berlin, Germany, offering variable, fixed, and dynamic electricity tariffs managed entirely through a mobile app, with smart-meter integration, device control, EV-charging optimization, and a NeoGrid virtual power plant. Its developer API lets Ostrom customers and partners integrate with the smart energy-management platform: OAuth2-secured REST endpoints for user data, orders, contracts, smart-meter energy consumption, day-ahead EEX spot prices, product pricing, and partner webhooks.'
image: https://cdn.prod.website-files.com/60ec127477c1e52acb31ae8c/60ffd44f1211be9d43aa3bd7_favicon-256x256.png
layout: provider
modified: '2026-07-20'
name: Ostrom
nav: Providers
network: true
overview: 'Ostrom publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auth API, Contracts API, Orders API, and 4 more. Tagged areas include Company, Energy, Electricity, Renewable Energy, and Smart Meter.


  The Ostrom catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ostrom''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 22 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Ostrom API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 3
  slug: ostrom-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.2
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.44
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 59.7
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ostrom/ostrom-2026-08-07T191022.png
security:
- kind: authentication
  name: Ostrom Authentication
  slug: ostrom-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Ostrom Domain Security
  slug: ostrom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Fetch day-ahead electricity spot prices
  slug: ostrom-fetch-spot-prices
  url: https://artifacts.apis.io/ostrom/skills/ostrom-fetch-spot-prices.md
- name: Link a partner user and read their contracts
  slug: ostrom-partner-user-data
  url: https://artifacts.apis.io/ostrom/skills/ostrom-partner-user-data.md
- name: Register and verify Ostrom webhooks
  slug: ostrom-webhooks
  url: https://artifacts.apis.io/ostrom/skills/ostrom-webhooks.md
slug: ostrom
tags:
- Company
- Energy
- Electricity
- Renewable Energy
- Smart Meter
- Dynamic Pricing
- Germany
- Sustainability
- Webhook
website: https://ostrom.de
---
