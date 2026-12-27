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
    agentic_access: derived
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
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: ShipBlu Agentic Access
  operation_count: 29
  slug: shipblu-agentic-access
  summary_line: 29 operations · 11 acting
api_count: 2
apis:
- baseURL: https://api.shipblu.com/api
  baseurl_source: declared
  description: The Cash Collections API from ShipBlu, for cash collections.
  name: ShipBlu Cash Collections API
  slug: shipblu-cash-collections-api
- baseURL: https://api.shipblu.com/api
  baseurl_source: declared
  description: The Cities API from ShipBlu, for cities.
  name: ShipBlu Cities API
  slug: shipblu-cities-api
- baseURL: https://api.shipblu.com/api
  baseurl_source: declared
  description: The Delivery Orders API from ShipBlu, for delivery orders.
  name: ShipBlu Delivery Orders API
  slug: shipblu-delivery-orders-api
- baseURL: https://api.shipblu.com/api
  baseurl_source: declared
  description: The Exchanges API from ShipBlu, for exchanges.
  name: ShipBlu Exchanges API
  slug: shipblu-exchanges-api
- baseURL: https://api.shipblu.com/api
  baseurl_source: declared
  description: The Governorates API from ShipBlu, for governorates.
  name: ShipBlu Governorates API
  slug: shipblu-governorates-api
- baseURL: https://api.shipblu.com/api
  baseurl_source: declared
  description: The Orders API from ShipBlu, for orders.
  name: ShipBlu Orders API
  slug: shipblu-orders-api
- baseURL: https://api.shipblu.com/api
  baseurl_source: declared
  description: The Pickup Points API from ShipBlu, for pickup points.
  name: ShipBlu Pickup Points API
  slug: shipblu-pickup-points-api
- baseURL: https://api.shipblu.com/api
  baseurl_source: declared
  description: The Pricing API from ShipBlu, for pricing.
  name: ShipBlu Pricing API
  slug: shipblu-pricing-api
- baseURL: https://api.shipblu.com/api
  baseurl_source: declared
  description: The Return Points API from ShipBlu, for return points.
  name: ShipBlu Return Points API
  slug: shipblu-return-points-api
- baseURL: https://api.shipblu.com/api
  baseurl_source: declared
  description: The Returns API from ShipBlu, for returns.
  name: ShipBlu Returns API
  slug: shipblu-returns-api
artifact_total: 20
asyncapis:
- description: ''
  name: Shipblu Webhooks
  slug: shipblu-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/shipblu/agentic-access/shipblu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shipblu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/shipblu/rules/shipblu-rules.yml
  title: ''
  type: Spectral
  url: rules/shipblu-rules.yml
- group: agent
  href: https://artifacts.apis.io/shipblu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shipblu/asyncapi/shipblu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shipblu-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shipblu/conventions/shipblu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shipblu-conventions.yml
- group: design
  href: https://artifacts.apis.io/shipblu/conventions/shipblu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shipblu-conventions.yml
- group: start
  href: https://artifacts.apis.io/shipblu/sandbox/shipblu-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shipblu-sandbox.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shipblu.com/
- group: design
  href: https://artifacts.apis.io/shipblu/lifecycle/shipblu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shipblu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shipblu/errors/shipblu-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/shipblu-error-codes.yml
- group: design
  href: https://artifacts.apis.io/shipblu/conformance/shipblu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipblu-conformance.yml
- group: other
  href: https://artifacts.apis.io/shipblu/overlays/shipblu-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shipblu-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/shipblu/hosts/shipblu-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shipblu-hosts.yml
- group: build
  href: https://artifacts.apis.io/shipblu/integrations/shipblu-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/shipblu-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shipblu/vendors/shipblu-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shipblu-vendors.yml
- group: build
  href: https://artifacts.apis.io/shipblu/packages/shipblu-packages.yml
  title: ''
  type: SDKs
  url: packages/shipblu-packages.yml
- group: build
  href: https://artifacts.apis.io/shipblu/packages/shipblu-packages.yml
  title: ''
  type: Packages
  url: packages/shipblu-packages.yml
- group: auth
  href: https://artifacts.apis.io/shipblu/authentication/shipblu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipblu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shipblu/security/shipblu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipblu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shipblu.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shipblu.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shipblu.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shipblu.com/quick-start
- group: operate
  title: ''
  type: Support
  url: https://support.shipblu.com/
- group: company
  title: ''
  type: Blog
  url: https://shipblu.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ShipBlu
- group: start
  title: ''
  type: SignUp
  url: https://business.shipblu.com/en/sign-up
- group: start
  title: ''
  type: Login
  url: https://business.shipblu.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shipblu.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shipblu.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shipblu/
- group: other
  title: ''
  type: X
  url: https://twitter.com/_shipblu/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docs.shipblu.com/merchant-app/delete-account
created: '2026-12-23'
description: ShipBlu is an Egyptian e-commerce logistics company (ShipBlu Technology) that picks up, delivers and returns parcels for online merchants, with cash-on-delivery collection, exchanges and cash collections. Its REST API lets a merchant look up covered governorates, cities and zones, quote prices, create and track delivery, return, exchange and cash-collection orders, request pickups, print shipping labels and receive order status changes by webhook. ShipBlu is backed by Y Combinator.
image: https://shipblu.com/favicon.ico
layout: provider
modified: '2026-12-23'
name: ShipBlu
nav: Providers
network: true
overview: 'ShipBlu publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Cash Collections API, Cities API, Delivery Orders API, and 7 more. Tagged areas include Company, Logistics, Shipping, Delivery, and E-Commerce.


  The ShipBlu catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ShipBlu''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 26 more developer resources.'
plans:
- name: ShipBlu Plans Pricing
  plan_count: 0
  slug: shipblu-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: ShipBlu Rate Limits
  slug: shipblu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: ShipBlu API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 5
  slug: shipblu-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.55
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 51.5
    developer_ergonomics: 66.9
    discoverability: 66.1
    operational_transparency: 26.2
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
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ShipBlu Authentication
  slug: shipblu-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ShipBlu Domain Security
  slug: shipblu-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: shipblu-create-and-ship-order
  slug: shipblu-create-and-ship-order
  url: https://artifacts.apis.io/shipblu/skills/shipblu-create-and-ship-order.md
- name: shipblu-returns-and-exchanges
  slug: shipblu-returns-and-exchanges
  url: https://artifacts.apis.io/shipblu/skills/shipblu-returns-and-exchanges.md
- name: shipblu-track-orders
  slug: shipblu-track-orders
  url: https://artifacts.apis.io/shipblu/skills/shipblu-track-orders.md
slug: shipblu
tags:
- Company
- Logistics
- Shipping
- Delivery
- E-Commerce
- Cash on Delivery
- Egypt
- Webhook
website: https://shipblu.com/
---
