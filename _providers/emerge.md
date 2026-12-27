---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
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
    pagination_ratio: na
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
  score: 35.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.emergemarket.io/v2
  baseurl_source: contract
  description: The Authentication API from Emerge — 3 operation(s) for authentication.
  name: Emerge Authentication API
  phrasing_intents:
  - id: postAuthLoginClientCredentials
    intent: Get an access token for an integration provider
    question: How does an integration provider get an access token with its client ID and secret?
  - id: postAuthLogin
    intent: Get an access token for a shipper user
    question: How does a shipper user log in to the Emerge platform with a username and password?
  - id: postAuthRefresh
    intent: Refresh a shipper user's access token
    question: How does a shipper user get a fresh access token after theirs expired?
  phrasing_ops: 3
  slug: emerge-authentication-api
- baseURL: https://api.emergemarket.io/v1
  baseurl_source: declared
  description: The Awards API from Emerge — 2 operation(s) for awards.
  name: Emerge Awards API
  phrasing_intents:
  - id: getAwards
    intent: List awards for an opportunity
    question: Which carrier won an opportunity's award?
  - id: postAwards
    intent: Award an opportunity to a carrier
    question: How do I tell the carrier they won the shipment?
  - id: getAwardsById
    intent: Get an award
    question: What carrier won a specific award?
  phrasing_ops: 3
  slug: emerge-awards-api
- baseURL: https://api.emergemarket.io/v1
  baseurl_source: declared
  description: The Network Partners API from Emerge — 2 operation(s) for network partners.
  name: Emerge Network Partners API
  phrasing_intents:
  - id: getNetworkPartners
    intent: List active network partners
    question: Which carriers and partners are active on my network?
  - id: postNetworkPartners
    intent: Invite a network partner
    question: How do I invite a new carrier to the Emerge network?
  - id: deleteNetworkPartnersByPartnerId
    intent: Delete a network partner
    question: How do I remove a carrier from my network?
  phrasing_ops: 3
  slug: emerge-network-partners-api
- baseURL: https://api.emergemarket.io/v1
  baseurl_source: declared
  description: The Opportunities API from Emerge — 6 operation(s) for opportunities.
  name: Emerge Opportunities API
  phrasing_intents:
  - id: postOpportunities
    intent: Create an opportunity
    question: How do I create a new opportunity with stops and commodities?
  - id: getOpportunities
    intent: Look up opportunities by reference
    question: How do I find an opportunity using its customer reference number?
  - id: getOpportunitiesByOpportunityId
    intent: Get an opportunity by ID
    question: What are the details of a specific opportunity?
  - id: deleteOpportunitiesByOpportunityId
    intent: Delete an opportunity
    question: How do I delete an opportunity by its ID?
  - id: putOpportunitiesByOpportunityId
    intent: Update an opportunity
    question: How do I change the stops or commodities on an existing opportunity?
  - id: postOpportunitiesByOpportunityIdPostToMarketplace
    intent: Post an opportunity to the marketplace
    question: How do I post an opportunity to the Emerge marketplace?
  - id: postOpportunitiesByOpportunityIdUnpostFromMarketplace
    intent: Unpost an opportunity from the marketplace
    question: How do I take an opportunity off the marketplace?
  - id: postOpportunitiesByOpportunityIdPostToNetworkPartners
    intent: Post an opportunity to network partners
    question: How do I send an opportunity to my network partners?
  phrasing_ops: 9
  slug: emerge-opportunities-api
- baseURL: https://api.emergemarket.io/v2
  baseurl_source: contract
  description: The Options API from Emerge — 2 operation(s) for options.
  name: Emerge Options API
  phrasing_intents:
  - id: postOptions
    intent: Respond to a rate request with a quote
    question: How do I send a quote back to Emerge for a rate request?
  - id: getOpportunitiesByOpportunityIdOptions
    intent: List options for an opportunity
    question: What network partner and marketplace options exist for an opportunity?
  phrasing_ops: 2
  slug: emerge-options-api
- baseURL: https://api.emergemarket.io/v1
  baseurl_source: declared
  description: The Shipments API from Emerge — 1 operation(s) for shipments.
  name: Emerge Shipments API
  phrasing_intents:
  - id: getShipmentsByShipmentId
    intent: Get a shipment's details
    question: How do I look up a shipment by its ID?
  phrasing_ops: 1
  slug: emerge-shipments-api
- baseURL: https://api.emergemarket.io/v2
  baseurl_source: contract
  description: The Tender API from Emerge — 1 operation(s) for tender.
  name: Emerge Tender API
  phrasing_intents:
  - id: postTendersByShipmentIdResponses
    intent: Respond to a tender request
    question: How does a carrier accept or reject a tender request?
  phrasing_ops: 1
  slug: emerge-tender-api
- baseURL: https://api.emergemarket.io/v1
  baseurl_source: declared
  description: The Tenders API from Emerge — 3 operation(s) for tenders.
  name: Emerge Tenders API
  phrasing_intents:
  - id: postTenders
    intent: Create a tender for an opportunity
    question: How do I create a tender for a freight opportunity?
  - id: getTendersByTenderId
    intent: Get a tender's details
    question: What stops and commodities are on a tender?
  - id: putTendersByTenderId
    intent: Update a tender
    question: Can I change the stops or commodities on an existing tender?
  - id: postTendersByTenderIdCancel
    intent: Cancel a tender
    question: How do I cancel a tender I no longer need?
  phrasing_ops: 4
  slug: emerge-tenders-api
- baseURL: https://api.emergemarket.io/v1
  baseurl_source: declared
  description: Webhooks are used to provide updates to the TMS when award or option events are generated within the Emerge system. </br></br>If our webhook message cannot be accepted by the webhook endpoint due to n
  name: Emerge Webhooks API
  phrasing_intents:
  - id: postWebhooks
    intent: Create a webhook
    question: How do I receive Emerge events at my own URL?
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are subscribed to my events?
  - id: getWebhooksByWebhookId
    intent: Get a webhook
    question: What URL and events does a given webhook subscribe to?
  - id: putWebhooksByWebhookId
    intent: Update a webhook
    question: How do I change the URL of an existing webhook?
  - id: deleteWebhooksByWebhookId
    intent: Delete a webhook
    question: How do I stop receiving events from a webhook?
  phrasing_ops: 5
  slug: emerge-webhooks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Emerge Webhooks
  slug: emerge-webhooks
collections:
- collection_type: open
  name: Emerge Carrier API
  slug: open-emerge-carrier-api
- collection_type: open
  name: Emerge Public API
  slug: open-emerge-public-api
common:
- group: other
  href: https://artifacts.apis.io/emerge/capabilities/emerge-capability-edges.yml
  title: Emerge Business Capability Map
  type: CapabilityMap
  url: capabilities/emerge-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/emerge/overlays/emerge-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emerge-public-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emerge/overlays/emerge-carrier-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emerge-carrier-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.emergemarket.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.emergemarket.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.emergemarket.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.emergemarket.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.emergemarket.io/#section/Get-Started
- group: operate
  title: ''
  type: Support
  url: https://help.emergemarket.io/en/
- group: company
  title: ''
  type: Blog
  url: https://www.emergemarket.com/company/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.emergemarket.com/legal/fees
- group: start
  title: ''
  type: Login
  url: https://login.emergemarket.io/
- group: start
  title: ''
  type: SignUp
  url: https://www.emergemarket.com/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emergemarket.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emergemarket.com/legal/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/emergetms/emergetms-s-public-workspace
- group: operate
  title: ''
  type: StatusPage
  url: https://status.emergemarket.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://api-docs.emergemarket.io/#section/Get-Started/Compatibility-Policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.emergemarket.com/
- group: auth
  title: ''
  type: Security
  url: https://api.emergemarket.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/emerge/well-known/emerge-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/emerge-security.txt
- group: agent
  href: https://artifacts.apis.io/emerge/well-known/emerge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emerge-well-known.yml
- group: agent
  href: https://artifacts.apis.io/emerge/llms/emerge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emerge-llms.txt
- group: auth
  href: https://artifacts.apis.io/emerge/authentication/emerge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emerge-authentication.yml
- group: design
  href: https://artifacts.apis.io/emerge/conventions/emerge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emerge-conventions.yml
- group: design
  href: https://artifacts.apis.io/emerge/lifecycle/emerge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emerge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/emerge/conformance/emerge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emerge-conformance.yml
- group: design
  href: https://artifacts.apis.io/emerge/errors/emerge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emerge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emerge/data-model/emerge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emerge-data-model.yml
- group: operate
  href: https://artifacts.apis.io/emerge/rate-limits/emerge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emerge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/emerge/plans/emerge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emerge-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/emerge/sandbox/emerge-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/emerge-sandbox.yml
- group: design
  href: https://artifacts.apis.io/emerge/asyncapi/emerge-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/emerge-webhooks.yml
- group: build
  href: https://artifacts.apis.io/emerge/packages/emerge-packages.yml
  title: ''
  type: Packages
  url: packages/emerge-packages.yml
- group: agent
  href: https://artifacts.apis.io/emerge/mcp/emerge-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/emerge-mcp.yml
- group: agent
  href: https://artifacts.apis.io/emerge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/emerge/security/emerge-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/emerge-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/emerge/security/emerge-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/emerge-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/emerge/security/emerge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emerge-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/emerge/terms/emerge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emerge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/emerge/privacy/emerge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emerge-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/emerge/deprecation/emerge-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/emerge-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/emerge/compliance/emerge-compliance.yml
  title: ''
  type: Attestations
  url: compliance/emerge-compliance.yml
- group: other
  href: https://artifacts.apis.io/emerge/eligibility/emerge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/emerge-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/emerge/ai-preferences/emerge-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/emerge-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/emerge/data-license/emerge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/emerge-data-license.yml
created: '2026-08-12'
description: Emerge (EmergeTech, Inc.) is a Scottsdale, Arizona freight procurement and transportation spend management platform — marketed as ProcureOS — that moves full truckload, volume/partial truckload and drop-trailer freight sourcing out of spreadsheets and email into a single system. The platform combines contract procurement (annual RFPs, mini-bids, awarding scenarios, carrier scorecards), spot procurement (quoting, tendering, Dynamic Book It Now, tracking and visibility), Emerge AI rate benchmarking and lane intelligence (Rate Pulse), and the Emerge Marketplace of 45,000+ pre-vetted asset-based carriers across the US, Canada and Mexico. Emerge publishes two public REST APIs — a Shipper (public) API for opportunities, options, awards, tenders, shipments, network partners and webhook subscriptions, and a Carrier API for capacity/integration providers responding to rate requests and tenders — plus a documented webhook event catalog, a testing sandbox, and TMS integrations with Project44,
  E2open, MercuryGate and Capacity Link partners.
finops:
- has_sources: true
  method: derived
  name: Emerge Finops
  primary_unit: ''
  service_category: ''
  slug: emerge-finops
  template: true
image: https://cdn.prod.website-files.com/66ad43d7385c00622859db37/66b8fd0eb48dad5fa020dc5c_website_share.png
layout: provider
modified: '2026-08-12'
name: Emerge
nav: Providers
network: true
overview: 'Emerge publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authentication API, Awards API, Network Partners API, and 6 more. Tagged areas include Freight, Logistics, Transportation, Supply Chain, and Procurement.


  The Emerge catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Emerge''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Emerge Plans Pricing
  plan_count: 0
  slug: emerge-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Emerge Rate Limits
  slug: emerge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Emerge API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 5
  slug: emerge-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.51
  coverage:
    artifact_dirs: 39
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 60.0
    developer_ergonomics: 29.7
    discoverability: 83.9
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/emerge/emerge-2026-08-17T080921.png
security:
- kind: authentication
  name: Emerge Authentication
  slug: emerge-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Emerge Domain Security
  slug: emerge-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Emerge Vulnerability Disclosure
  slug: emerge-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Emerge Trust Center
  slug: emerge-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Quote and accept Emerge freight as a Capacity Provider
  slug: emerge-carrier-quote-and-tender
  url: https://artifacts.apis.io/emerge/skills/emerge-carrier-quote-and-tender.md
- name: Source capacity on Emerge and award it back into your own TMS
  slug: emerge-opportunity-to-award
  url: https://artifacts.apis.io/emerge/skills/emerge-opportunity-to-award.md
- name: Source truckload capacity on Emerge and tender it
  slug: emerge-opportunity-to-tender
  url: https://artifacts.apis.io/emerge/skills/emerge-opportunity-to-tender.md
- name: Subscribe to Emerge webhook events
  slug: emerge-subscribe-to-events
  url: https://artifacts.apis.io/emerge/skills/emerge-subscribe-to-events.md
slug: emerge
tags:
- Freight
- Logistics
- Transportation
- Supply Chain
- Procurement
- Trucking
- Freight Marketplace
- Transportation Management
- Shipping
- Rate Benchmarking
- Webhook
- B2B Marketplace
website: https://www.emergemarket.com/
---
