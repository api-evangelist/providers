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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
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
  score: 50.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: xPay Agentic Access
  operation_count: 36
  slug: xpay-agentic-access
  summary_line: 36 operations · 23 acting
api_count: 2
apis:
- baseURL: https://api.xpaycheckout.com
  baseurl_source: declared
  description: The Argus API from xPay, for argus.
  name: xPay Argus API
  slug: xpay-argus-api
- baseURL: https://api.xpaycheckout.com
  baseurl_source: declared
  description: The Balance API from xPay, for balance.
  name: xPay Balance API
  slug: xpay-balance-api
- baseURL: https://api.xpaycheckout.com
  baseurl_source: declared
  description: The Customer API from xPay, for customer.
  name: xPay Customer API
  slug: xpay-customer-api
- baseURL: https://api.xpaycheckout.com
  baseurl_source: declared
  description: The Link API from xPay, for link.
  name: xPay Link API
  slug: xpay-link-api
- baseURL: https://api.xpaycheckout.com
  baseurl_source: declared
  description: The Payment Method Token API from xPay, for payment method token.
  name: xPay Payment Method Token API
  slug: xpay-payment-method-token-api
- baseURL: https://api.xpaycheckout.com
  baseurl_source: declared
  description: The Payments API from xPay, for payments.
  name: xPay Payments API
  slug: xpay-payments-api
- baseURL: https://api.xpaycheckout.com
  baseurl_source: declared
  description: The Setup Method API from xPay, for setup method.
  name: xPay Setup Method API
  slug: xpay-setup-method-api
- baseURL: https://api.xpaycheckout.com
  baseurl_source: declared
  description: The Subscription API from xPay, for subscription.
  name: xPay Subscription API
  slug: xpay-subscription-api
- baseURL: https://api.xpaycheckout.com
  baseurl_source: declared
  description: The Webhook API from xPay, for webhook.
  name: xPay Webhook API
  slug: xpay-webhook-api
artifact_total: 28
asyncapis:
- description: ''
  name: Xpay Webhooks
  slug: xpay-webhooks
common:
- group: build
  href: https://artifacts.apis.io/xpay/mcp/xpay-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/xpay-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/xpay/mcp/xpay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xpay-mcp.yml
- group: agent
  href: https://artifacts.apis.io/xpay/agentic-access/xpay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xpay-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/xpay/rate-limits/xpay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xpay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xpay/plans/xpay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xpay-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xpay/rules/xpay-rules.yml
  title: ''
  type: Spectral
  url: rules/xpay-rules.yml
- group: design
  href: https://artifacts.apis.io/xpay/json-ld/xpay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xpay-context.jsonld
- group: design
  href: https://artifacts.apis.io/xpay/vocabulary/xpay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xpay-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xpay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xpay/asyncapi/xpay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xpay-webhooks.yml
- group: design
  href: https://artifacts.apis.io/xpay/data-model/xpay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xpay-data-model.yml
- group: design
  href: https://artifacts.apis.io/xpay/conventions/xpay-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/xpay-conventions.yml
- group: design
  href: https://artifacts.apis.io/xpay/conventions/xpay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xpay-conventions.yml
- group: start
  href: https://artifacts.apis.io/xpay/sandbox/xpay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/xpay-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/xpay/authentication/xpay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xpay-authentication.yml
- group: build
  href: https://artifacts.apis.io/xpay/errors/xpay-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/xpay-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/xpay/errors/xpay-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/xpay-error-codes.yml
- group: design
  href: https://artifacts.apis.io/xpay/errors/xpay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xpay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xpay/conformance/xpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xpay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xpay/llms/xpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xpay-llms.txt
- group: other
  href: https://artifacts.apis.io/xpay/a2a/xpay-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/xpay-a2a.yml
- group: agent
  href: https://artifacts.apis.io/xpay/well-known/xpay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xpay-well-known.yml
- group: other
  href: https://artifacts.apis.io/xpay/hosts/xpay-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xpay-hosts.yml
- group: build
  href: https://artifacts.apis.io/xpay/integrations/xpay-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/xpay-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/xpay/vendors/xpay-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xpay-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xpay/security/xpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xpaycheckout.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xpaycheckout.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.xpaycheckout.com/get-started/onboarding
- group: docs
  title: ''
  type: APIReference
  url: https://docs.xpaycheckout.com/developer-resources/getyourkeys
- group: company
  title: ''
  type: Blog
  url: https://www.xpaycheckout.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.xpaycheckout.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.xpaycheckout.com/user-register
- group: start
  title: ''
  type: Login
  url: https://app.xpaycheckout.com
- group: operate
  title: ''
  type: Support
  url: https://www.xpaycheckout.com/Contact-Us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xpaycheckout.com/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xpaycheckout.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.xpaycheckout.com/privacy-policy
created: '2026-12-24'
description: xPay (operated by Payport Inc, a Y Combinator W24 company) is an international payment gateway that lets businesses, particularly Indian merchants selling abroad, accept cross-border card, wallet and buy-now-pay-later payments in many currencies. Its REST API covers payment intents with manual capture, refunds and cancellations, global subscriptions with pause, retry and one-time charges, payment links, customers and tokenised payment methods via setup methods, payouts, Argus fraud blocking and webhook configuration, authenticated with HTTP Basic auth and backed by a cloned sandbox environment.
image: https://framerusercontent.com/images/t4iSZUIy4NE4hO3LLCMcDtAR0.jpg
json_schemas:
- name: create-intent
  property_count: 18
  slug: xpay-create-intent
- name: create-subscription
  property_count: 16
  slug: xpay-create-subscription
- name: generate-link
  property_count: 14
  slug: xpay-generate-link
- name: get-intent-details-response
  property_count: 17
  slug: xpay-get-intent-details-response
- name: get-subscription-response
  property_count: 16
  slug: xpay-get-subscription-response
- name: subscription-link
  property_count: 17
  slug: xpay-subscription-link
jsonld:
- class_count: 56
  name: Xpay Context
  property_count: 91
  slug: xpay-context
layout: provider
mcp_servers:
- description: Search and retrieve xPay documentation
  name: xPay Docs MCP
  slug: xpay-docs-mcp
modified: '2026-12-24'
name: xPay
nav: Providers
network: true
overview: 'xPay publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Argus API, Balance API, Customer API, and 6 more. Tagged areas include Payments, Payment Gateway, International Payments, Cross-Border Payments, and Subscription.


  The xPay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  xPay''s developer surface includes sandbox, authentication, documentation, getting-started guide, API reference, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: xPay Plans Pricing
  plan_count: 2
  slug: xpay-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: xPay Rate Limits
  slug: xpay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: xPay API Rules
  rule_count: 47
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 6
  slug: xpay-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 19.5
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.34
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 78.1
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 26.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: xPay Authentication
  slug: xpay-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: xPay Domain Security
  slug: xpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: xpay-accept-one-time-payment
  slug: xpay-accept-one-time-payment
  url: https://artifacts.apis.io/xpay/skills/xpay-accept-one-time-payment.md
- name: xpay-manage-subscription
  slug: xpay-manage-subscription
  url: https://artifacts.apis.io/xpay/skills/xpay-manage-subscription.md
- name: xpay
  slug: xpay-provider-skill
  url: https://artifacts.apis.io/xpay/skills/xpay-provider-skill.md
- name: xpay-save-and-charge-payment-method
  slug: xpay-save-and-charge-payment-method
  url: https://artifacts.apis.io/xpay/skills/xpay-save-and-charge-payment-method.md
slug: xpay
tags:
- Payments
- Payment Gateway
- International Payments
- Cross-Border Payments
- Subscription
- Payment Links
- PCI DSS
- Fintech
website: https://www.xpaycheckout.com/
---
