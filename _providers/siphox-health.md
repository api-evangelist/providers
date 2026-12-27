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
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: SiPhox Health Agentic Access
  operation_count: 40
  slug: siphox-health-agentic-access
  summary_line: 40 operations · 20 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://connect.siphoxhealth.com
  baseurl_source: declared
  description: Reference catalog of every available biomarker. Each entry includes identifiers, labels, unit, sex applicability, and category.
  name: SiPhox Health Biomarkers API
  slug: siphox-health-biomarkers-api
- baseURL: https://connect.siphoxhealth.com
  baseurl_source: declared
  description: List your prepaid credit balances for every kit type your business can order. The returned type identifier is the value to pass as `kit_types[].kitType` when creating orders.
  name: SiPhox Health Credits API
  slug: siphox-health-credits-api
- baseURL: https://connect.siphoxhealth.com
  baseurl_source: declared
  description: Create and look up the customers your kits and reports belong to. Attach additional health data to them — quiz responses, existing test results, or uploaded files. File uploads require the Uploads fea
  name: SiPhox Health Customers API
  slug: siphox-health-customers-api
- baseURL: https://connect.siphoxhealth.com
  baseurl_source: declared
  description: Track and manage individual kits. List kits with pagination, optional shipment tracking, and kit/sample status; validate that a kit ID belongs to your business; record the test taker's consent; and re
  name: SiPhox Health Kits API
  slug: siphox-health-kits-api
- baseURL: https://connect.siphoxhealth.com
  baseurl_source: declared
  description: Create kit orders for your recipients, singly or in bulk — large bulk uploads are processed asynchronously via a pollable job. Pay with prepaid credits or a saved payment method; orders that cannot be
  name: SiPhox Health Orders API
  slug: siphox-health-orders-api
- baseURL: https://connect.siphoxhealth.com
  baseurl_source: declared
  description: Open catalog lookups that need no API token — the SiPhox product and program catalog, and the health articles behind a given topic. These are rate limited per IP rather than per business, and return t
  name: SiPhox Health Public API
  slug: siphox-health-public-api-api
- baseURL: https://connect.siphoxhealth.com
  baseurl_source: declared
  description: 'Retrieve a customer''s full test report. Each report includes biomarker values with reference ranges and history, suggestions, wearable data, and collection and result dates. Any lab processing issues '
  name: SiPhox Health Reports API
  slug: siphox-health-reports-api
- baseURL: https://connect.siphoxhealth.com
  baseurl_source: declared
  description: 'Conversations between your customers and SAI (SiPhox AI). Send messages and create conversations through `POST /api/v1/sai/chats/{userId}`, and list, tag, annotate, or delete conversations. The older '
  name: SiPhox Health SAI Chats API
  slug: siphox-health-sai-chats-api
- baseURL: https://connect.siphoxhealth.com
  baseurl_source: declared
  description: Read and update your business's SAI configuration — preferred language, custom behavior instructions, and upsell instructions. You can also view the custom knowledge sources configured for your busine
  name: SiPhox Health SAI Settings API
  slug: siphox-health-sai-settings-api
- baseURL: https://connect.siphoxhealth.com
  baseurl_source: declared
  description: Manage the product offerings SAI can recommend to your customers. Offerings are supplied as a JSON string of offering objects; sending an empty string or empty array removes all offerings.
  name: SiPhox Health SAI Upsells API
  slug: siphox-health-sai-upsells-api
- baseURL: https://connect.siphoxhealth.com
  baseurl_source: declared
  description: Test your integration end-to-end without touching live data. Sandbox kits — created by placing orders with a sandbox API token — can be advanced to any lifecycle status or driven to named scenarios su
  name: SiPhox Health Sandbox API
  slug: siphox-health-sandbox-api
- baseURL: https://connect.siphoxhealth.com
  baseurl_source: declared
  description: Outbound webhooks sent by SiPhox to the URLs configured in your business settings (Admin Dashboard → Settings → Webhook URLs). Every request is a POST with a JSON body and an `X-Signature` header cont
  name: SiPhox Health Webhooks API
  slug: siphox-health-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Siphox Health Webhooks
  slug: siphox-health-webhooks
common:
- group: other
  title: ''
  type: Leadership
  url: https://siphoxhealth.com/leadership
- group: design
  href: https://artifacts.apis.io/siphox-health/asyncapi/siphox-health-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/siphox-health-webhooks.yml
- group: other
  href: https://artifacts.apis.io/siphox-health/overlays/siphox-health-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/siphox-health-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/siphox-health/agentic-access/siphox-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/siphox-health-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/siphox-health/rate-limits/siphox-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/siphox-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/siphox-health/plans/siphox-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/siphox-health-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/siphox-health/rules/siphox-health-rules.yml
  title: ''
  type: Spectral
  url: rules/siphox-health-rules.yml
- group: design
  href: https://artifacts.apis.io/siphox-health/json-ld/siphox-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/siphox-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/siphox-health/vocabulary/siphox-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/siphox-health-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/siphox-health/data-model/siphox-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/siphox-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/siphox-health/conventions/siphox-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/siphox-health-conventions.yml
- group: auth
  href: https://artifacts.apis.io/siphox-health/authentication/siphox-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/siphox-health-authentication.yml
- group: operate
  href: https://artifacts.apis.io/siphox-health/lifecycle/siphox-health-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/siphox-health-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.siphoxhealth.com/
- group: design
  href: https://artifacts.apis.io/siphox-health/lifecycle/siphox-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/siphox-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/siphox-health/errors/siphox-health-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/siphox-health-error-codes.yml
- group: design
  href: https://artifacts.apis.io/siphox-health/errors/siphox-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/siphox-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/siphox-health/conformance/siphox-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/siphox-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/siphox-health/llms/siphox-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/siphox-health-llms.txt
- group: other
  href: https://artifacts.apis.io/siphox-health/hosts/siphox-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/siphox-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/siphox-health/integrations/siphox-health-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/siphox-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/siphox-health/vendors/siphox-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/siphox-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/siphox-health/security/siphox-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siphox-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siphoxhealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.siphoxhealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.siphoxhealth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.siphoxhealth.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.siphoxhealth.com/get-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.siphoxhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://siphoxhealth.com/hub/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://siphoxhealth.com/panels
- group: start
  title: ''
  type: SignUp
  url: https://siphoxhealth.com/signup
- group: start
  title: ''
  type: Login
  url: https://siphoxhealth.com/login
- group: start
  title: ''
  type: Console
  url: https://admin.siphoxhealth.com/
- group: company
  title: ''
  type: Partners
  url: https://siphoxhealth.com/partner
- group: company
  title: ''
  type: Newsroom
  url: https://siphoxhealth.com/press
- group: operate
  title: ''
  type: FAQ
  url: https://siphoxhealth.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://siphoxhealth.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://siphoxhealth.com/policies/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://siphoxhealth.com/policies/privacy-policy
created: '2026-12-23'
description: 'SiPhox Health is a Y Combinator-backed at-home blood testing company: members collect a small blood sample at home, get lab-grade results across a broad biomarker panel from CLIA-certified labs, and receive personalized insights, wearable correlations and action plans. Its partner platform lets businesses offer co-branded or fully whitelabeled at-home blood testing, and the SiPhox Health API at connect.siphoxhealth.com lets partners order kits, register kits to customers, track the kit and sample lifecycle, pull biomarker reports, receive signed webhooks, test against a token-scoped sandbox, and drive Sai, the SiPhox AI health coach; a small token-free public API serves the product, biomarker and article catalog to AI assistants.'
image: https://siphoxhealth.com/images/OGimg.jpg
json_schemas:
- name: CreateOrderRequest
  property_count: 7
  slug: siphox-health-create-order-request
- name: CriticalResultContactWebhookPayload
  property_count: 2
  slug: siphox-health-critical-result-contact-webhook-payload
- name: KitUpdatedWebhookPayload
  property_count: 1
  slug: siphox-health-kit-updated-webhook-payload
- name: OrderWebhookPayload
  property_count: 1
  slug: siphox-health-order-webhook-payload
- name: Suggestion
  property_count: 5
  slug: siphox-health-suggestion
jsonld:
- class_count: 10
  name: Siphox Health Context
  property_count: 55
  slug: siphox-health-context
layout: provider
modified: '2026-12-23'
name: SiPhox Health
nav: Providers
network: true
overview: 'SiPhox Health publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Biomarkers API, Credits API, Customers API, and 9 more. Tagged areas include Company, Healthcare, Blood Testing, Diagnostics, and Lab Testing.


  The SiPhox Health catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SiPhox Health''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: SiPhox Health Plans Pricing
  plan_count: 3
  slug: siphox-health-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: SiPhox Health Rate Limits
  slug: siphox-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: SiPhox Health API Rules
  rule_count: 54
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 6
  slug: siphox-health-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 12.1
      score: 19.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 61.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.21
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 74.4
    developer_ergonomics: 62.8
    discoverability: 76.8
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: SiPhox Health Authentication
  slug: siphox-health-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SiPhox Health Domain Security
  slug: siphox-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: siphox-health
tags:
- Company
- Healthcare
- Blood Testing
- Diagnostics
- Lab Testing
- Biomarkers
- Digital Health
- Wearables
- White Label
- Webhook
website: https://siphoxhealth.com/
---
