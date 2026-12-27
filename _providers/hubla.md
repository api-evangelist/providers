---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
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
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 2
  name: Hubla Agentic Access
  operation_count: 46
  slug: hubla-agentic-access
  summary_line: 46 operations · 19 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://backend-bff-public-api.platform.hubla.com.br
  baseurl_source: declared
  description: A co-production is a product of another creator in which you take part as a co-producer. List the products you co-produce, each with the `id` and `name` of its offers, and read one of them by its `id`
  name: Hubla Co Productions API
  slug: hubla-co-productions-api
- baseURL: https://backend-bff-public-api.platform.hubla.com.br
  baseurl_source: declared
  description: 'A coupon gives a discount on purchases made through checkout, for specific offers or for all of them. Coupons cannot be edited: after creation you can only enable, disable or delete one, so changing a'
  name: Hubla Coupons API
  slug: hubla-coupons-api
- baseURL: https://backend-bff-public-api.platform.hubla.com.br
  baseurl_source: declared
  description: 'The financial tab of the dashboard, read-only: the balances of each wallet (currency) you hold, split into available, to receive, in transfer, in dispute and reserved; the statement of a wallet, filte'
  name: Hubla Financial API
  slug: hubla-financial-api
- baseURL: https://backend-bff-public-api.platform.hubla.com.br
  baseurl_source: declared
  description: The Integrations API from Hubla, for integrations.
  name: Hubla Integrations API
  slug: hubla-integrations-api
- baseURL: https://backend-bff-public-api.platform.hubla.com.br
  baseurl_source: declared
  description: An invoice is a charge to a customer, created for a sale, a renewal, an upgrade or an installment. List the invoices in which you receive payment, filtering by period, payment method, type, status, of
  name: Hubla Invoices API
  slug: hubla-invoices-api
- baseURL: https://backend-bff-public-api.platform.hubla.com.br
  baseurl_source: declared
  description: A lead is a potential customer of one of your offers, recorded with a cause such as an abandoned checkout, a failed or pending payment, a canceled subscription or a refund request. List leads filtered
  name: Hubla Leads API
  slug: hubla-leads-api
- baseURL: https://backend-bff-public-api.platform.hubla.com.br
  baseurl_source: declared
  description: Members are the people with access to a product, whether they bought it or were given free access. List the members of a product filtered by `types` and `status`, invite people by email to free access
  name: Hubla Members API
  slug: hubla-members-api
- baseURL: https://backend-bff-public-api.platform.hubla.com.br
  baseurl_source: declared
  description: 'An offer is how a product is sold: its pricing (one-time prices and installments, or recurring plans), checkout payment methods, order bumps, upsell and the cohorts it delivers. List, create, read, up'
  name: Hubla Offers API
  slug: hubla-offers-api
- baseURL: https://backend-bff-public-api.platform.hubla.com.br
  baseurl_source: declared
  description: Participants are the people with tickets to an event product. The listing returns the same data as the export of the event participants screen, filterable by acquisition type and by name, email or doc
  name: Hubla Participants API
  slug: hubla-participants-api
- baseURL: https://backend-bff-public-api.platform.hubla.com.br
  baseurl_source: declared
  description: 'A product is what you sell on Hubla, either a digital product or an event. List, create, read, update and delete your products here. A product carries no price, since prices belong to its offers, and '
  name: Hubla Products API
  slug: hubla-products-api
- baseURL: https://backend-bff-public-api.platform.hubla.com.br
  baseurl_source: declared
  description: A refund is a request from a customer to get back the payment of an invoice. List the refund requests on your sales, filtered by `status`, then accept a request or reject it with an optional `feedback
  name: Hubla Refunds API
  slug: hubla-refunds-api
- baseURL: https://backend-bff-public-api.platform.hubla.com.br
  baseurl_source: declared
  description: 'Smart installments split the payment of a purchase into installments, charged by card, Pix or boleto, or used to recover a sale. List your smart installments filtered by status, type, payment method, '
  name: Hubla Smart Installments API
  slug: hubla-smart-installments-api
- baseURL: https://backend-bff-public-api.platform.hubla.com.br
  baseurl_source: declared
  description: A subscription is the access of a customer to an offer, created by a purchase (`one_time` or `recurring`) or granted for free, and measured in daily credits. Grant free access to an offer for a number
  name: Hubla Subscription API
  slug: hubla-subscription-api
artifact_total: 32
asyncapis:
- description: ''
  name: Hubla Webhooks
  slug: hubla-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/hubla/agentic-access/hubla-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hubla-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hubla/rate-limits/hubla-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hubla-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hubla/plans/hubla-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hubla-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hubla/rules/hubla-rules.yml
  title: ''
  type: Spectral
  url: rules/hubla-rules.yml
- group: design
  href: https://artifacts.apis.io/hubla/json-ld/hubla-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hubla-context.jsonld
- group: design
  href: https://artifacts.apis.io/hubla/vocabulary/hubla-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hubla-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hubla/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hubla/asyncapi/hubla-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hubla-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hubla/data-model/hubla-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hubla-data-model.yml
- group: design
  href: https://artifacts.apis.io/hubla/components/hubla-components.yml
  title: ''
  type: Components
  url: components/hubla-components.yml
- group: operate
  href: https://artifacts.apis.io/hubla/changelog/hubla-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hubla-changelog.yml
- group: design
  href: https://artifacts.apis.io/hubla/conventions/hubla-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hubla-conventions.yml
- group: design
  href: https://artifacts.apis.io/hubla/conventions/hubla-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hubla-conventions.yml
- group: start
  href: https://artifacts.apis.io/hubla/sandbox/hubla-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hubla-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/hubla/lifecycle/hubla-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hubla-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hubla/lifecycle/hubla-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hubla-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hubla/errors/hubla-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hubla-error-codes.yml
- group: design
  href: https://artifacts.apis.io/hubla/errors/hubla-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hubla-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hubla/conformance/hubla-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hubla-conformance.yml
- group: other
  href: https://artifacts.apis.io/hubla/overlays/hubla-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hubla-public-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/hubla/mcp/hubla-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hubla-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hubla/mcp/hubla-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hubla-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hubla/well-known/hubla-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hubla-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/hubla/well-known/hubla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hubla-well-known.yml
- group: other
  href: https://artifacts.apis.io/hubla/hosts/hubla-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hubla-hosts.yml
- group: build
  href: https://artifacts.apis.io/hubla/integrations/hubla-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hubla-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hubla/vendors/hubla-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hubla-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hubla/authentication/hubla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hubla-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hubla/security/hubla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hub.la
- group: docs
  title: ''
  type: Documentation
  url: https://hubla.gitbook.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://backend-bff-public-api.platform.hubla.com.br/swagger/v1
- group: operate
  title: ''
  type: Support
  url: https://help.hub.la/hc/pt-br
- group: company
  title: ''
  type: Blog
  url: https://lp.hubla.com.br/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.hub.la
- group: commercial
  title: ''
  type: Pricing
  url: https://lp.hubla.com.br/precos
- group: start
  title: ''
  type: SignUp
  url: https://app.hub.la/signup
- group: start
  title: ''
  type: Login
  url: https://app.hub.la/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lp.hubla.com.br/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lp.hubla.com.br/privacy-data-protection-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hub-la/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@vemdehubla
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/vemdehubla/
created: '2026-12-16'
description: Hubla is a Brazilian, Y Combinator-backed platform that it describes as AI-native infrastructure for entrepreneurs and service businesses to scale. It combines checkout and payments, a members area for content, WhatsApp and Telegram community group management through the Hubla Bot, analytics and AI agents. Developers can connect their own systems through a token-authenticated public REST API (products, offers, invoices, subscriptions, coupons, members), outbound webhooks for events such as approved sales and refunds, and a Hubla MCP server for AI assistants.
image: https://framerusercontent.com/images/ilUwsOR58XQ4i5JnHzFAk3adL7U.png
json_schemas:
- name: CreateCouponRequestDto
  property_count: 6
  slug: hubla-create-coupon-request-dto
- name: CreateOfferRequestDto
  property_count: 11
  slug: hubla-create-offer-request-dto
- name: EditOfferRequestDto
  property_count: 11
  slug: hubla-edit-offer-request-dto
- name: GetFinancialRatesResponseDto
  property_count: 15
  slug: hubla-get-financial-rates-response-dto
- name: InvoicePublicDto
  property_count: 31
  slug: hubla-invoice-public-dto
- name: PublicProductDto
  property_count: 12
  slug: hubla-public-product-dto
jsonld:
- class_count: 120
  name: Hubla Context
  property_count: 257
  slug: hubla-context
layout: provider
mcp_servers:
- description: Hubla's official hosted MCP server connects a Hubla account to an AI app (Claude, ChatGPT, Claude Code) so a creator can ask about sales and act on products, offers and coupons in natural language. Pe
  name: Hubla MCP
  slug: hubla-mcp
modified: '2026-12-16'
name: Hubla
nav: Providers
network: true
overview: 'Hubla publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Co Productions API, Coupons API, Financial API, and 10 more. Tagged areas include Company, Payments, Checkout, Creator Economy, and Membership.


  The Hubla catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Hubla''s developer surface includes changelog, sandbox, authentication, documentation, API reference, support, engineering blog, and 36 more developer resources.'
plans:
- name: Hubla Plans Pricing
  plan_count: 2
  slug: hubla-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: Hubla Rate Limits
  slug: hubla-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Hubla API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 4
  slug: hubla-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 19.5
      score: 23.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 55.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.04
  coverage:
    artifact_dirs: 29
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.9
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 43.6
    discoverability: 78.3
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Hubla Authentication
  slug: hubla-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Hubla Domain Security
  slug: hubla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: hubla-coupon-campaign
  slug: hubla-coupon-campaign
  url: https://artifacts.apis.io/hubla/skills/hubla-coupon-campaign.md
- name: hubla-launch-product-offer
  slug: hubla-launch-product-offer
  url: https://artifacts.apis.io/hubla/skills/hubla-launch-product-offer.md
- name: hubla-recover-abandoned-carts
  slug: hubla-recover-abandoned-carts
  url: https://artifacts.apis.io/hubla/skills/hubla-recover-abandoned-carts.md
- name: hubla-sales-and-financial-report
  slug: hubla-sales-and-financial-report
  url: https://artifacts.apis.io/hubla/skills/hubla-sales-and-financial-report.md
slug: hubla
tags:
- Company
- Payments
- Checkout
- Creator Economy
- Membership
- Subscription
- Webhook
- Brazil
website: https://hub.la
---
