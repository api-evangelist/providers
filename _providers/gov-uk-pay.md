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
    event_surface_described: documented
    idempotency: verified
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
    pagination_ratio: paginated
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
  score: 40.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: GOV.UK Pay Agentic Access
  operation_count: 16
  slug: gov-uk-pay-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- baseURL: https://publicapi.payments.service.gov.uk/
  baseurl_source: declared
  description: The Agreements API from GOV.UK Pay — 3 operation(s) for agreements.
  name: GOV.UK Pay Agreements API
  slug: gov-uk-pay-agreements-api
- baseURL: https://publicapi.payments.service.gov.uk/
  baseurl_source: declared
  description: The Authorise card payments API from GOV.UK Pay — 1 operation(s) for authorise card payments.
  name: GOV.UK Pay Authorise card payments API
  slug: gov-uk-pay-authorise-card-payments-api
- baseURL: https://publicapi.payments.service.gov.uk/
  baseurl_source: declared
  description: The Card payments API from GOV.UK Pay — 5 operation(s) for card payments.
  name: GOV.UK Pay Card payments API
  slug: gov-uk-pay-card-payments-api
- baseURL: https://publicapi.payments.service.gov.uk/
  baseurl_source: declared
  description: The Disputes API from GOV.UK Pay — 1 operation(s) for disputes.
  name: GOV.UK Pay Disputes API
  slug: gov-uk-pay-disputes-api
- baseURL: https://publicapi.payments.service.gov.uk/
  baseurl_source: declared
  description: The Refunding card payments API from GOV.UK Pay — 3 operation(s) for refunding card payments.
  name: GOV.UK Pay Refunding card payments API
  slug: gov-uk-pay-refunding-card-payments-api
artifact_total: 67
collections:
- collection_type: open
  name: GOV.UK Pay Agreements API
  slug: open-gov-uk-pay-agreements-api
- collection_type: open
  name: GOV.UK Pay Agreements Authorise card payments API
  slug: open-gov-uk-pay-authorise-card-payments-api
- collection_type: open
  name: GOV.UK Pay Agreements Card payments API
  slug: open-gov-uk-pay-card-payments-api
- collection_type: open
  name: GOV.UK Pay Agreements Disputes API
  slug: open-gov-uk-pay-disputes-api
- collection_type: open
  name: GOV.UK Pay Agreements Refunding card payments API
  slug: open-gov-uk-pay-refunding-card-payments-api
common:
- group: other
  href: https://artifacts.apis.io/gov-uk-pay/capabilities/gov-uk-pay-capability-edges.yml
  title: GOV.UK Pay Business Capability Map
  type: CapabilityMap
  url: capabilities/gov-uk-pay-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/gov-uk-pay/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/gov-uk-pay/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gov-uk-pay/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/alphagov/pay-publicapi/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/alphagov/pay-publicapi/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/alphagov/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/alphagov/pay-publicapi/blob/master/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/alphagov/pay-publicapi/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/gov-uk-pay/agentic-access/gov-uk-pay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gov-uk-pay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gov-uk-pay/security/gov-uk-pay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gov-uk-pay-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gov-uk-pay/security/gov-uk-pay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gov-uk-pay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gov-uk-pay/authentication/gov-uk-pay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gov-uk-pay-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/gov-uk-pay/terms/gov-uk-pay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gov-uk-pay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gov-uk-pay/privacy/gov-uk-pay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gov-uk-pay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gov-uk-pay/compliance/gov-uk-pay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gov-uk-pay-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/gov-uk-pay/data-license/gov-uk-pay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gov-uk-pay-data-license.yml
created: '2026-06-13'
description: UK government digital payment service providing a REST API for accepting card payments, managing payment links, and processing refunds for government digital services. Built and operated by the Government Digital Service (GDS), GOV.UK Pay enables over 1,500 public sector organisations to take payments securely without managing their own PCI DSS compliance.
finops:
- has_sources: true
  method: derived
  name: Finops
  primary_unit: user
  service_category: ''
  slug: finops
  template: false
image: https://www.payments.service.gov.uk/assets/images/govuk-pay-logo.png
json_schemas:
- name: Address
  property_count: 5
  slug: Address
- name: Agreement
  property_count: 8
  slug: Agreement
- name: AgreementSearchResults
  property_count: 5
  slug: AgreementSearchResults
- name: AuthorisationRequest
  property_count: 5
  slug: AuthorisationRequest
- name: AuthorisationSummary
  property_count: 1
  slug: AuthorisationSummary
- name: CardDetails
  property_count: 8
  slug: CardDetails
- name: CardDetailsFromResponse
  property_count: 7
  slug: CardDetailsFromResponse
- name: CreateAgreementRequest
  property_count: 3
  slug: CreateAgreementRequest
- name: CreateCardPaymentRequest
  property_count: 14
  slug: CreateCardPaymentRequest
- name: CreatePaymentResult
  property_count: 18
  slug: CreatePaymentResult
- name: DisputeDetailForSearch
  property_count: 11
  slug: DisputeDetailForSearch
- name: DisputeLinksForSearch
  property_count: 1
  slug: DisputeLinksForSearch
- name: DisputesSearchResults
  property_count: 5
  slug: DisputesSearchResults
- name: EmbeddedRefunds
  property_count: 1
  slug: EmbeddedRefunds
- name: ErrorResponse
  property_count: 2
  slug: ErrorResponse
- name: Exemption
  property_count: 3
  slug: Exemption
- name: ExternalMetadata
  property_count: 1
  slug: ExternalMetadata
- name: Link
  property_count: 2
  slug: Link
- name: Outcome
  property_count: 1
  slug: Outcome
- name: PaymentDetailForSearch
  property_count: 27
  slug: PaymentDetailForSearch
- name: PaymentEvent
  property_count: 4
  slug: PaymentEvent
- name: PaymentEventLink
  property_count: 1
  slug: PaymentEventLink
- name: PaymentEvents
  property_count: 3
  slug: PaymentEvents
- name: PaymentInstrument
  property_count: 3
  slug: PaymentInstrument
- name: PaymentLinks
  property_count: 8
  slug: PaymentLinks
- name: PaymentLinksForEvents
  property_count: 1
  slug: PaymentLinksForEvents
- name: PaymentLinksForSearch
  property_count: 5
  slug: PaymentLinksForSearch
- name: PaymentRefundRequest
  property_count: 2
  slug: PaymentRefundRequest
- name: PaymentSearchResults
  property_count: 5
  slug: PaymentSearchResults
- name: PaymentSettlementSummary
  property_count: 3
  slug: PaymentSettlementSummary
- name: PaymentState
  property_count: 5
  slug: PaymentState
- name: PaymentWithAllLinks
  property_count: 27
  slug: PaymentWithAllLinks
- name: PostLink
  property_count: 4
  slug: PostLink
- name: PrefilledCardholderDetails
  property_count: 2
  slug: PrefilledCardholderDetails
- name: Refund
  property_count: 7
  slug: Refund
- name: RefundDetailForSearch
  property_count: 7
  slug: RefundDetailForSearch
- name: RefundForSearchResult
  property_count: 3
  slug: RefundForSearchResult
- name: RefundLinksForSearch
  property_count: 2
  slug: RefundLinksForSearch
- name: RefundSearchResults
  property_count: 5
  slug: RefundSearchResults
- name: RefundSettlementSummary
  property_count: 1
  slug: RefundSettlementSummary
- name: RefundSummary
  property_count: 3
  slug: RefundSummary
- name: RefundsResponse
  property_count: 2
  slug: RefundsResponse
- name: RequestError
  property_count: 4
  slug: RequestError
- name: SearchNavigationLinks
  property_count: 5
  slug: SearchNavigationLinks
- name: SettlementSummary
  property_count: 1
  slug: SettlementSummary
- name: ThreeDSecure
  property_count: 1
  slug: ThreeDSecure
jsonld:
- class_count: 0
  name: Api Context
  property_count: 0
  slug: api
- class_count: 0
  name: context Context
  property_count: 64
  slug: context
layout: provider
modified: '2026-06-13'
name: GOV.UK Pay
nav: Providers
network: true
overview: 'GOV.UK Pay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agreements API, Authorise card payments API, Card payments API, and 2 more. Tagged areas include Payments, Government, United Kingdom, Public Sector, and REST.


  The GOV.UK Pay catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  GOV.UK Pay''s developer surface includes authentication and 16 more developer resources.'
plans:
- name: GOV.UK Pay Price Estimates
  plan_count: 0
  slug: gov-uk-pay-price-estimates
- name: Plans
  plan_count: 6
  slug: plans
random_paper: 16
rate_limits:
- limit_count: 3
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: GOV.UK Pay — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: gov-uk-pay-jsonschema-spectral-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 19.5
      score: 19.0
      weight: 0.15
    - against: base
      contribution: 2.1
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.3
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.1
    catalog_earned_first_party: 0.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.1
    contract_governance: 9.8
    contract_quality: 56.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  open_source:
    applies: true
    score: 65.0
  previous_composite: 45.3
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
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gov-uk-pay/gov-uk-pay-2026-06-20T182258.png
security:
- kind: authentication
  name: GOV.UK Pay Authentication
  slug: gov-uk-pay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GOV.UK Pay Domain Security
  slug: gov-uk-pay-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: GOV.UK Pay Trust Center
  slug: gov-uk-pay-trust-center
  summary_line: PCI DSS
slug: gov-uk-pay
tags:
- Payments
- Government
- United Kingdom
- Public Sector
- REST
- PCI DSS
- Refunds
- Recurring Payments
- Webhook
---
