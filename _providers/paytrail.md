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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Paytrail Agentic Access
  operation_count: 18
  slug: paytrail-agentic-access
  summary_line: 18 operations · 14 acting
api_count: 1
apis:
- baseURL: https://services.paytrail.com
  baseurl_source: declared
  description: Request a payment report
  name: Paytrail payment reports API
  slug: paytrail-payment-reports-api
- baseURL: https://services.paytrail.com
  baseurl_source: declared
  description: Create, fetch or refund payments
  name: Paytrail Payments API
  slug: paytrail-payments-api
- baseURL: https://services.paytrail.com
  baseurl_source: declared
  description: The providers API from Paytrail — 2 operation(s) for providers.
  name: Paytrail Providers API
  slug: paytrail-providers-api
- baseURL: https://services.paytrail.com
  baseurl_source: declared
  description: List settlement IDs
  name: Paytrail Settlements API
  slug: paytrail-settlements-api
- baseURL: https://services.paytrail.com
  baseurl_source: declared
  description: Tokenize payment cards and issue payments on tokens
  name: Paytrail token payments API
  slug: paytrail-token-payments-api
artifact_total: 18
asyncapis:
- description: ''
  name: Paytrail Webhooks
  slug: paytrail-webhooks
common:
- group: other
  href: https://artifacts.apis.io/paytrail/capabilities/paytrail-capability-edges.yml
  title: Paytrail Business Capability Map
  type: CapabilityMap
  url: capabilities/paytrail-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paytrail.com/en/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paytrail.com/tietosuojaselosteet
- group: agent
  href: https://artifacts.apis.io/paytrail/agentic-access/paytrail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paytrail-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/paytrail/plans/paytrail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paytrail-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/paytrail/rules/paytrail-rules.yml
  title: ''
  type: Spectral
  url: rules/paytrail-rules.yml
- group: design
  href: https://artifacts.apis.io/paytrail/json-ld/paytrail-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paytrail-context.jsonld
- group: design
  href: https://artifacts.apis.io/paytrail/vocabulary/paytrail-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paytrail-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/paytrail/asyncapi/paytrail-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paytrail-webhooks.yml
- group: design
  href: https://artifacts.apis.io/paytrail/data-model/paytrail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paytrail-data-model.yml
- group: auth
  href: https://artifacts.apis.io/paytrail/authentication/paytrail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paytrail-authentication.yml
- group: design
  href: https://artifacts.apis.io/paytrail/errors/paytrail-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paytrail-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paytrail/conformance/paytrail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paytrail-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paytrail/llms/paytrail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paytrail-llms.txt
- group: agent
  href: https://artifacts.apis.io/paytrail/well-known/paytrail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paytrail-well-known.yml
- group: other
  href: https://artifacts.apis.io/paytrail/hosts/paytrail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paytrail-hosts.yml
- group: other
  href: https://artifacts.apis.io/paytrail/vendors/paytrail-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paytrail-vendors.yml
- group: build
  href: https://artifacts.apis.io/paytrail/packages/paytrail-packages.yml
  title: ''
  type: SDKs
  url: packages/paytrail-packages.yml
- group: build
  href: https://artifacts.apis.io/paytrail/packages/paytrail-packages.yml
  title: ''
  type: Packages
  url: packages/paytrail-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.paytrail.com/hc/fi
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paytrail.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.paytrail.com/en/news
- group: start
  title: ''
  type: Login
  url: https://www.paytrail.com/en/login
- group: company
  title: ''
  type: Blog
  url: https://www.paytrail.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.paytrail.com/omnichannel-kayttoonotto
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paytrail
- group: auth
  href: https://artifacts.apis.io/paytrail/security/paytrail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paytrail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paytrail.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paytrail.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paytrail.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.paytrail.com/
created: '2026-11-16'
description: Paytrail Oyj is a Finnish payment service provider offering a range of online and omnichannel payment solutions, including card payments, mobile payments, bank transfers, and installment options. Part of the Nexi/Nets group, Paytrail serves merchants with tools for integration, financing, and comprehensive payment management across web and physical stores.
image: https://www.paytrail.com/hubfs/Verkkosivukuvat%202025/Verkkosivukuvat%202025%20vaaka/5O9A1242.jpg
json_schemas:
- name: AddCardFormRequest
  property_count: 11
  slug: paytrail-add-card-form-request
- name: PaymentReportRequest
  property_count: 9
  slug: paytrail-payment-report-request
- name: PaymentRequestResponse
  property_count: 5
  slug: paytrail-payment-request-response
- name: PaymentRequest
  property_count: 16
  slug: paytrail-payment-request
- name: Payment
  property_count: 12
  slug: paytrail-payment
- name: TokenPaymentRequest
  property_count: 14
  slug: paytrail-token-payment-request
jsonld:
- class_count: 30
  name: Paytrail Context
  property_count: 119
  slug: paytrail-context
layout: provider
modified: '2026-11-16'
name: Paytrail
nav: Providers
network: true
overview: 'Paytrail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including payment reports API, Payments API, Providers API, and 2 more. Tagged areas include Payments, Fintech, E-Commerce, Omnichannel, and Finland.


  The Paytrail catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Paytrail''s developer surface includes authentication, support, engineering blog, getting-started guide, documentation, API reference, and 25 more developer resources.'
plans:
- name: Paytrail Plans Pricing
  plan_count: 4
  slug: paytrail-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Paytrail API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 7
  slug: paytrail-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.88
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 62.8
    discoverability: 85.7
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Paytrail Authentication
  slug: paytrail-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Paytrail Domain Security
  slug: paytrail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paytrail
tags:
- Payments
- Fintech
- E-Commerce
- Omnichannel
- Finland
website: https://paytrail.com/
---
