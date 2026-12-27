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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Ekho Agentic Access
  operation_count: 35
  slug: ekho-agentic-access
  summary_line: 35 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.ekho.com
  baseurl_source: declared
  description: The Action items API from Ekho, for action items.
  name: Ekho Action items API
  slug: ekho-action-items-api
- baseURL: https://api.ekho.com
  baseurl_source: declared
  description: The Catalog API from Ekho, for catalog.
  name: Ekho Catalog API
  slug: ekho-catalog-api
- baseURL: https://api.ekho.com
  baseurl_source: declared
  description: The Checkout Carts API from Ekho, for checkout carts.
  name: Ekho Checkout Carts API
  slug: ekho-checkout-carts-api
- baseURL: https://api.ekho.com
  baseurl_source: declared
  description: The Events API from Ekho, for events.
  name: Ekho Events API
  slug: ekho-events-api
- baseURL: https://api.ekho.com
  baseurl_source: declared
  description: The Identity API from Ekho, for identity.
  name: Ekho Identity API
  slug: ekho-identity-api
- baseURL: https://api.ekho.com
  baseurl_source: declared
  description: The Inventory API from Ekho, for inventory.
  name: Ekho Inventory API
  slug: ekho-inventory-api
- baseURL: https://api.ekho.com
  baseurl_source: declared
  description: The Leads API from Ekho, for leads.
  name: Ekho Leads API
  slug: ekho-leads-api
- baseURL: https://api.ekho.com
  baseurl_source: declared
  description: The Locations API from Ekho, for locations.
  name: Ekho Locations API
  slug: ekho-locations-api
- baseURL: https://api.ekho.com
  baseurl_source: declared
  description: The Orders API from Ekho, for orders.
  name: Ekho Orders API
  slug: ekho-orders-api
- baseURL: https://api.ekho.com
  baseurl_source: declared
  description: The Preorders API from Ekho, for preorders.
  name: Ekho Preorders API
  slug: ekho-preorders-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/ekho/agentic-access/ekho-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ekho-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ekho/plans/ekho-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ekho-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ekho/rules/ekho-rules.yml
  title: ''
  type: Spectral
  url: rules/ekho-rules.yml
- group: design
  href: https://artifacts.apis.io/ekho/json-ld/ekho-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ekho-context.jsonld
- group: design
  href: https://artifacts.apis.io/ekho/vocabulary/ekho-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ekho-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ekho/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ekho/data-model/ekho-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ekho-data-model.yml
- group: design
  href: https://artifacts.apis.io/ekho/components/ekho-components.yml
  title: ''
  type: Components
  url: components/ekho-components.yml
- group: operate
  href: https://artifacts.apis.io/ekho/changelog/ekho-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ekho-changelog.yml
- group: design
  href: https://artifacts.apis.io/ekho/conventions/ekho-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ekho-conventions.yml
- group: design
  href: https://artifacts.apis.io/ekho/conventions/ekho-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ekho-conventions.yml
- group: start
  href: https://artifacts.apis.io/ekho/sandbox/ekho-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ekho-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ekho.com/security
- group: design
  href: https://artifacts.apis.io/ekho/lifecycle/ekho-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ekho-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ekho/errors/ekho-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ekho-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ekho/conformance/ekho-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ekho-conformance.yml
- group: other
  href: https://artifacts.apis.io/ekho/overlays/ekho-api-operationids-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ekho-api-operationids-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ekho/llms/ekho-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ekho-llms.txt
- group: build
  href: https://artifacts.apis.io/ekho/mcp/ekho-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ekho-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ekho/mcp/ekho-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ekho-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ekho/well-known/ekho-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ekho-well-known.yml
- group: other
  href: https://artifacts.apis.io/ekho/hosts/ekho-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ekho-hosts.yml
- group: build
  href: https://artifacts.apis.io/ekho/integrations/ekho-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ekho-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ekho/vendors/ekho-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ekho-vendors.yml
- group: build
  href: https://artifacts.apis.io/ekho/packages/ekho-packages.yml
  title: ''
  type: SDKs
  url: packages/ekho-packages.yml
- group: build
  href: https://artifacts.apis.io/ekho/packages/ekho-packages.yml
  title: ''
  type: Packages
  url: packages/ekho-packages.yml
- group: auth
  href: https://artifacts.apis.io/ekho/authentication/ekho-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ekho-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ekho/security/ekho-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ekho-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ekho/security/ekho-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ekho-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ekho.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ekho.com/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.ekho.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.ekho.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.ekho.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ekho.com/pricing
- group: start
  title: ''
  type: Login
  url: https://portal.ekho.com/
- group: auth
  title: ''
  type: Security
  url: https://www.ekho.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ekho.com/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ekho.com/legal/privacy-policy
- group: company
  title: ''
  type: AboutUs
  url: https://www.ekho.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.ekho.com/careers
- group: build
  title: ''
  type: Integrations
  url: https://www.ekho.com/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ekho-dot-com/
- group: other
  title: ''
  type: X
  url: https://x.com/ekhohq
created: '2026-12-15'
description: Ekho (Ekho, Inc.) is a vehicle commerce platform for titled vehicle dealerships and manufacturers, especially powersports and motorcycle brands. It provides AI sales agents that answer buyers by chat and SMS around the clock, dealer websites with an inventory CMS, and a 50-state transaction engine covering online checkout, embedded financing and F&I products, tax, titling and registration, fraud prevention and compliance, plus an API and MCP building block for connecting the platform to other systems. Founded in 2022 by Rowan Mockler and Chris Howard, Ekho is based in New York City and backed by Y Combinator (Summer 2022).
image: https://www.ekho.com/og-default.png
json_schemas:
- name: CreateBuildToOrderCartRequest
  property_count: 12
  slug: ekho-create-build-to-order-cart-request
- name: CreateInventoryCartRequest
  property_count: 7
  slug: ekho-create-inventory-cart-request
- name: EventDestination
  property_count: 10
  slug: ekho-event-destination
- name: InventoryItem
  property_count: 19
  slug: ekho-inventory-item
- name: Preorder
  property_count: 13
  slug: ekho-preorder
- name: PurchasedVehicle
  property_count: 16
  slug: ekho-purchased-vehicle
jsonld:
- class_count: 56
  name: Ekho Context
  property_count: 164
  slug: ekho-context
layout: provider
mcp_servers:
- description: Ekho states on its "Ekho for AI agents (MCP)" page that it "runs an MCP server, so an agent built on any model that speaks MCP can search inventory, read dealer details and hand a dealer a lead withou
  name: Ekho MCP server
  slug: ekho-mcp-server
modified: '2026-12-15'
name: Ekho
nav: Providers
network: true
overview: 'Ekho publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Action items API, Catalog API, Checkout Carts API, and 7 more. Tagged areas include Company, Automotive, Vehicle Commerce, Dealership, and Power-Sports.


  The Ekho catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ekho''s developer surface includes changelog, sandbox, authentication, documentation, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Ekho Plans Pricing
  plan_count: 4
  slug: ekho-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Ekho Rate Limits
  slug: ekho-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Ekho API Rules
  rule_count: 56
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 5
  slug: ekho-rules
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 19.5
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 56.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.8
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.5
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 81.3
    developer_ergonomics: 39.0
    discoverability: 76.7
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Ekho Authentication
  slug: ekho-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ekho Domain Security
  slug: ekho-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Ekho Trust Center
  slug: ekho-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 3
skills:
- name: ekho-fulfill-an-ordered-vehicle
  slug: ekho-fulfill-an-ordered-vehicle
  url: https://artifacts.apis.io/ekho/skills/ekho-fulfill-an-ordered-vehicle.md
- name: ekho-sell-an-inventory-unit-online
  slug: ekho-sell-an-inventory-unit-online
  url: https://artifacts.apis.io/ekho/skills/ekho-sell-an-inventory-unit-online.md
- name: ekho-subscribe-to-order-events
  slug: ekho-subscribe-to-order-events
  url: https://artifacts.apis.io/ekho/skills/ekho-subscribe-to-order-events.md
slug: ekho
tags:
- Company
- Automotive
- Vehicle Commerce
- Dealership
- Power-Sports
- AI Sales Agents
- Checkout
- Financing
- Titling and Registration
- E-Commerce
website: https://www.ekho.com
---
