---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Tillo Agentic Access
  operation_count: 12
  slug: tillo-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://app.tillo.io
  baseurl_source: declared
  description: Balance checking operations
  name: Tillo Balance API
  slug: tillo-balance-api
- baseURL: https://app.tillo.io
  baseurl_source: declared
  description: Brand catalog and information
  name: Tillo Brands API
  slug: tillo-brands-api
- baseURL: https://app.tillo.io
  baseurl_source: declared
  description: Digital gift card issuance
  name: Tillo Digital Cards API
  slug: tillo-digital-cards-api
- baseURL: https://app.tillo.io
  baseurl_source: declared
  description: Float account management
  name: Tillo Float API
  slug: tillo-float-api
- baseURL: https://app.tillo.io
  baseurl_source: declared
  description: Order management and status
  name: Tillo Orders API
  slug: tillo-orders-api
artifact_total: 41
asyncapis:
- description: ''
  name: Tillo Webhooks
  slug: tillo-webhooks
collections:
- collection_type: open
  name: Tillo Gift Card Balance API
  slug: open-tillo-balance-api
- collection_type: open
  name: Tillo Gift Card Balance Brands API
  slug: open-tillo-brands-api
- collection_type: open
  name: Tillo Gift Card Balance Digital Cards API
  slug: open-tillo-digital-cards-api
- collection_type: open
  name: Tillo Gift Card Balance Float API
  slug: open-tillo-float-api
- collection_type: open
  name: Tillo Gift Card API
  slug: open-tillo-gift-card
- collection_type: open
  name: Tillo Gift Card Balance Orders API
  slug: open-tillo-orders-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tillo.com/terms-conditions
- group: design
  href: https://artifacts.apis.io/tillo/rules/tillo-rules.yml
  title: ''
  type: Spectral
  url: rules/tillo-rules.yml
- group: design
  href: https://artifacts.apis.io/tillo/rules/tillo-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tillo-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tillo/json-ld/tillo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tillo-context.jsonld
- group: design
  href: https://artifacts.apis.io/tillo/vocabulary/tillo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tillo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tillo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tillo/asyncapi/tillo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tillo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tillo/data-model/tillo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tillo-data-model.yml
- group: design
  href: https://artifacts.apis.io/tillo/conventions/tillo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tillo-conventions.yml
- group: design
  href: https://artifacts.apis.io/tillo/conventions/tillo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tillo-conventions.yml
- group: design
  href: https://artifacts.apis.io/tillo/errors/tillo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tillo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tillo/conformance/tillo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tillo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tillo/well-known/tillo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tillo-well-known.yml
- group: other
  href: https://artifacts.apis.io/tillo/hosts/tillo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tillo-hosts.yml
- group: other
  href: https://artifacts.apis.io/tillo/vendors/tillo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tillo-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tillo.com/privacy-policy
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tillo/overview
- group: commercial
  href: https://artifacts.apis.io/tillo/plans/tillo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tillo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tillo/rate-limits/tillo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tillo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tillo/finops/tillo-finops.yml
  title: ''
  type: FinOps
  url: finops/tillo-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/tilloops/tillo/issues
- group: agent
  href: https://artifacts.apis.io/tillo/agentic-access/tillo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tillo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tillo/security/tillo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tillo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tillo/authentication/tillo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tillo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tillo
- group: company
  title: ''
  type: Website
  url: https://www.tillo.io/
- group: start
  title: ''
  type: Portal
  url: https://www.tillo.io/gift-card-api
- group: docs
  title: ''
  type: Documentation
  url: https://tillo.tech/v2_docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://tillo.tech/v2_docs/getting_started.html
- group: auth
  title: ''
  type: Authentication
  url: https://tillo.tech/v2_docs/authentication.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tilloops
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/tilloops/tillo
- group: company
  title: ''
  type: Blog
  url: https://www.tillo.io/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.tillo.io/contact
- group: build
  title: ''
  type: PostmanCollection
  url: https://api.tillo.tech/
- group: start
  title: ''
  type: Signup
  url: https://app.tillo.io/
- group: other
  title: ''
  type: UseCases
  url: https://www.tillo.io/
- group: build
  title: ''
  type: Integrations
  url: https://www.tillo.io/partners
created: '2025-02-08'
description: Tillo is an award‑winning gift‑card API platform that enables businesses to integrate and manage digital and physical gift‑card programs at scale. It connects merchants to thousands of global brands across dozens of markets and currencies, providing endpoints for card issuance, balance checks, float accounts, brand catalogs, and order management. The RESTful service uses HMAC‑SHA256 signatures for request authentication and supports both sandbox and production environments, helping developers build seamless reward and loyalty experiences for end‑users.
examples:
- key_count: 2
  name: Tillo Issuedigitalcard Example
  slug: tillo-issueDigitalCard-example
- key_count: 2
  name: Tillo Listbrands Example
  slug: tillo-listBrands-example
finops:
- has_sources: false
  method: generated
  name: Tillo Finops
  primary_unit: request
  service_category: API
  slug: tillo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tillo.png
json_schemas:
- name: AsyncOrderResponse
  property_count: 3
  slug: tillo-async-order-response
- name: BrandDetailResponse
  property_count: 2
  slug: tillo-brand-detail-response
- name: BrandListResponse
  property_count: 2
  slug: tillo-brand-list-response
- name: Tillo Brand
  property_count: 12
  slug: tillo-brand
- name: CheckBalanceRequest
  property_count: 5
  slug: tillo-check-balance-request
- name: CheckBalanceResponse
  property_count: 4
  slug: tillo-check-balance-response
- name: DigitalCardResponse
  property_count: 10
  slug: tillo-digital-card-response
- name: FloatBalanceResponse
  property_count: 2
  slug: tillo-float-balance-response
- name: GenericResponse
  property_count: 3
  slug: tillo-generic-response
- name: Tillo Gift Card
  property_count: 11
  slug: tillo-gift-card
- name: IssueCardRequest
  property_count: 8
  slug: tillo-issue-card-request
- name: OrderStatusResponse
  property_count: 6
  slug: tillo-order-status-response
- name: PaymentTransferRequest
  property_count: 2
  slug: tillo-payment-transfer-request
- name: StockResponse
  property_count: 2
  slug: tillo-stock-response
- name: TransferRequestsResponse
  property_count: 2
  slug: tillo-transfer-requests-response
json_structures:
- name: Tillo Brand Structure
  property_count: 0
  slug: tillo-brand-structure
jsonld:
- class_count: 15
  name: Tillo Context
  property_count: 0
  slug: tillo-context
layout: provider
modified: '2026-05-19'
name: Tillo
nav: Providers
network: true
overview: 'Tillo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Balance API, Brands API, Digital Cards API, and 2 more. Tagged areas include Finance, Gift Cards, Payments, Rewards, and Incentives.


  The Tillo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Tillo''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, signup flow, and 32 more developer resources.'
plans:
- name: Tillo Plans Pricing
  plan_count: 3
  slug: tillo-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Tillo Rate Limits
  slug: tillo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tillo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tillo-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Tillo API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 3
  slug: tillo-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 19.5
      score: 16.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.56
  coverage:
    artifact_dirs: 32
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 70.4
    developer_ergonomics: 50.6
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tillo/tillo-2026-06-20T195353.png
security:
- kind: authentication
  name: Tillo Authentication
  slug: tillo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tillo Domain Security
  slug: tillo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: tillo-float-transfer
  slug: tillo-float-transfer
  url: https://artifacts.apis.io/tillo/skills/tillo-float-transfer.md
- name: tillo-order-digital-card
  slug: tillo-order-digital-card
  url: https://artifacts.apis.io/tillo/skills/tillo-order-digital-card.md
slug: tillo
tags:
- Finance
- Gift Cards
- Payments
- Rewards
- Incentives
- Loyalty & Incentives
website: https://www.tillo.io/
---
