---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Plandalf Agentic Access
  operation_count: 32
  slug: plandalf-com-agentic-access
  summary_line: 32 operations · 21 acting
api_count: 1
apis:
- baseURL: https://admin.plandalf.dev/api
  baseurl_source: declared
  description: Report sales, refunds, credit notes and disputes from checkouts Plandalf does not render, so partners are paid commission on them.
  name: Plandalf Affiliate sales API
  slug: plandalf-com-affiliate-sales-api
- baseURL: https://admin.plandalf.dev/api
  baseurl_source: declared
  description: 'Checkout sessions: list and read them, or start one on your server and hand the customer a link that resumes it.'
  name: Plandalf Checkouts API
  slug: plandalf-com-checkouts-api
- baseURL: https://admin.plandalf.dev/api
  baseurl_source: declared
  description: Read a customer.
  name: Plandalf Customers API
  slug: plandalf-com-customers-api
- baseURL: https://admin.plandalf.dev/api
  baseurl_source: declared
  description: Push coupon codes from your own system so customers can redeem them at a Plandalf checkout.
  name: Plandalf Discounts API
  slug: plandalf-com-discounts-api
- baseURL: https://admin.plandalf.dev/api
  baseurl_source: declared
  description: Links between Plandalf prices and objects in your system, such as MemberPress memberships, with the drift between the two.
  name: Plandalf Links API
  slug: plandalf-com-links-api
- baseURL: https://admin.plandalf.dev/api
  baseurl_source: declared
  description: The organization's offers (checkouts), for picking which one sells a price.
  name: Plandalf Offers API
  slug: plandalf-com-offers-api
- baseURL: https://admin.plandalf.dev/api
  baseurl_source: declared
  description: The organization an API key belongs to.
  name: Plandalf Organization API
  slug: plandalf-com-organization-api
- baseURL: https://admin.plandalf.dev/api
  baseurl_source: declared
  description: Search the catalog's prices and push prices from your own system.
  name: Plandalf Prices API
  slug: plandalf-com-prices-api
- baseURL: https://admin.plandalf.dev/api
  baseurl_source: declared
  description: Push products from your own system into the Plandalf catalog.
  name: Plandalf Products API
  slug: plandalf-com-products-api
- baseURL: https://admin.plandalf.dev/api
  baseurl_source: declared
  description: 'For a site connected with OAuth (the WordPress plugin): read the connection, sign customer identities and disconnect.'
  name: Plandalf Site connection API
  slug: plandalf-com-site-connection-api
- baseURL: https://admin.plandalf.dev/api
  baseurl_source: declared
  description: Read and cancel subscriptions that Plandalf checkouts created.
  name: Plandalf Subscriptions API
  slug: plandalf-com-subscriptions-api
- baseURL: https://admin.plandalf.dev/api
  baseurl_source: declared
  description: Register the URLs Plandalf sends signed events to.
  name: Plandalf Webhook endpoints API
  slug: plandalf-com-webhook-endpoints-api
artifact_total: 35
common:
- group: agent
  href: https://artifacts.apis.io/plandalf-com/agentic-access/plandalf-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plandalf-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/plandalf-com/plans/plandalf-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plandalf-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plandalf-com/rules/plandalf-com-rules.yml
  title: ''
  type: Spectral
  url: rules/plandalf-com-rules.yml
- group: design
  href: https://artifacts.apis.io/plandalf-com/json-ld/plandalf-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plandalf-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/plandalf-com/vocabulary/plandalf-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plandalf-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/plandalf-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plandalf-com/data-model/plandalf-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plandalf-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/plandalf-com/components/plandalf-com-components.yml
  title: ''
  type: Components
  url: components/plandalf-com-components.yml
- group: operate
  href: https://artifacts.apis.io/plandalf-com/changelog/plandalf-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plandalf-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/plandalf-com/conventions/plandalf-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/plandalf-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/plandalf-com/conventions/plandalf-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plandalf-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/plandalf-com/sandbox/plandalf-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/plandalf-com-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://plandalf.com/security
- group: auth
  href: https://artifacts.apis.io/plandalf-com/scopes/plandalf-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plandalf-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/plandalf-com/lifecycle/plandalf-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/plandalf-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plandalf-com/lifecycle/plandalf-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plandalf-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plandalf-com/errors/plandalf-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plandalf-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plandalf-com/conformance/plandalf-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plandalf-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/plandalf-com/overlays/plandalf-com-agent-surfaces-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/plandalf-com-agent-surfaces-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/plandalf-com/llms/plandalf-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plandalf-com-llms.txt
- group: other
  href: https://artifacts.apis.io/plandalf-com/a2a/plandalf-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/plandalf-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/plandalf-com/mcp/plandalf-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/plandalf-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/plandalf-com/mcp/plandalf-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plandalf-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/plandalf-com/well-known/plandalf-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plandalf-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/plandalf-com/hosts/plandalf-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plandalf-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/plandalf-com/vendors/plandalf-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plandalf-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/plandalf-com/packages/plandalf-com-packages.yml
  title: ''
  type: SDKs
  url: packages/plandalf-com-packages.yml
- group: build
  href: https://artifacts.apis.io/plandalf-com/packages/plandalf-com-packages.yml
  title: ''
  type: Packages
  url: packages/plandalf-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://plandalf.com/products/automations/webhooks
- group: other
  title: ''
  type: Leadership
  url: https://plandalf.com/platforms/team
- group: auth
  href: https://artifacts.apis.io/plandalf-com/authentication/plandalf-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plandalf-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plandalf-com/security/plandalf-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plandalf-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/plandalf-com/security/plandalf-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plandalf-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plandalf.com
- group: docs
  title: ''
  type: Documentation
  url: https://plandalf.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://plandalf.com/docs/api/checkouts
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plandalf.com/platforms/sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://plandalf.com/docs/get-started/quick-start
- group: company
  title: ''
  type: Blog
  url: https://plandalf.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://plandalf.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://plandalf.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plandalf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plandalf.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plandalf.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://plandalf.com/security
- group: start
  title: ''
  type: SignUp
  url: https://plandalf.com/signup
created: '2026-12-24'
description: Plandalf helps sellers build checkout flows, run time-bound promotions, and automate work after purchase on their own site. It covers branded checkouts with order bumps, upsells and payment plans, deadline timers for subscribers, affiliate tracking, and post-purchase automations that send webhooks, emails or CRM updates. Payments run through the seller's own Stripe account; a REST API, React SDK and MCP server expose the same data to code and agents.
image: https://plandalf.com/og/generated/6f0b222c0b060286ab23f1bf9601e8b03949ecfedcfafbc8e24bb70d8b134e3e.jpg
json_schemas:
- name: AffiliateStoreDisputeRequest
  property_count: 9
  slug: plandalf-com-affiliate-store-dispute-request
- name: AffiliateStoreSaleRequest
  property_count: 13
  slug: plandalf-com-affiliate-store-sale-request
- name: CheckoutSession
  property_count: 19
  slug: plandalf-com-checkout-session
- name: CustomerApiResponse
  property_count: 9
  slug: plandalf-com-customer-api-response
- name: RefreshCatalogLinksRequest
  property_count: 7
  slug: plandalf-com-refresh-catalog-links-request
- name: StoreCatalogLinkRequest
  property_count: 9
  slug: plandalf-com-store-catalog-link-request
jsonld:
- class_count: 14
  name: Plandalf Com Context
  property_count: 58
  slug: plandalf-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at admin.plandalf.dev over streamable HTTP requiring OAuth; 21 tools listed.
  name: Plandalf MCP Server
  slug: com-plandalf-checkouts
modified: '2026-12-24'
name: Plandalf
nav: Providers
network: true
overview: 'Plandalf publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Affiliate sales API, Checkouts API, Customers API, and 9 more. Tagged areas include Checkout, Payments, Subscription, Promotions, and Affiliates.


  The Plandalf catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plandalf''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 39 more developer resources.'
plans:
- name: Plandalf Plans Pricing
  plan_count: 20
  slug: plandalf-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Plandalf Rate Limits
  slug: plandalf-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Plandalf API Rules
  rule_count: 54
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 5
  slug: plandalf-com-rules
scopes:
- name: Plandalf Scopes
  scope_count: 2
  slug: plandalf-com-scopes
  summary_line: 2 scopes · bearer token (not OAuth)
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 19.5
      score: 34.9
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 61.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.78
  coverage:
    artifact_dirs: 31
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 67.6
    developer_ergonomics: 66.9
    discoverability: 76.7
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Plandalf Authentication
  slug: plandalf-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Plandalf Domain Security
  slug: plandalf-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Plandalf Trust Center
  slug: plandalf-com-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 7
skills:
- name: build-a-product-catalog
  slug: plandalf-com-build-a-product-catalog
  url: https://artifacts.apis.io/plandalf-com/skills/plandalf-com-build-a-product-catalog.md
- name: cancel-a-subscription
  slug: plandalf-com-cancel-a-subscription
  url: https://artifacts.apis.io/plandalf-com/skills/plandalf-com-cancel-a-subscription.md
- name: connect-site-identity
  slug: plandalf-com-connect-site-identity
  url: https://artifacts.apis.io/plandalf-com/skills/plandalf-com-connect-site-identity.md
- name: create-a-checkout-session
  slug: plandalf-com-create-a-checkout-session
  url: https://artifacts.apis.io/plandalf-com/skills/plandalf-com-create-a-checkout-session.md
- name: report-affiliate-events
  slug: plandalf-com-report-affiliate-events
  url: https://artifacts.apis.io/plandalf-com/skills/plandalf-com-report-affiliate-events.md
- name: run-discount-codes
  slug: plandalf-com-run-discount-codes
  url: https://artifacts.apis.io/plandalf-com/skills/plandalf-com-run-discount-codes.md
- name: subscribe-to-webhook-events
  slug: plandalf-com-subscribe-to-webhook-events
  url: https://artifacts.apis.io/plandalf-com/skills/plandalf-com-subscribe-to-webhook-events.md
slug: plandalf-com
tags:
- Checkout
- Payments
- Subscription
- Promotions
- Affiliates
- Automation
- Webhook
- Stripe
website: https://plandalf.com
---
