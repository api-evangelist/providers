---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Primer Agentic Access
  operation_count: 20
  slug: primer-agentic-access
  summary_line: 20 operations · 16 acting
api_count: 2
apis:
- baseURL: https://api.primer.io
  baseurl_source: declared
  description: The Client Session API API from Primer — 1 operation(s) for client session api.
  name: Primer Client Session API
  slug: primer-client-session-api-api
- baseURL: https://api.primer.io
  baseurl_source: declared
  description: The Dispute & Chargebacks Webhooks API from Primer — 2 operation(s) for dispute & chargebacks webhooks.
  name: Primer Dispute & Chargebacks Webhooks API
  slug: primer-dispute-chargebacks-webhooks-api
- baseURL: https://api.primer.io
  baseurl_source: declared
  description: The Payment Methods API API from Primer — 4 operation(s) for payment methods api.
  name: Primer Payment Methods API
  slug: primer-payment-methods-api-api
- baseURL: https://api.primer.io
  baseurl_source: declared
  description: The Payment Webhooks API from Primer — 2 operation(s) for payment webhooks.
  name: Primer Payment Webhooks API
  slug: primer-payment-webhooks-api
- baseURL: https://api.primer.io
  baseurl_source: declared
  description: The Payments API API from Primer — 8 operation(s) for payments api.
  name: Primer Payments API
  slug: primer-payments-api-api
artifact_total: 52
collections:
- collection_type: open
  name: Primer Client Session API API
  slug: open-primer-client-session-api-api
- collection_type: open
  name: Primer Client Session API Dispute & Chargebacks Webhooks API
  slug: open-primer-dispute-chargebacks-webhooks-api
- collection_type: open
  name: Primer Client Session API Payment Methods API API
  slug: open-primer-payment-methods-api-api
- collection_type: open
  name: Primer Client Session API Payment Webhooks API
  slug: open-primer-payment-webhooks-api
- collection_type: open
  name: Primer Client Session API Payments API API
  slug: open-primer-payments-api-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/primer/overview
- group: other
  href: https://artifacts.apis.io/primer/capabilities/primer-capability-edges.yml
  title: Primer Business Capability Map
  type: CapabilityMap
  url: capabilities/primer-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/primer/agentic-access/primer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/primer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/primer/security/primer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/primer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/primer/security/primer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/primer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/primer/security/primer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/primer/authentication/primer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/primer-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://primer.io/
- group: docs
  title: ''
  type: Documentation
  url: https://primer.io/docs/api-reference/get-started/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/primer-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/primerapi/
- group: other
  title: ''
  type: X
  url: https://x.com/primer_io
- group: company
  title: ''
  type: Blog
  url: https://primer.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://primer.io/blog/primer-launches-primer-for-growth
- group: operate
  title: ''
  type: StatusPage
  url: https://status.primer.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://primer.io/docs/changelogs/android-sdk
- group: commercial
  href: https://artifacts.apis.io/primer/plans/primer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/primer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/primer/rate-limits/primer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/primer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/primer/finops/primer-finops.yml
  title: ''
  type: FinOps
  url: finops/primer-finops.yml
- group: docs
  href: https://artifacts.apis.io/primer/json-schema/primer-clientsession.json
  title: ''
  type: JSONSchema
  url: json-schema/primer-clientsession.json
- group: docs
  href: https://artifacts.apis.io/primer/json-schema/primer-paymentcreation.json
  title: ''
  type: JSONSchema
  url: json-schema/primer-paymentcreation.json
- group: docs
  href: https://artifacts.apis.io/primer/json-schema/primer-payment.json
  title: ''
  type: JSONSchema
  url: json-schema/primer-payment.json
- group: docs
  href: https://artifacts.apis.io/primer/json-schema/primer-paymentrefund.json
  title: ''
  type: JSONSchema
  url: json-schema/primer-paymentrefund.json
- group: docs
  href: https://artifacts.apis.io/primer/json-schema/primer-paymentcapture.json
  title: ''
  type: JSONSchema
  url: json-schema/primer-paymentcapture.json
- group: design
  href: https://artifacts.apis.io/primer/vocabulary/primer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/primer-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/primer/json-ld/primer-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/primer-context.jsonld
created: 2026-06-12
description: Primer is a payment orchestration platform that enables merchants to build flexible payment flows across multiple processors through a single REST API integration. The platform provides intelligent routing, automatic fallback logic, fraud detection integrations, and a no-code Workflows builder for managing payment rules without engineering effort. Primer supports 60+ payment methods including cards, digital wallets, and regional alternatives such as iDEAL, Klarna, and Alipay. The platform delivers unified observability, reconciliation, and analytics across all connected payment providers, and processes billions of dollars monthly with 99.99% uptime.
examples:
- key_count: 1
  name: Primer Patch Client Session Response 400 Clientsessionvalidationerror
  slug: primer-patch-client-session-response-400-clientsessionvalidationerror
- key_count: 1
  name: Primer Patch Client Session Response 400 Metadatacontainsemptykey
  slug: primer-patch-client-session-response-400-metadatacontainsemptykey
- key_count: 1
  name: Primer Post Client Session Response 400 Clientsessionvalidationerror
  slug: primer-post-client-session-response-400-clientsessionvalidationerror
- key_count: 1
  name: Primer Post Client Session Response 400 Metadatacontainsemptykey
  slug: primer-post-client-session-response-400-metadatacontainsemptykey
- key_count: 1
  name: Primer Post Payments Id Adjust Authorization Response 400 Adjustauthorizationnoncardpayment
  slug: primer-post-payments-id-adjust-authorization-response-400-adjustauthorizationnoncardpayment
- key_count: 1
  name: Primer Post Payments Id Adjust Authorization Response 400 Adjustauthorizationnotsupported
  slug: primer-post-payments-id-adjust-authorization-response-400-adjustauthorizationnotsupported
- key_count: 1
  name: Primer Post Payments Id Adjust Authorization Response 400 Incorrectpaymentauthorizationtype
  slug: primer-post-payments-id-adjust-authorization-response-400-incorrectpaymentauthorizationtype
- key_count: 1
  name: Primer Post Payments Id Adjust Authorization Response 400 Paymentisnotauthorized
  slug: primer-post-payments-id-adjust-authorization-response-400-paymentisnotauthorized
- key_count: 1
  name: Primer Post Payments Id Authorize Response 400 Invalidpaymentstatus
  slug: primer-post-payments-id-authorize-response-400-invalidpaymentstatus
- key_count: 1
  name: Primer Post Payments Id Authorize Response 400 Merchantaccountconflict
  slug: primer-post-payments-id-authorize-response-400-merchantaccountconflict
- key_count: 1
  name: Primer Post Payments Id Authorize Response 400 Merchantaccountnotfound
  slug: primer-post-payments-id-authorize-response-400-merchantaccountnotfound
- key_count: 1
  name: Primer Post Payments Id Authorize Response 400 Paymentalreadyauthorized
  slug: primer-post-payments-id-authorize-response-400-paymentalreadyauthorized
- key_count: 1
  name: Primer Post Payments Id Capture Request Basic
  slug: primer-post-payments-id-capture-request-basic
- key_count: 2
  name: Primer Post Payments Id Capture Request Final Capture
  slug: primer-post-payments-id-capture-request-final-capture
- key_count: 2
  name: Primer Post Payments Id Capture Request Using Expand
  slug: primer-post-payments-id-capture-request-using-expand
- key_count: 2
  name: Primer Post Payments Id Capture Request Using Metadata
  slug: primer-post-payments-id-capture-request-using-metadata
- key_count: 0
  name: Primer Post Payments Id Refund Request Full Refund
  slug: primer-post-payments-id-refund-request-full-refund
- key_count: 1
  name: Primer Post Payments Id Refund Request Partial Refund With Transaction Event
  slug: primer-post-payments-id-refund-request-partial-refund-with-transaction-event
- key_count: 1
  name: Primer Post Payments Id Refund Request Partial Refund
  slug: primer-post-payments-id-refund-request-partial-refund
- key_count: 1
  name: Primer Post Payments Id Refund Request Using Expand
  slug: primer-post-payments-id-refund-request-using-expand
- key_count: 1
  name: Primer Post Payments Id Refund Response 409 Idempotencykeyalreadyexists
  slug: primer-post-payments-id-refund-response-409-idempotencykeyalreadyexists
- key_count: 1
  name: Primer Post Payments Id Refund Response 409 Paymentalreadyrefunded
  slug: primer-post-payments-id-refund-response-409-paymentalreadyrefunded
- key_count: 1
  name: Primer Post Payments Id Refund Response 422 Requestvalidationerror
  slug: primer-post-payments-id-refund-response-422-requestvalidationerror
- key_count: 1
  name: Primer Post Payments Id Refund Response 422 Unprocessablerefundamount
  slug: primer-post-payments-id-refund-response-422-unprocessablerefundamount
- key_count: 1
  name: Primer Post Payments Response 400 Genericerror
  slug: primer-post-payments-response-400-genericerror
- key_count: 1
  name: Primer Post Payments Response 400 Idempotencyerror
  slug: primer-post-payments-response-400-idempotencyerror
- key_count: 1
  name: Primer Post Payments Response 400 Metadatacontainsemptykey
  slug: primer-post-payments-response-400-metadatacontainsemptykey
finops:
- has_sources: false
  method: generated
  name: Primer Finops
  primary_unit: ''
  service_category: ''
  slug: primer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/primer.png
json_schemas:
- name: ClientSessionAPIRequest
  property_count: 8
  slug: primer-clientsession
- name: PaymentAPIResponse
  property_count: 18
  slug: primer-payment
- name: PaymentCaptureAPIRequest
  property_count: 5
  slug: primer-paymentcapture
- name: PaymentCreationAPIRequest
  property_count: 10
  slug: primer-paymentcreation
- name: PaymentRefundAPIRequest
  property_count: 5
  slug: primer-paymentrefund
jsonld:
- class_count: 16
  name: Primer Context
  property_count: 27
  slug: primer-context
layout: provider
modified: '2026-09-16'
name: Primer
nav: Providers
network: true
overview: 'Primer publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Client Session API, Dispute & Chargebacks Webhooks API, Payment Methods API, and 2 more. Tagged areas include Payments, Payment Orchestration, Payment Processing, Fintech, and Fraud Prevention.


  The Primer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Primer''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, and 21 more developer resources.'
plans:
- name: Primer Plans Pricing
  plan_count: 2
  slug: primer-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Primer Rate Limits
  slug: primer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Primer — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: primer-jsonschema-spectral-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 19.5
      score: 25.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 23.5
    contract_quality: 61.2
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 50.0
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/primer/primer-2026-06-20T192104.png
security:
- kind: authentication
  name: Primer Authentication
  slug: primer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Primer Domain Security
  slug: primer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Primer Vulnerability Disclosure
  slug: primer-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Primer Trust Center
  slug: primer-trust-center
  summary_line: SOC 2, ISO 27001
slug: primer
tags:
- Payments
- Payment Orchestration
- Payment Processing
- Fintech
- Fraud Prevention
- Smart Routing
- Checkout
- Payment Methods
- Reconciliation
- Webhook
website: https://primer.io/
---
