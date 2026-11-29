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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: A production remote MCP server that exposes the OK Capsule platform — catalog, product intelligence, pack builder, recommendation validation, consumers, orders and fulfillments — as OAuth 2.1 scoped t
  name: OK Capsule MCP Server
  slug: ok-capsule-mcp-server
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage assemblies (formerly packs)
  name: OK Capsule Assemblies API
  slug: ok-capsule-assemblies-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: OK Capsule API uses **Oauth2.0 with OpenID Connect**. It issues **access**, **id**, and **refresh** tokens. **Access** tokens is used to authenticate API requests and are short lived (1 day). *Id toke
  name: OK Capsule Authentication API
  slug: ok-capsule-authentication-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage batches
  name: OK Capsule Batches API
  slug: ok-capsule-batches-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage billing
  name: OK Capsule Billings API
  slug: ok-capsule-billings-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Categories API from OK Capsule — 4 operation(s) for categories.
  name: OK Capsule Categories API
  slug: ok-capsule-categories-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage client addresses
  name: OK Capsule Client Addresses API
  slug: ok-capsule-client-addresses-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Client Printer Settings API from OK Capsule — 4 operation(s) for client printer settings.
  name: OK Capsule Client Printer Settings API
  slug: ok-capsule-client-printer-settings-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage clients
  name: OK Capsule Clients API
  slug: ok-capsule-clients-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage consumer addresses
  name: OK Capsule Consumer Addresses API
  slug: ok-capsule-consumer-addresses-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage consumers
  name: OK Capsule Consumers API
  slug: ok-capsule-consumers-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage contact addresses
  name: OK Capsule Contact Addresses API
  slug: ok-capsule-contact-addresses-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage contacts
  name: OK Capsule Contacts API
  slug: ok-capsule-contacts-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Destination Products API from OK Capsule — 1 operation(s) for destination products.
  name: OK Capsule Destination Products API
  slug: ok-capsule-destination-products-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage fulfillments
  name: OK Capsule Fulfillments API
  slug: ok-capsule-fulfillments-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Integrations Orders API from OK Capsule — 2 operation(s) for integrations orders.
  name: OK Capsule Integrations Orders API
  slug: ok-capsule-integrations-orders-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage OK Capsule products
  name: OK Capsule OKC Products API
  slug: ok-capsule-okc-products-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Onboarding API from OK Capsule — 1 operation(s) for onboarding.
  name: OK Capsule Onboarding API
  slug: ok-capsule-onboarding-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Onboarding (Public) API from OK Capsule — 3 operation(s) for onboarding (public).
  name: OK Capsule Onboarding (Public) API
  slug: ok-capsule-onboarding-public-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage order lines
  name: OK Capsule Order Lines API
  slug: ok-capsule-order-lines-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Order transaction logs API from OK Capsule — 2 operation(s) for order transaction logs.
  name: OK Capsule Order transaction logs API
  slug: ok-capsule-order-transaction-logs-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage orders
  name: OK Capsule Orders API
  slug: ok-capsule-orders-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder API from OK Capsule — 6 operation(s) for pack builder.
  name: OK Capsule Pack Builder API
  slug: ok-capsule-pack-builder-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Cart API from OK Capsule — 2 operation(s) for pack builder cart.
  name: OK Capsule Pack Builder Cart API
  slug: ok-capsule-pack-builder-cart-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Categories API from OK Capsule — 2 operation(s) for pack builder categories.
  name: OK Capsule Pack Builder Categories API
  slug: ok-capsule-pack-builder-categories-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Categories Products API from OK Capsule — 4 operation(s) for pack builder categories products.
  name: OK Capsule Pack Builder Categories Products API
  slug: ok-capsule-pack-builder-categories-products-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Client Products API from OK Capsule — 3 operation(s) for pack builder client products.
  name: OK Capsule Pack Builder Client Products API
  slug: ok-capsule-pack-builder-client-products-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Integration Settings (Private) API from OK Capsule — 3 operation(s) for pack builder integration settings (private).
  name: OK Capsule Pack Builder Integration Settings (Private) API
  slug: ok-capsule-pack-builder-integration-settings-private-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder mapped products API from OK Capsule — 2 operation(s) for pack builder mapped products.
  name: OK Capsule Pack Builder mapped products API
  slug: ok-capsule-pack-builder-mapped-products-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Settings API from OK Capsule — 1 operation(s) for pack builder settings.
  name: OK Capsule Pack Builder Settings API
  slug: ok-capsule-pack-builder-settings-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Shipping Profiles API from OK Capsule — 1 operation(s) for pack builder shipping profiles.
  name: OK Capsule Pack Builder Shipping Profiles API
  slug: ok-capsule-pack-builder-shipping-profiles-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Types (Private) API from OK Capsule — 2 operation(s) for pack builder types (private).
  name: OK Capsule Pack Builder Types (Private) API
  slug: ok-capsule-pack-builder-types-private-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Pack Builder Widget API from OK Capsule — 5 operation(s) for pack builder widget.
  name: OK Capsule Pack Builder Widget API
  slug: ok-capsule-pack-builder-widget-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Packaging Asset Groups API from OK Capsule — 3 operation(s) for packaging asset groups.
  name: OK Capsule Packaging Asset Groups API
  slug: ok-capsule-packaging-asset-groups-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage pamphlets
  name: OK Capsule Pamphlets API
  slug: ok-capsule-pamphlets-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage product lines (formerly brands).
  name: OK Capsule Product Lines API
  slug: ok-capsule-product-lines-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage client product sets (a set is a client product composed of other client products)
  name: OK Capsule Product Sets API
  slug: ok-capsule-product-sets-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage client products
  name: OK Capsule Products API
  slug: ok-capsule-products-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: List of statuses for resources
  name: OK Capsule Statuses API
  slug: ok-capsule-statuses-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Sync Processes API from OK Capsule — 2 operation(s) for sync processes.
  name: OK Capsule Sync Processes API
  slug: ok-capsule-sync-processes-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The Telemetry API from OK Capsule — 2 operation(s) for telemetry.
  name: OK Capsule Telemetry API
  slug: ok-capsule-telemetry-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: The UPC Codes API from OK Capsule — 3 operation(s) for upc codes.
  name: OK Capsule UPC Codes API
  slug: ok-capsule-upc-codes-api
- baseURL: https://na1-prod.okcapsule.app
  baseurl_source: declared
  description: Routes to manage client users
  name: OK Capsule Users API
  slug: ok-capsule-users-api
artifact_total: 54
common:
- group: other
  href: https://artifacts.apis.io/ok-capsule/capabilities/ok-capsule-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/ok-capsule-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ok-capsule/overlays/ok-capsule-core-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ok-capsule-core-api-v2-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://okcapsule.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.okcapsule.app/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.okcapsule.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api2-docs.okcapsule.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.okcapsule.app/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/ok-capsule-918b959a076c/en
- group: company
  title: ''
  type: Blog
  url: https://okcapsule.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/okcapsule
- group: commercial
  title: ''
  type: Pricing
  url: https://okcapsule.com/pricing/plans
- group: start
  title: ''
  type: SignUp
  url: https://portal.okcapsule.app/
- group: start
  title: ''
  type: Login
  url: https://portal.okcapsule.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://okcapsule.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://okcapsule.com/privacy-policy
- group: agent
  title: ''
  type: MCPServer
  url: https://storefront.okcapsule.app/mcp
- group: build
  href: https://artifacts.apis.io/ok-capsule/packages/ok-capsule-packages.yml
  title: ''
  type: Packages
  url: packages/ok-capsule-packages.yml
- group: agent
  href: https://artifacts.apis.io/ok-capsule/well-known/ok-capsule-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ok-capsule-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ok-capsule/llms/ok-capsule-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ok-capsule-llms.txt
- group: design
  href: https://artifacts.apis.io/ok-capsule/conformance/ok-capsule-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ok-capsule-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ok-capsule/conformance/ok-capsule-conformance.yml
  title: ''
  type: Compliance
  url: conformance/ok-capsule-conformance.yml
- group: design
  href: https://artifacts.apis.io/ok-capsule/errors/ok-capsule-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ok-capsule-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ok-capsule/lifecycle/ok-capsule-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ok-capsule-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ok-capsule/lifecycle/ok-capsule-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ok-capsule-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/ok-capsule/scopes/ok-capsule-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ok-capsule-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ok-capsule/authentication/ok-capsule-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ok-capsule-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ok-capsule/security/ok-capsule-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ok-capsule-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ok-capsule/conventions/ok-capsule-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ok-capsule-conventions.yml
- group: start
  href: https://artifacts.apis.io/ok-capsule/sandbox/ok-capsule-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ok-capsule-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ok-capsule/data-model/ok-capsule-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ok-capsule-data-model.yml
- group: design
  href: https://artifacts.apis.io/ok-capsule/components/ok-capsule-components.yml
  title: ''
  type: Components
  url: components/ok-capsule-components.yml
- group: commercial
  href: https://artifacts.apis.io/ok-capsule/plans/ok-capsule-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ok-capsule-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ok-capsule/rate-limits/ok-capsule-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ok-capsule-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/ok-capsule/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ok-capsule/terms/ok-capsule-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ok-capsule-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ok-capsule/privacy/ok-capsule-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ok-capsule-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ok-capsule/eligibility/ok-capsule-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ok-capsule-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ok-capsule/ai-preferences/ok-capsule-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ok-capsule-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ok-capsule/data-license/ok-capsule-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ok-capsule-data-license.yml
created: '2026-08-26'
description: 'OK Capsule is an on-demand, private-label supplement manufacturing and fulfillment platform. Health brands, telehealth providers, clinics and retailers use it to launch personalized daily vitamin packs without minimum order quantities, inventory or upfront deposits. The platform exposes its whole supply chain programmatically: a REST Core API V2 (199 operations across clients, consumers, orders, order lines, fulfillments, assemblies, batches, billings, product lines, pack builders and UPC codes) and a production remote MCP server that publishes the same catalog, pack-building, order and fulfillment surface as OAuth 2.1 scoped tools for Claude, ChatGPT, Gemini and other MCP hosts. Supplements are manufactured in cGMP-certified, FDA-registered facilities and lot-tested by ISO 17025 accredited third-party labs.'
finops:
- has_sources: true
  method: derived
  name: OK Capsule Finops
  primary_unit: 30 day pack
  service_category: ''
  slug: ok-capsule-finops
  template: false
image: https://okcapsule.com/og-preview.png
layout: provider
mcp_servers:
- description: A production remote MCP server that exposes the OK Capsule supplement platform — brands and catalog, product intelligence, the pack builder, recommendation validation, consumers, orders and fulfillmen
  name: OK Capsule MCP Server
  slug: ok-capsule-mcp-server
modified: '2026-08-26'
name: OK Capsule
nav: Providers
network: true
overview: 'OK Capsule publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Assemblies API, Authentication API, Batches API, and 40 more. Tagged areas include Supplements, Nutrition, Health, Manufacturing, and Fulfillment.


  The OK Capsule catalog on APIs.io includes 1 Spectral governance ruleset.


  OK Capsule''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: OK Capsule Plans Pricing
  plan_count: 3
  slug: ok-capsule-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: OK Capsule Rate Limits
  slug: ok-capsule-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: OK Capsule API Rules
  rule_count: 63
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 13
  slug: ok-capsule-rules
scopes:
- name: OK Capsule Scopes
  scope_count: 16
  slug: ok-capsule-scopes
  summary_line: 16 scopes · authorization_code/refresh_token
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 12.1
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.14
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 59.0
    developer_ergonomics: 58.9
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 60.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 35.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ok-capsule/ok-capsule-2026-09-02T150831.png
security:
- kind: authentication
  name: OK Capsule Authentication
  slug: ok-capsule-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: OK Capsule Domain Security
  slug: ok-capsule-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: ok-capsule-create-personalized-supplement-order
  slug: ok-capsule-create-personalized-supplement-order
- name: ok-capsule-operate-catalog-via-mcp
  slug: ok-capsule-operate-catalog-via-mcp
- name: ok-capsule-track-order-to-delivery
  slug: ok-capsule-track-order-to-delivery
slug: ok-capsule
tags:
- Supplements
- Nutrition
- Health
- Manufacturing
- Fulfillment
- E-Commerce
- Personalization
- Order
- Shipping
- Agents
- MCP
- Telehealth
website: https://okcapsule.com/
---
