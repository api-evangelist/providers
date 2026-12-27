---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Developer portal for PAR Technology APIs and integrations.
  name: PAR Developer Portal
  slug: par-developer-portal
- baseURL: https://SERVER_NAME_GOES_HERE.punchh.com
  baseurl_source: declared
  description: The Auth API from PAR Technology — 5 operation(s) for auth.
  name: PAR Technology Auth API
  phrasing_intents:
  - id: post_api_auth_discounts_discountid
    intent: Redeem a discount code
    question: How do I redeem a discount code for a guest?
  - id: get_api_auth_redemptions_applicable_offers
    intent: List rewards a guest can redeem on an order
    question: Which rewards can a guest redeem for the items in their online order?
  - id: post_api_auth_redemptions_redemptionid
    intent: Redeem a gift card or rewards
    question: How do I redeem a gift card with a redemption code at a store?
  - id: put_api_auth_subscriptions_cancel
    intent: Cancel a subscription
    question: How do I cancel a guest's subscription?
  - id: get_api_auth_authid
    intent: Get a subscription's meta
    question: What meta data does a subscription have?
  - id: post_api_auth_authid
    intent: Check-in or redeem an authentication session
    question: How do I authenticate a guest at a store with a session?
  phrasing_ops: 6
  slug: par-technology-auth-api
- baseURL: https://SERVER_NAME_GOES_HERE.punchh.com
  baseurl_source: declared
  description: The Discounts API from PAR Technology — 3 operation(s) for discounts.
  name: PAR Technology Discounts API
  phrasing_intents:
  - id: get_api_apiid_discounts_active
    intent: Get the active discount basket
    question: Which discounts are currently active in the basket?
  - id: put_api_apiid_discounts_unlock
    intent: Unlock the discount basket
    question: How do I unlock the discount basket for a client?
  - id: delete_api_apiid_discounts_unselect
    intent: Remove selected discounts from the basket
    question: How do I remove discounts I no longer want from the basket?
  phrasing_ops: 3
  slug: par-technology-discounts-api
- baseURL: https://SERVER_NAME_GOES_HERE.punchh.com
  baseurl_source: declared
  description: The Pos API from PAR Technology — 7 operation(s) for pos.
  name: PAR Technology Pos API
  phrasing_intents:
  - id: delete_api_pos_batch_redemptions_redemptionref
    intent: Delete a batch redemption
    question: How do I remove a redemption from a batch redemption?
  - id: post_api_pos_discounts_discountid
    intent: Activate a POS discount
    question: How do I turn on a discount for a loyalty redemption?
  - id: get_api_pos_redemptions
    intent: List active redemptions
    question: Which redemptions are currently active?
  - id: delete_api_pos_redemptions_multiple_destroy
    intent: Delete several redemptions at once
    question: Can I remove multiple redemptions in one request?
  - id: post_api_pos_redemptions_redemptionid
    intent: Redeem a loyalty offer
    question: How do I redeem a loyalty offer on a receipt?
  - id: get_api_pos_users_find
    intent: Find a loyalty user (Redemptions 2.0)
    question: How do I find a loyalty user with the Redemptions 2.0 endpoint?
  - id: post_api_pos_users_find
    intent: Find a loyalty user by lookup field
    question: Can I find a loyalty user by email or phone?
  - id: post_api_pos_poid
    intent: Redeem offers on a batch redemption
    question: How do I redeem offers across a batch of redemptions?
  phrasing_ops: 8
  slug: par-technology-pos-api
- baseURL: https://SERVER_NAME_GOES_HERE.punchh.com
  baseurl_source: declared
  description: The Redemptions API from PAR Technology — 2 operation(s) for redemptions.
  name: PAR Technology Redemptions API
  phrasing_intents:
  - id: delete_api_apiid_redemptions
    intent: Delete a redemption
    question: How do I remove a redemption from a receipt?
  - id: post_api_apiid_redemptions_applicable_offers
    intent: List offers that apply to a receipt
    question: Which loyalty or promotional offers apply to a receipt?
  phrasing_ops: 2
  slug: par-technology-redemptions-api
artifact_total: 26
asyncapis:
- description: ''
  name: Par Technology Webhooks
  slug: par-technology-webhooks
common:
- group: other
  href: https://artifacts.apis.io/par-technology/capabilities/par-technology-capability-edges.yml
  title: PAR Technology Business Capability Map
  type: CapabilityMap
  url: capabilities/par-technology-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/par-technology/rules/par-technology-rules.yml
  title: ''
  type: Spectral
  url: rules/par-technology-rules.yml
- group: design
  href: https://artifacts.apis.io/par-technology/json-ld/par-technology-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/par-technology-context.jsonld
- group: design
  href: https://artifacts.apis.io/par-technology/vocabulary/par-technology-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/par-technology-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/par-technology/asyncapi/par-technology-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/par-technology-webhooks.yml
- group: design
  href: https://artifacts.apis.io/par-technology/data-model/par-technology-data-model.yml
  title: ''
  type: DataModel
  url: data-model/par-technology-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.partech.com/
- group: auth
  href: https://artifacts.apis.io/par-technology/authentication/par-technology-authentication.yml
  title: ''
  type: Authentication
  url: authentication/par-technology-authentication.yml
- group: design
  href: https://artifacts.apis.io/par-technology/conformance/par-technology-conformance.yml
  title: ''
  type: Conformance
  url: conformance/par-technology-conformance.yml
- group: agent
  href: https://artifacts.apis.io/par-technology/llms/par-technology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/par-technology-llms.txt
- group: agent
  href: https://artifacts.apis.io/par-technology/well-known/par-technology-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/par-technology-well-known.yml
- group: other
  href: https://artifacts.apis.io/par-technology/hosts/par-technology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/par-technology-hosts.yml
- group: other
  href: https://artifacts.apis.io/par-technology/vendors/par-technology-vendors.yml
  title: ''
  type: Vendors
  url: vendors/par-technology-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://partech.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://partech.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://partech.com/newsroom/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.partech.com/docs/dev-portal-developer-resources/getting-started/kiosk
- group: docs
  title: ''
  type: Documentation
  url: https://developers.partech.com/
- group: auth
  href: https://artifacts.apis.io/par-technology/security/par-technology-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/par-technology-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/par-technology/security/par-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/par-technology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://partech.com
- group: company
  title: ''
  type: Blog
  url: https://partech.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.partech.com
- group: operate
  title: ''
  type: Support
  url: https://support.partech.com
- group: company
  title: ''
  type: Blog
  url: https://partech.com/blog
- group: commercial
  href: https://artifacts.apis.io/par-technology/terms/par-technology-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/par-technology-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/par-technology/privacy/par-technology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/par-technology-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/par-technology/eligibility/par-technology-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/par-technology-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/par-technology/data-license/par-technology-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/par-technology-data-license.yml
coverage:
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://developers.partech.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: PAR Technology provides a comprehensive hospitality management platform offering solutions for restaurants, convenience stores, fuel retail, and loyalty programs. Their services include cloud POS, back‑office operations, guest engagement, digital experiences, payment services, and data‑driven insights, helping businesses streamline operations and enhance customer experiences across multiple channels.
image: https://partech.com/wp-content/uploads/2026/04/par-intelligence-demo.webp
json_schemas:
- name: DeleteApiApiidDiscountsUnselectRequest
  property_count: 3
  slug: par-technology-delete-api-apiid-discounts-unselect-request
- name: DeleteApiPosRedemptionsMultipleDestroyRequest
  property_count: 2
  slug: par-technology-delete-api-pos-redemptions-multiple-destroy-request
- name: GetApiApiidDiscountsActiveResponse
  property_count: 4
  slug: par-technology-get-api-apiid-discounts-active-response
- name: GetApiAuthRedemptionsApplicableOffersResponse
  property_count: 4
  slug: par-technology-get-api-auth-redemptions-applicable-offers-response
- name: GetApiPosUsersFindResponse
  property_count: 12
  slug: par-technology-get-api-pos-users-find-response
- name: PostApiApiidRedemptionsApplicableOffersRequest
  property_count: 8
  slug: par-technology-post-api-apiid-redemptions-applicable-offers-request
- name: PostApiAuthAuthidRequest
  property_count: 9
  slug: par-technology-post-api-auth-authid-request
- name: PostApiAuthAuthidResponse
  property_count: 3
  slug: par-technology-post-api-auth-authid-response
- name: PostApiAuthRedemptionsRedemptionidRequest
  property_count: 22
  slug: par-technology-post-api-auth-redemptions-redemptionid-request
- name: PostApiAuthRedemptionsRedemptionidResponse
  property_count: 9
  slug: par-technology-post-api-auth-redemptions-redemptionid-response
- name: PostApiPosPoidRequest
  property_count: 9
  slug: par-technology-post-api-pos-poid-request
- name: PostApiPosPoidResponse
  property_count: 9
  slug: par-technology-post-api-pos-poid-response
- name: PostApiPosRedemptionsRedemptionidRequest
  property_count: 7
  slug: par-technology-post-api-pos-redemptions-redemptionid-request
- name: PostApiPosRedemptionsRedemptionidResponse
  property_count: 3
  slug: par-technology-post-api-pos-redemptions-redemptionid-response
- name: PutApiApiidDiscountsUnlockRequest
  property_count: 2
  slug: par-technology-put-api-apiid-discounts-unlock-request
jsonld:
- class_count: 22
  name: Par Technology Context
  property_count: 57
  slug: par-technology-context
layout: provider
modified: '2026-10-13'
name: PAR Technology
nav: Providers
network: true
overview: 'PAR Technology is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Auth API, Discounts API, Pos API, and 2 more. Tagged areas include Company, Hospitality, Point-of-Sale, Loyalty, and Retail.


  The PAR Technology catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PAR Technology''s developer surface includes authentication, getting-started guide, documentation, engineering blog, support, and 24 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: PAR Technology API Rules
  rule_count: 12
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 0
  slug: par-technology-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 35.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.82
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 19.7
    contract_quality: 34.0
    developer_ergonomics: 39.5
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 38.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/par-technology/par-technology-2026-11-03T140923.png
security:
- kind: authentication
  name: PAR Technology Authentication
  slug: par-technology-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PAR Technology Domain Security
  slug: par-technology-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: PAR Technology Trust Center
  slug: par-technology-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: par-technology
tags:
- Company
- Hospitality
- Point-of-Sale
- Loyalty
- Retail
website: https://partech.com
---
