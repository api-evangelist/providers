---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 0
  name: Lune Agentic Access
  operation_count: 97
  slug: lune-agentic-access
  summary_line: 97 operations · 47 acting
api_count: 1
apis:
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: Get, create, update accounts.
  name: Lune Accounts API
  slug: lune-accounts-api
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: Get account analytics.
  name: Lune Analytics API
  slug: lune-analytics-api
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: A bundle portfolio is a preconfigured bundle selection managed by Lune.
  name: Lune Bundle portfolios API
  slug: lune-bundle-portfolios-api
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: Bundle selections define how an order is being split across a set of project bundles.
  name: Lune Bundle selections API
  slug: lune-bundle-selections-api
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: Get bundles.
  name: Lune Bundles API
  slug: lune-bundles-api
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: Get, create, update client accounts.
  name: Lune Client accounts API
  slug: lune-client-accounts-api
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: Estimate CO2 emissions (caused by shipping goods for example).
  name: Lune Emission estimates API
  slug: lune-emission-estimates-api
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: An emission factor is a coefficient which allows to convert activity data into GHG emissions.
  name: Lune Emission factors API
  slug: lune-emission-factors-api
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: Get a quote, create and fetch orders.
  name: Lune Orders API
  slug: lune-orders-api
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: Get payments.
  name: Lune Payments API
  slug: lune-payments-api
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: Get projects
  name: Lune Projects API
  slug: lune-projects-api
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: Ingest shipment data for emissions calculation.
  name: Lune Shipments API
  slug: lune-shipments-api
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: Share your impact via a public page.
  name: Lune Sustainability page API
  slug: lune-sustainability-page-api
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: Webhook request response example.
  name: Lune Webhook request API
  slug: lune-webhook-request-api
- baseURL: https://api.lune.co/v1
  baseurl_source: declared
  description: A way to get notified about order state changes.
  name: Lune Webhooks API
  slug: lune-webhooks-api
artifact_total: 59
common:
- group: other
  href: https://artifacts.apis.io/lune/capabilities/lune-capability-edges.yml
  title: Lune Business Capability Map
  type: CapabilityMap
  url: capabilities/lune-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lune/agentic-access/lune-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lune-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lune/rate-limits/lune-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lune-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lune/rules/lune-rules.yml
  title: ''
  type: Spectral
  url: rules/lune-rules.yml
- group: design
  href: https://artifacts.apis.io/lune/json-ld/lune-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lune-context.jsonld
- group: design
  href: https://artifacts.apis.io/lune/vocabulary/lune-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lune-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lune/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lune/data-model/lune-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lune-data-model.yml
- group: design
  href: https://artifacts.apis.io/lune/conventions/lune-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lune-conventions.yml
- group: design
  href: https://artifacts.apis.io/lune/conventions/lune-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lune-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lune/authentication/lune-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lune-authentication.yml
- group: design
  href: https://artifacts.apis.io/lune/errors/lune-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lune-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lune/conformance/lune-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lune-conformance.yml
- group: other
  href: https://artifacts.apis.io/lune/hosts/lune-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lune-hosts.yml
- group: other
  href: https://artifacts.apis.io/lune/vendors/lune-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lune-vendors.yml
- group: build
  href: https://artifacts.apis.io/lune/packages/lune-packages.yml
  title: ''
  type: SDKs
  url: packages/lune-packages.yml
- group: build
  href: https://artifacts.apis.io/lune/packages/lune-packages.yml
  title: ''
  type: Packages
  url: packages/lune-packages.yml
- group: auth
  href: https://artifacts.apis.io/lune/security/lune-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lune-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lune.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lune.co/
- group: company
  title: ''
  type: Blog
  url: https://lune.co/resource-hub
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lune.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lune.co/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lune
- group: commercial
  href: https://artifacts.apis.io/lune/terms/lune-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lune-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lune/privacy/lune-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lune-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lune/eligibility/lune-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lune-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lune/data-license/lune-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lune-data-license.yml
created: '2026-10-29'
description: Lune provides accurate, audit‑ready CO₂ emissions data for every shipment, covering data collection, calculation, reporting and reduction. Built for enterprise shippers and logistics providers, it validates and standardises supplier data to GLEC standards, enabling climate‑positive supply‑chain decisions.
image: https://lune.co/images/og/og-home.jpg
json_schemas:
- name: AccountPair
  property_count: 2
  slug: lune-account-pair
- name: Account
  property_count: 13
  slug: lune-account
- name: AggregatedAnalyticsByProperty
  property_count: 5
  slug: lune-aggregated-analytics-by-property
- name: BundlePortfolio
  property_count: 4
  slug: lune-bundle-portfolio
- name: Bundle
  property_count: 17
  slug: lune-bundle
- name: BundleSelectionRequest
  property_count: 0
  slug: lune-bundle-selection-request
- name: BundleSelection
  property_count: 0
  slug: lune-bundle-selection
- name: ClientAccount
  property_count: 13
  slug: lune-client-account
- name: CreateAccountRequest
  property_count: 5
  slug: lune-create-account-request
- name: CreateClientAccountRequest
  property_count: 6
  slug: lune-create-client-account-request
- name: CreateMultiLegShippingEstimateByFuelResponse
  property_count: 12
  slug: lune-create-multi-leg-shipping-estimate-by-fuel-response
- name: CreateOrderByEstimateRequest
  property_count: 5
  slug: lune-create-order-by-estimate-request
- name: CreateOrderByValueRequest
  property_count: 5
  slug: lune-create-order-by-value-request
- name: CreateWebhookRequest
  property_count: 2
  slug: lune-create-webhook-request
- name: EmissionFactorRegions
  property_count: 0
  slug: lune-emission-factor-regions
- name: MultiLegShippingEmissionEstimate
  property_count: 18
  slug: lune-multi-leg-shipping-emission-estimate
- name: Order by quantity
  property_count: 21
  slug: lune-order-by-quantity
- name: Order by value
  property_count: 21
  slug: lune-order-by-value
- name: OrderQuoteByQuantity
  property_count: 8
  slug: lune-order-quote-by-quantity
- name: OrderQuoteByValue
  property_count: 8
  slug: lune-order-quote-by-value
- name: PaginatedAccounts
  property_count: 3
  slug: lune-paginated-accounts
- name: PaginatedBundles
  property_count: 3
  slug: lune-paginated-bundles
- name: PaginatedClientAccounts
  property_count: 3
  slug: lune-paginated-client-accounts
- name: PaginatedEmissionFactors
  property_count: 3
  slug: lune-paginated-emission-factors
- name: PaginatedShipments
  property_count: 4
  slug: lune-paginated-shipments
- name: PartialUpdateAccountRequest
  property_count: 6
  slug: lune-partial-update-account-request
- name: Payment
  property_count: 0
  slug: lune-payment
- name: Project
  property_count: 39
  slug: lune-project
- name: PublicSustainabilityPage
  property_count: 8
  slug: lune-public-sustainability-page
- name: SetBundlePortfolioRequest
  property_count: 1
  slug: lune-set-bundle-portfolio-request
- name: UpdateAccountRequest
  property_count: 5
  slug: lune-update-account-request
- name: UpdateClientAccountRequest
  property_count: 6
  slug: lune-update-client-account-request
- name: UpdateWebhookRequest
  property_count: 3
  slug: lune-update-webhook-request
- name: UploadLogoResponse
  property_count: 1
  slug: lune-upload-logo-response
- name: WebhookFullSecret
  property_count: 7
  slug: lune-webhook-full-secret
- name: WebhookRequest
  property_count: 1
  slug: lune-webhook-request
- name: Webhook
  property_count: 7
  slug: lune-webhook
jsonld:
- class_count: 120
  name: Lune Context
  property_count: 232
  slug: lune-context
layout: provider
modified: '2026-10-29'
name: Lune
nav: Providers
network: true
overview: 'Lune publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Accounts API, Analytics API, Bundle portfolios API, and 12 more. Tagged areas include Logistics, Emissions, Carbon, Supply Chain, and Sustainability.


  The Lune catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lune''s developer surface includes authentication, documentation, engineering blog, and 25 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 1
  name: Lune Rate Limits
  slug: lune-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Lune API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 5
  slug: lune-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.44
  coverage:
    artifact_dirs: 34
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 43.5
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lune/lune-2026-11-03T135132.png
security:
- kind: authentication
  name: Lune Authentication
  slug: lune-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lune Domain Security
  slug: lune-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: get-account
  slug: lune-get-account
  url: https://artifacts.apis.io/lune/skills/lune-get-account.md
slug: lune
tags:
- Logistics
- Emissions
- Carbon
- Supply Chain
- Sustainability
website: https://lune.co/
---
