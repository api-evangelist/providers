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
  band_gated_from: agent-native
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: seQura Agentic Access
  operation_count: 60
  slug: sequra-agentic-access
  summary_line: 60 operations · 36 acting
api_count: 3
apis:
- description: seQura External checkout API flow (create an order, checkout metadata, provide identification data, wait for confirmation/screening, resend OTP) documented as guide pages in the ReadMe reference; no m
  name: seQura External Checkout API
  slug: sequra-external-checkout-api
- baseURL: https://simba.sequra.es
  baseurl_source: declared
  description: The API Accounts API from seQura, for api accounts.
  name: seQura API Accounts API
  slug: sequra-api-accounts-api
- baseURL: https://instore.sequrapi.com/
  baseurl_source: declared
  description: The Colonies API from seQura, for colonies.
  name: seQura Colonies API
  slug: sequra-colonies-api
- baseURL: https://simba.sequra.es
  baseurl_source: declared
  description: The DeliveryReports API from seQura, for deliveryreports.
  name: seQura Delivery Reports API
  slug: sequra-deliveryreports-api
- baseURL: https://simba.sequra.es/
  baseurl_source: declared
  description: The Disbursement API from seQura, for disbursement.
  name: seQura Disbursement API
  slug: sequra-disbursement-api
- baseURL: https://instore.sequrapi.com/
  baseurl_source: declared
  description: The Merchant Stores API from seQura, for merchant stores.
  name: seQura Merchant Stores API
  slug: sequra-merchant-stores-api
- baseURL: https://instore.sequrapi.com/
  baseurl_source: declared
  description: The Merchant Users API from seQura, for merchant users.
  name: seQura Merchant Users API
  slug: sequra-merchant-users-api
- baseURL: https://simba.sequra.es/
  baseurl_source: declared
  description: The Order Update API from seQura, for order update.
  name: seQura Order Update API
  slug: sequra-order-update-api
- baseURL: https://instore.sequrapi.com/
  baseurl_source: declared
  description: The Orders API from seQura, for orders.
  name: seQura Orders API
  slug: sequra-orders-api
- baseURL: https://simba.sequra.es
  baseurl_source: declared
  description: The Payment Methods API from seQura, for payment methods.
  name: seQura Payment Methods API
  slug: sequra-payment-methods-api
- baseURL: https://simba.sequra.es/
  baseurl_source: declared
  description: The Payment Receipts API from seQura, for payment receipts.
  name: seQura Payment Receipts API
  slug: sequra-payment-receipts-api
- baseURL: https://instore.sequrapi.com/
  baseurl_source: declared
  description: The Pre-Approvals API from seQura, for pre-approvals.
  name: seQura Pre Approvals API
  slug: sequra-pre-approvals-api
- baseURL: https://instore.sequrapi.com/
  baseurl_source: declared
  description: The Product Catalogue API from seQura, for product catalogue.
  name: seQura Product Catalogue API
  slug: sequra-product-catalogue-api
- baseURL: https://instore.sequrapi.com/
  baseurl_source: declared
  description: The Service Catalogue API from seQura, for service catalogue.
  name: seQura Service Catalogue API
  slug: sequra-service-catalogue-api
- baseURL: https://simba.sequra.es/
  baseurl_source: declared
  description: The Store Integrations API from seQura, for store integrations.
  name: seQura Store Integrations API
  slug: sequra-store-integrations-api
- baseURL: https://instore.sequrapi.com/
  baseurl_source: declared
  description: The Subscriptions API from seQura, for subscriptions.
  name: seQura Subscriptions API
  slug: sequra-subscriptions-api
artifact_total: 47
asyncapis:
- description: ''
  name: Sequra Webhooks
  slug: sequra-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/sequra/agentic-access/sequra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sequra-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sequra/rules/sequra-rules.yml
  title: ''
  type: Spectral
  url: rules/sequra-rules.yml
- group: design
  href: https://artifacts.apis.io/sequra/json-ld/sequra-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sequra-context.jsonld
- group: design
  href: https://artifacts.apis.io/sequra/vocabulary/sequra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sequra-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sequra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sequra/asyncapi/sequra-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sequra-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sequra/data-model/sequra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sequra-data-model.yml
- group: design
  href: https://artifacts.apis.io/sequra/components/sequra-components.yml
  title: ''
  type: Components
  url: components/sequra-components.yml
- group: operate
  href: https://artifacts.apis.io/sequra/changelog/sequra-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sequra-changelog.yml
- group: design
  href: https://artifacts.apis.io/sequra/conventions/sequra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sequra-conventions.yml
- group: start
  href: https://artifacts.apis.io/sequra/sandbox/sequra-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sequra-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/sequra/authentication/sequra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sequra-authentication.yml
- group: design
  href: https://artifacts.apis.io/sequra/errors/sequra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sequra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sequra/conformance/sequra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sequra-conformance.yml
- group: other
  href: https://artifacts.apis.io/sequra/overlays/sequra-checkout-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sequra-checkout-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sequra/llms/sequra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sequra-llms.txt
- group: build
  href: https://artifacts.apis.io/sequra/mcp/sequra-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sequra-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sequra/mcp/sequra-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sequra-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sequra/well-known/sequra-faqs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sequra-faqs-security.txt
- group: agent
  href: https://artifacts.apis.io/sequra/well-known/sequra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sequra-well-known.yml
- group: build
  href: https://artifacts.apis.io/sequra/integrations/sequra-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sequra-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/sequra/packages/sequra-packages.yml
  title: ''
  type: SDKs
  url: packages/sequra-packages.yml
- group: build
  href: https://artifacts.apis.io/sequra/packages/sequra-packages.yml
  title: ''
  type: Packages
  url: packages/sequra-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sequrapi.com/resources/quick_introduction_guide.pdf
- group: other
  href: https://artifacts.apis.io/sequra/hosts/sequra-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sequra-hosts.yml
- group: other
  href: https://artifacts.apis.io/sequra/vendors/sequra-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sequra-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sequra/security/sequra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sequra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sequra.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sequra.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sequra.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sequra.com/docs/getting-started-with-sequra
- group: operate
  title: ''
  type: HelpCenter
  url: https://faqs.sequra.com/en/
- group: operate
  title: ''
  type: Support
  url: https://www.sequra.com/en/shoppers/contact
- group: company
  title: ''
  type: Blog
  url: https://www.sequra.com/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sequra
- group: start
  title: ''
  type: SignUp
  url: https://www.sequra.com/en/sign-up
- group: start
  title: ''
  type: Login
  url: https://portal.sequra.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sequra.com/es/terminos-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sequra.com/en/legal-terms/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sequra/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.sequra.com/llms.txt
created: '2026-12-21'
description: seQura is a Barcelona-founded buy now, pay later (BNPL) and flexible payments provider for e-commerce and physical retail merchants in Southern Europe, letting shoppers split purchases into installments or pay later at checkout. Merchants integrate it through the seQura API and plugins for PrestaShop, WooCommerce, Magento, Shopify, Wix and BigCommerce, documented at docs.sequra.com.
image: https://cdn.prod.website-files.com/62b803c519da726951bd71c2/62b803c519da72c35fbd72a2_Logo.svg
json_schemas:
- name: delivery_report
  property_count: 1
  slug: sequra-delivery-report
- name: disbursement_list
  property_count: 0
  slug: sequra-disbursement-list
- name: disbursement
  property_count: 1
  slug: sequra-disbursement
- name: merchant_config_list
  property_count: 0
  slug: sequra-merchant-config-list
- name: order_patch
  property_count: 1
  slug: sequra-order-patch
- name: order
  property_count: 1
  slug: sequra-order
- name: order_solicitation
  property_count: 1
  slug: sequra-order-solicitation
- name: order_update
  property_count: 2
  slug: sequra-order-update
- name: persisted_cart
  property_count: 42
  slug: sequra-persisted-cart
- name: public_create_subscription_ancillary
  property_count: 7
  slug: sequra-public-create-subscription-ancillary
- name: public_create_subscription_material
  property_count: 12
  slug: sequra-public-create-subscription-material
- name: public_create_subscription_package
  property_count: 9
  slug: sequra-public-create-subscription-package
- name: public_create_subscription
  property_count: 18
  slug: sequra-public-create-subscription
- name: store_integration_request
  property_count: 1
  slug: sequra-store-integration-request
- name: subscription
  property_count: 39
  slug: sequra-subscription
- name: subscription_solicitation
  property_count: 1
  slug: sequra-subscription-solicitation
jsonld:
- class_count: 44
  name: Sequra Context
  property_count: 186
  slug: sequra-context
layout: provider
mcp_servers:
- description: 'seQura documents two official hosted (remote, Streamable HTTP) MCP servers that give merchants natural-language access to their orders and disbursements: seQura (Spain, the United Kingdom, Latin Ameri'
  name: seQura MCP Servers
  slug: sequra-mcp-servers
modified: '2026-12-24'
name: seQura
nav: Providers
network: true
overview: 'seQura publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including API Accounts API, Colonies API, Delivery Reports API, and 13 more. Tagged areas include Company, Payments, Buy Now Pay Later, Installments, and E-Commerce.


  The seQura catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  seQura''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 34 more developer resources.'
plans:
- name: seQura Plans Pricing
  plan_count: 0
  slug: sequra-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: seQura Rate Limits
  slug: sequra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: seQura API Rules
  rule_count: 47
  severity_counts:
    error: 28
    hint: 0
    info: 7
    warn: 12
  slug: sequra-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 19.5
      score: 24.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.61
  coverage:
    artifact_dirs: 30
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 77.3
    developer_ergonomics: 71.5
    discoverability: 81.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: seQura Authentication
  slug: sequra-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: seQura Domain Security
  slug: sequra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: sequra-manage-instore-catalogue
  slug: sequra-manage-instore-catalogue
  url: https://artifacts.apis.io/sequra/skills/sequra-manage-instore-catalogue.md
- name: sequra-manage-instore-stores-and-users
  slug: sequra-manage-instore-stores-and-users
  url: https://artifacts.apis.io/sequra/skills/sequra-manage-instore-stores-and-users.md
- name: sequra-manage-services
  slug: sequra-manage-services
  url: https://artifacts.apis.io/sequra/skills/sequra-manage-services.md
- name: sequra-merchant-stores-manage
  slug: sequra-merchant-stores-manage
  url: https://artifacts.apis.io/sequra/skills/sequra-merchant-stores-manage.md
- name: sequra-merchant-users-crud
  slug: sequra-merchant-users-crud
  url: https://artifacts.apis.io/sequra/skills/sequra-merchant-users-crud.md
- name: sequra-upload-items-catalogue
  slug: sequra-upload-items-catalogue
  url: https://artifacts.apis.io/sequra/skills/sequra-upload-items-catalogue.md
slug: sequra
tags:
- Company
- Payments
- Buy Now Pay Later
- Installments
- E-Commerce
- Fintech
- Checkout
website: https://www.sequra.com/en
---
