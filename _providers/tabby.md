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
    agent_skills: verified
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
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Tabby Agentic Access
  operation_count: 19
  slug: tabby-agentic-access
  summary_line: 19 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.tabby.ai
  baseurl_source: declared
  description: Checkout is a whole process of customer data collection and payment authorization.
  name: Tabby Checkout API
  phrasing_intents:
  - id: postCheckoutSession
    intent: Start a buy-now-pay-later checkout session
    question: How do I start a Tabby checkout for a shopper's order?
  - id: getCheckoutSession
    intent: Look up an existing checkout session
    question: How can I fetch a checkout session I already created to get its token?
  phrasing_ops: 2
  slug: tabby-checkout-api
- baseURL: https://api.tabby.ai
  baseurl_source: declared
  description: The Disputes API is designed to simplify the process of handling disputes and help merchants resolve issues with customer orders more efficiently. Merchants can use this API to retrieve a list of disp
  name: Tabby Disputes API
  phrasing_intents:
  - id: getDisputes
    intent: List recent disputes
    question: Which disputes have customers opened against my store recently?
  - id: getDispute
    intent: View the details of one dispute
    question: What are the full details of a single dispute I'm handling?
  - id: postDisputeProvideEvidence
    intent: Submit evidence for a dispute
    question: How do I respond when a dispute asks me for evidence?
  - id: postDisputesApprove
    intent: Accept disputes and refund the customers
    question: How do I accept a dispute and give the customer their money back?
  - id: postDisputesChallenge
    intent: Challenge a dispute with Tabby support
    question: Can I push back on a dispute I think is unfair and have support review it?
  - id: postUploadAttachment
    intent: Upload a file to use in a dispute
    question: How do I upload a receipt or delivery photo to use in a dispute?
  phrasing_ops: 6
  slug: tabby-disputes-api
- baseURL: https://api.tabby.ai
  baseurl_source: declared
  description: The core of tabby is a payments flow enabling you to handle payments at your webstore.
  name: Tabby Payments API
  phrasing_intents:
  - id: getPayment
    intent: Look up a payment with its captures and refunds
    question: What is the current status of a specific Tabby payment?
  - id: putPayment
    intent: Change a payment's order reference ID
    question: How do I change the order reference number attached to a payment?
  - id: postPaymentCapture
    intent: Capture an authorized payment
    question: How do I collect the money for an order once it ships?
  - id: postPaymentRefund
    intent: Refund a closed payment
    question: How do I refund a customer who returned their order?
  - id: closePayment
    intent: Close a payment as final
    question: How do I cancel a whole order so the customer gets back everything they paid?
  - id: getPayments
    intent: List my payments
    question: Which payments have I taken, newest first?
  phrasing_ops: 6
  slug: tabby-payments-api
- baseURL: https://api.tabby.ai
  baseurl_source: declared
  description: Manage webhook endpoints.
  name: Tabby Webhooks API
  phrasing_intents:
  - id: postWebhook
    intent: Register a webhook endpoint
    question: How do I get notified at my server when a payment changes?
  - id: getWebhooks
    intent: List registered webhooks
    question: Which webhooks have I registered for payment notifications?
  - id: getWebhook
    intent: View one webhook's settings
    question: What URL and header is a particular webhook configured with?
  - id: putWebhook
    intent: Change a webhook's URL or header
    question: How do I point an existing webhook at a new server URL?
  - id: deleteWebhook
    intent: Remove a webhook
    question: How do I stop notifications going to an old endpoint?
  phrasing_ops: 5
  slug: tabby-webhooks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Tabby Webhooks
  slug: tabby-webhooks
collections:
- collection_type: open
  name: Tabby API Reference
  slug: open-tabby-api
- collection_type: open
  name: Tabby API Reference Checkout API
  slug: open-tabby-checkout-api
- collection_type: open
  name: Tabby API Reference Checkout Disputes API
  slug: open-tabby-disputes-api
- collection_type: open
  name: Tabby API Reference Checkout Payments API
  slug: open-tabby-payments-api
- collection_type: open
  name: Tabby API Reference Checkout Webhooks API
  slug: open-tabby-webhooks-api
common:
- group: design
  href: https://artifacts.apis.io/tabby/rules/tabby-rules.yml
  title: ''
  type: Spectral
  url: rules/tabby-rules.yml
- group: design
  href: https://artifacts.apis.io/tabby/rules/tabby-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tabby-jsonschema-spectral-rules.yml
- group: other
  href: https://artifacts.apis.io/tabby/hosts/tabby-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tabby-hosts.yml
- group: build
  href: https://artifacts.apis.io/tabby/integrations/tabby-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tabby-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tabby/vendors/tabby-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tabby-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://tabby.ai/newsroom
- group: other
  href: https://artifacts.apis.io/tabby/capabilities/tabby-capability-edges.yml
  title: Tabby Business Capability Map
  type: CapabilityMap
  url: capabilities/tabby-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tabby/agentic-access/tabby-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tabby-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tabby/security/tabby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tabby-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tabby/authentication/tabby-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tabby-authentication.yml
- group: company
  title: Tabby
  type: Website
  url: https://tabby.ai
- group: company
  title: Tabby for Business
  type: Website
  url: https://tabby.ai/en-AE/business
- group: start
  title: Tabby Developer Docs
  type: Portal
  url: https://docs.tabby.ai
- group: docs
  title: API Reference
  type: Documentation
  url: https://docs.tabby.ai/api-reference/overview
- group: start
  title: Quick Start
  type: GettingStarted
  url: https://docs.tabby.ai/introduction/quick-start
- group: docs
  title: Tabby OpenAPI Specification
  type: OpenAPI
  url: https://docs.tabby.ai/openapi.yaml
- group: docs
  title: Testing Credentials
  type: Documentation
  url: https://docs.tabby.ai/testing-guidelines/testing-credentials
- group: docs
  title: Testing Checklist
  type: Documentation
  url: https://docs.tabby.ai/pay-in-4-custom-integration/full-testing-checklist
- group: docs
  title: Webhooks Integration Guide
  type: Documentation
  url: https://docs.tabby.ai/pay-in-4-custom-integration/webhooks
- group: docs
  title: Payment Statuses
  type: Documentation
  url: https://docs.tabby.ai/pay-in-4-custom-integration/payment-statuses
- group: build
  title: Tabby GitHub Organization
  type: GitHubOrganization
  url: https://github.com/tabby-ai
- group: build
  title: Tabby iOS SDK (Swift)
  type: SDKs
  url: https://github.com/tabby-ai/tabby-ios-sdk
- group: build
  title: Tabby Android SDK (Kotlin)
  type: SDKs
  url: https://github.com/tabby-ai/tabby-android-sdk
- group: build
  title: Tabby Flutter In-App SDK (Dart, MIT)
  type: SDKs
  url: https://github.com/tabby-ai/tabby_flutter_inapp_sdk
- group: build
  title: Tabby React Native Example
  type: SDKs
  url: https://github.com/tabby-ai/react-native-example
- group: build
  title: Tabby Magento 2 Checkout Plugin
  type: Plugin
  url: https://github.com/tabby-ai/m2-checkout
- group: build
  title: Tabby Magento 2 Payments Metamodule
  type: Plugin
  url: https://github.com/tabby-ai/m2-payments
- group: build
  title: Tabby Magento 2 Marketplace Feed
  type: Plugin
  url: https://github.com/tabby-ai/m2-feed
- group: build
  title: Tabby Magento 2 Additional Merchant ID
  type: Plugin
  url: https://github.com/tabby-ai/m2-sub
- group: build
  title: Tabby Odoo Payment Provider
  type: Plugin
  url: https://github.com/tabby-ai/odoo
- group: build
  title: Tabby Hijri Converter (TypeScript, MIT)
  type: SDKs
  url: https://github.com/tabby-ai/hijri-converter
- group: build
  title: Tabby Shopify Plugin
  type: Plugin
  url: https://docs.tabby.ai/e-commerce-platforms/shopify/shopify-plugin-installation
- group: build
  title: Tabby WooCommerce Plugin
  type: Plugin
  url: https://docs.tabby.ai/e-commerce-platforms/woocommerce
- group: build
  title: Tabby Salla Plugin
  type: Plugin
  url: https://docs.tabby.ai/e-commerce-platforms/salla
- group: build
  title: Tabby Zid Plugin
  type: Plugin
  url: https://docs.tabby.ai/e-commerce-platforms/zid
- group: build
  title: Tabby OpenCart Plugin
  type: Plugin
  url: https://docs.tabby.ai/e-commerce-platforms/opencart/opencart-plugin-installation
- group: build
  title: Tabby ExpandCart Plugin
  type: Plugin
  url: https://docs.tabby.ai/e-commerce-platforms/expandcart
- group: build
  title: Tabby Matjrah Plugin
  type: Plugin
  url: https://docs.tabby.ai/e-commerce-platforms/matjrah
- group: build
  title: Tabby Salesforce Plugin
  type: Plugin
  url: https://docs.tabby.ai/e-commerce-platforms/salesforce
- group: docs
  title: Tabby POS Integration
  type: Documentation
  url: https://docs.tabby.ai/offline-payment-methods/pos-integration
- group: docs
  title: Tabby Custom Payment Links
  type: Documentation
  url: https://docs.tabby.ai/offline-payment-methods/custom-payment-links
- group: docs
  title: Tabby Mobile SDK Docs
  type: Documentation
  url: https://docs.tabby.ai/pay-in-4-custom-integration/mobile-apps/sdk-all
- group: other
  title: Brand Assets
  type: Logos
  url: https://docs.tabby.ai/marketing/brand-assets
- group: company
  title: Tabby on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/tabbypay
- group: company
  title: Tabby on X
  type: Twitter
  url: https://twitter.com/paywithtabby
- group: company
  title: Tabby on Instagram
  type: Instagram
  url: https://www.instagram.com/tabby.uae
- group: company
  title: Tabby Newsroom
  type: Blog
  url: https://tabby.ai/en-AE/newsroom
- group: commercial
  title: Merchant Pricing FAQ
  type: Pricing
  url: https://tabby.ai/en-AE/help-business/about-tabby/pricing
- group: commercial
  href: https://artifacts.apis.io/tabby/plans/tabby-plans-pricing.yml
  title: Tabby Plans (API Commons Plans 0.1)
  type: Plans
  url: plans/tabby-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tabby/rate-limits/tabby-rate-limits.yml
  title: Tabby Rate Limits (API Commons Rate Limits 0.1)
  type: RateLimits
  url: rate-limits/tabby-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tabby/finops/tabby-finops.yml
  title: Tabby FinOps (FOCUS 1.3)
  type: FinOps
  url: finops/tabby-finops.yml
- group: design
  href: https://artifacts.apis.io/tabby/rules/tabby-rules.yml
  title: Tabby Spectral Ruleset
  type: SpectralRules
  url: rules/tabby-rules.yml
- group: design
  href: https://artifacts.apis.io/tabby/vocabulary/tabby-vocabulary.yml
  title: Tabby Vocabulary
  type: Vocabulary
  url: vocabulary/tabby-vocabulary.yml
- group: docs
  title: Tabby API Reference
  type: APIReference
  url: https://docs.tabby.ai/api-reference/overview
- group: operate
  title: Tabby Support Center
  type: Support
  url: https://support.tabby.ai/l/en
- group: start
  title: Tabby Merchant Dashboard Sign Up
  type: SignUp
  url: https://merchant.tabby.ai/signup
- group: commercial
  title: Merchant Terms and Conditions (B2B)
  type: TermsOfService
  url: https://tabby.ai/en-AE/legal/merchant-terms-and-conditions-b2b/latest
- group: commercial
  title: Tabby Privacy Policy
  type: PrivacyPolicy
  url: https://tabby.ai/en-AE/legal/privacy-policy/latest
- group: build
  title: Tabby Pay in 4 API Postman Collection
  type: Postman
  url: https://docs.tabby.ai/custom-api.json
- group: operate
  title: Tabby Status Page
  type: StatusPage
  url: https://www.tabby-status.com/
- group: docs
  title: Tabby docs for AI and LLMs
  type: Documentation
  url: https://docs.tabby.ai/introduction/ai-tools
- group: build
  href: https://artifacts.apis.io/tabby/packages/tabby-packages.yml
  title: Tabby Packages and SDKs
  type: Packages
  url: packages/tabby-packages.yml
- group: build
  href: https://artifacts.apis.io/tabby/packages/tabby-packages.yml
  title: Tabby First-Party SDKs
  type: SDKs
  url: packages/tabby-packages.yml
- group: agent
  href: https://artifacts.apis.io/tabby/well-known/tabby-well-known.yml
  title: Tabby Well-Known Discovery Probe
  type: WellKnown
  url: well-known/tabby-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tabby/mcp/tabby-mcp.yml
  title: Tabby Docs MCP Server
  type: MCPServer
  url: mcp/tabby-mcp.yml
- group: build
  href: https://artifacts.apis.io/tabby/mcp/tabby-tool-crosswalk.yml
  title: Tabby MCP to OpenAPI Tool Crosswalk
  type: ToolCrosswalk
  url: mcp/tabby-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/tabby/a2a/tabby-a2a.yml
  title: Tabby A2A Agent Card
  type: AgentCard
  url: a2a/tabby-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tabby/llms/tabby-llms.txt
  title: Tabby llms.txt
  type: LLMsTxt
  url: llms/tabby-llms.txt
- group: agent
  href: https://artifacts.apis.io/tabby/skills/_index.yml
  title: Tabby Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tabby/conventions/tabby-conventions.yml
  title: Tabby API Conventions
  type: Conventions
  url: conventions/tabby-conventions.yml
- group: design
  href: https://artifacts.apis.io/tabby/conventions/tabby-conventions.yml
  title: Tabby Idempotency (reference_id on captures and refunds)
  type: Idempotency
  url: conventions/tabby-conventions.yml
- group: design
  href: https://artifacts.apis.io/tabby/errors/tabby-problem-types.yml
  title: Tabby Error Catalog
  type: ErrorCatalog
  url: errors/tabby-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tabby/lifecycle/tabby-lifecycle.yml
  title: Tabby API Lifecycle
  type: Lifecycle
  url: lifecycle/tabby-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tabby/conformance/tabby-conformance.yml
  title: Tabby Standards Conformance
  type: Conformance
  url: conformance/tabby-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tabby/conformance/tabby-conformance.yml
  title: Tabby Published Compliance and Regulatory Statements
  type: Compliance
  url: conformance/tabby-conformance.yml
- group: start
  href: https://artifacts.apis.io/tabby/sandbox/tabby-sandbox.yml
  title: Tabby Test Environment and Credentials
  type: Sandbox
  url: sandbox/tabby-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tabby/components/tabby-components.yml
  title: Tabby Embedded Components
  type: Components
  url: components/tabby-components.yml
- group: design
  href: https://artifacts.apis.io/tabby/data-model/tabby-data-model.yml
  title: Tabby Data Model
  type: DataModel
  url: data-model/tabby-data-model.yml
- group: design
  href: https://artifacts.apis.io/tabby/asyncapi/tabby-webhooks.yml
  title: Tabby Webhook Event Catalog
  type: Webhooks
  url: asyncapi/tabby-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/tabby/errors/tabby-decline-codes.yml
  title: Tabby Rejection Handling (no decline-code catalogue is published)
  type: Documentation
  url: errors/tabby-decline-codes.yml
- group: other
  href: https://artifacts.apis.io/tabby/overlays/tabby-checkout-api-overlay.yaml
  title: Tabby Checkout API Enrichment Overlay
  type: Overlay
  url: overlays/tabby-checkout-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tabby/overlays/tabby-payments-api-overlay.yaml
  title: Tabby Payments API Enrichment Overlay
  type: Overlay
  url: overlays/tabby-payments-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tabby/overlays/tabby-webhooks-api-overlay.yaml
  title: Tabby Webhooks API Enrichment Overlay
  type: Overlay
  url: overlays/tabby-webhooks-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tabby/overlays/tabby-disputes-api-overlay.yaml
  title: Tabby Disputes API Enrichment Overlay
  type: Overlay
  url: overlays/tabby-disputes-api-overlay.yaml
- group: operate
  title: ''
  type: Contact
  url: mailto:help@tabby.ai
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.tabby.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.tabby.ai/.well-known/skills/index.json
created: '2026-05-24'
description: Tabby is the MENA region's largest buy-now-pay-later (BNPL) provider, founded in 2019 by Hosam Arab (ex-Namshi) and Daniil Barkalov, originally in Dubai and now headquartered in Riyadh ahead of a planned IPO. Tabby reached a $3.3B valuation in a February 2025 Series E ($160M co-led by Blue Pool Capital and Hassana Investment Company), making it the most valuable fintech in the Middle East, and reports 15M+ users, 40,000+ merchants, and $10B+ in annualized transaction volume across KSA, UAE, and Kuwait. The Tabby API powers split-purchase checkouts (Pay-in-4 interest-free, monthly plans up to 12 months), payment lifecycle management, webhooks, and dispute resolution, complemented by Tabby Card (Visa-enabled), Tabby Shop discovery, Tabby Care purchase protection, and the Tabby Plus loyalty programme. Public developer surface includes a versioned REST API across two regional hosts (api.tabby.ai for UAE/Kuwait, api.tabby.sa for KSA), an OpenAPI 3.1 specification, iOS / Android /
  Flutter / React Native SDKs, and certified Magento 2, Shopify, WooCommerce, Salla, Zid, OpenCart, ExpandCart, Matjrah, Salesforce, and Odoo plugins.
examples:
- key_count: 2
  name: Tabby Capture Payment Example
  slug: tabby-capture-payment-example
- key_count: 2
  name: Tabby Create Checkout Session Example
  slug: tabby-create-checkout-session-example
- key_count: 2
  name: Tabby Refund Payment Example
  slug: tabby-refund-payment-example
- key_count: 2
  name: Tabby Register Webhook Example
  slug: tabby-register-webhook-example
- key_count: 3
  name: Tabby Webhook Event Example
  slug: tabby-webhook-event-example
finops:
- has_sources: true
  method: derived
  name: Tabby Finops
  primary_unit: ''
  service_category: ''
  slug: tabby-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tabby.png
json_schemas:
- name: TabbyCapture
  property_count: 8
  slug: tabby-capture
- name: TabbyCheckoutSession
  property_count: 6
  slug: tabby-checkout-session
- name: TabbyDispute
  property_count: 11
  slug: tabby-dispute
- name: TabbyOrderItem
  property_count: 19
  slug: tabby-order-item
- name: TabbyPayment
  property_count: 14
  slug: tabby-payment
- name: TabbyRefund
  property_count: 6
  slug: tabby-refund
- name: TabbyWebhookEvent
  property_count: 10
  slug: tabby-webhook-event
jsonld:
- class_count: 29
  name: Tabby Context
  property_count: 5
  slug: tabby-context
layout: provider
mcp_servers:
- description: Tabby ships an official hosted MCP server over its documentation. It is documented at https://docs.tabby.ai/introduction/ai-tools with copy-paste Cursor and Claude Code configs, and answers tools/list
  name: Tabby Docs MCP Server
  slug: tabby-docs-mcp-server
modified: '2026-08-26'
name: Tabby
nav: Providers
network: true
overview: 'Tabby publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Checkout API, Disputes API, Payments API, and 1 more. Tagged areas include Buy Now Pay Later, Consumer Finance, E-Commerce, Fintech, and Installments.


  The Tabby catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Tabby''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, pricing, API reference, and 80 more developer resources.'
plans:
- name: Tabby Plans Pricing
  plan_count: 3
  slug: tabby-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: Tabby Rate Limits
  slug: tabby-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tabby — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tabby-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Tabby API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 3
  slug: tabby-rules
score:
  band: exemplar
  composite: 71.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.48
  coverage:
    artifact_dirs: 41
    catalog_earned: 87.0
    catalog_earned_first_party: 24.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 45.5
    contract_quality: 75.9
    developer_ergonomics: 90.7
    discoverability: 76.7
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 71.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tabby/tabby-2026-06-20T194846.png
security:
- kind: authentication
  name: Tabby Authentication
  slug: tabby-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tabby Domain Security
  slug: tabby-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: tabby-checkout-to-capture
  slug: tabby-checkout-to-capture
  url: https://artifacts.apis.io/tabby/skills/tabby-checkout-to-capture.md
- name: tabby-dispute-response
  slug: tabby-dispute-response
  url: https://artifacts.apis.io/tabby/skills/tabby-dispute-response.md
- name: tabby-integration
  slug: tabby-integration
  url: https://artifacts.apis.io/tabby/skills/tabby-integration.md
- name: tabby-refund-and-cancel
  slug: tabby-refund-and-cancel
  url: https://artifacts.apis.io/tabby/skills/tabby-refund-and-cancel.md
- name: tabby-webhook-intake
  slug: tabby-webhook-intake
  url: https://artifacts.apis.io/tabby/skills/tabby-webhook-intake.md
slug: tabby
tags:
- Buy Now Pay Later
- Consumer Finance
- E-Commerce
- Fintech
- Installments
- MENA
- Payments
- Saudi Arabia
- United Arab Emirates
- A2A
website: https://tabby.ai
---
