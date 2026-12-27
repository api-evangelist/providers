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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: HMRC UK Tax Authority Agentic Access
  operation_count: 5
  slug: hmrc-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- description: The HMRC Self Assessment APIs enable software to submit and manage self assessment tax returns, income sources, and tax calculations for individuals and sole traders under Making Tax Digital for Incom
  name: HMRC Self Assessment API
  slug: hmrc-self-assessment-api
- description: The HMRC PAYE APIs enable payroll software to submit employer payroll data, retrieve tax codes and employee records, and manage PAYE submissions for Real Time Information (RTI) reporting.
  name: HMRC PAYE (Pay As You Earn) API
  slug: hmrc-paye-api
- description: The HMRC Customs Declarations APIs enable customs software to submit import and export declarations, manage authorizations, and integrate with the UK Customs Declaration Service (CDS) for trade compli
  name: HMRC Customs Declarations API
  slug: hmrc-customs-declarations-api
- description: The HMRC Corporation Tax APIs enable accounting software to submit corporation tax returns, retrieve liabilities, manage payments, and access tax calculation data for UK businesses.
  name: HMRC Corporation Tax API
  slug: hmrc-corporation-tax-api
- baseURL: https://api.service.hmrc.gov.uk
  baseurl_source: declared
  description: VAT financial liabilities
  name: HMRC UK Tax Authority Liabilities API
  slug: hmrc-liabilities-api
- baseURL: https://api.service.hmrc.gov.uk
  baseurl_source: declared
  description: VAT return filing obligations
  name: HMRC UK Tax Authority Obligations API
  slug: hmrc-obligations-api
- baseURL: https://api.service.hmrc.gov.uk
  baseurl_source: declared
  description: VAT payments made to HMRC
  name: HMRC UK Tax Authority Payments API
  slug: hmrc-payments-api
- baseURL: https://api.service.hmrc.gov.uk
  baseurl_source: declared
  description: VAT return submission
  name: HMRC UK Tax Authority Returns API
  slug: hmrc-returns-api
artifact_total: 39
collections:
- collection_type: postman
  name: HMRC VAT (Making Tax Digital) Liabilities API
  slug: postman-hmrc-liabilities-api
- collection_type: postman
  name: HMRC VAT (Making Tax Digital) Liabilities Obligations API
  slug: postman-hmrc-obligations-api
- collection_type: postman
  name: HMRC VAT (Making Tax Digital) Liabilities Payments API
  slug: postman-hmrc-payments-api
- collection_type: postman
  name: HMRC VAT (Making Tax Digital) Liabilities Returns API
  slug: postman-hmrc-returns-api
- collection_type: open
  name: HMRC VAT (Making Tax Digital) Liabilities API
  slug: open-hmrc-liabilities-api
- collection_type: open
  name: HMRC VAT (Making Tax Digital) Liabilities Obligations API
  slug: open-hmrc-obligations-api
- collection_type: open
  name: HMRC VAT (Making Tax Digital) Liabilities Payments API
  slug: open-hmrc-payments-api
- collection_type: open
  name: HMRC VAT (Making Tax Digital) Liabilities Returns API
  slug: open-hmrc-returns-api
- collection_type: open
  name: HMRC VAT (Making Tax Digital) API
  slug: open-hmrc-vat-mtd
common:
- group: start
  title: ''
  type: SignUp
  url: https://www.gov.uk/guidance/registering-and-renewing-eu-domain-names-in-the-uk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gov.uk/help/privacy-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gov.uk/government/news/plans-announced-for-regional-growth-and-technology-centres
- group: company
  title: ''
  type: Newsroom
  url: https://www.gov.uk/world/mongolia/news
- group: commercial
  href: https://artifacts.apis.io/hmrc/plans/hmrc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hmrc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hmrc/rate-limits/hmrc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hmrc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hmrc/finops/hmrc-finops.yml
  title: ''
  type: FinOps
  url: finops/hmrc-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gov.uk/search/news-and-communications
- group: company
  title: ''
  type: BlogRSS
  url: https://www.gov.uk/search/news-and-communications.atom
- group: other
  href: https://artifacts.apis.io/hmrc/capabilities/hmrc-capability-edges.yml
  title: HMRC UK Tax Authority Business Capability Map
  type: CapabilityMap
  url: capabilities/hmrc-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hmrc-uk-tax-authority/overview
- group: agent
  href: https://artifacts.apis.io/hmrc/agentic-access/hmrc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hmrc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hmrc/security/hmrc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hmrc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hmrc/security/hmrc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hmrc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hmrc/authentication/hmrc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hmrc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hmrc/scopes/hmrc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hmrc-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hmrc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hmrc
- group: start
  title: ''
  type: Portal
  url: https://developer.service.hmrc.gov.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.service.hmrc.gov.uk/api-documentation/docs/api
- group: auth
  title: ''
  type: Authentication
  url: https://developer.service.hmrc.gov.uk/api-documentation/docs/authorisation
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.service.hmrc.gov.uk/api-documentation/docs/using-the-hub
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gov.uk/api-documentation/docs/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://api-platform-status.production.tax.service.gov.uk/
- group: operate
  title: ''
  type: Support
  url: https://developer.service.hmrc.gov.uk/
- group: company
  title: ''
  type: Website
  url: https://www.gov.uk/government/organisations/hm-revenue-customs
- group: docs
  href: https://artifacts.apis.io/hmrc/openapi/_original/hmrc-vat-mtd-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/hmrc-vat-mtd-openapi.yml
- group: docs
  href: https://artifacts.apis.io/hmrc/json-schema/hmrc-vat-return-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hmrc-vat-return-schema.json
- group: design
  href: https://artifacts.apis.io/hmrc/json-ld/hmrc-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/hmrc-context.jsonld
created: '2025'
description: HM Revenue and Customs (HMRC) provides over 115 APIs through the HMRC Developer Hub for UK tax compliance including Making Tax Digital for VAT and Income Tax, PAYE, customs declarations, corporation tax, and construction industry scheme. APIs use OAuth 2.0 and support both REST and XML protocols with a sandbox testing environment.
finops:
- has_sources: true
  method: generated
  name: HMRC UK Tax Authority Finops
  primary_unit: request
  service_category: Government / Tax
  slug: hmrc-finops
  template: false
json_schemas:
- name: Error
  property_count: 3
  slug: hmrc-error
- name: LiabilitiesResponse
  property_count: 1
  slug: hmrc-liabilitiesresponse
- name: Obligation
  property_count: 6
  slug: hmrc-obligation
- name: ObligationsResponse
  property_count: 1
  slug: hmrc-obligationsresponse
- name: PaymentsResponse
  property_count: 1
  slug: hmrc-paymentsresponse
- name: HMRC VAT Return
  property_count: 11
  slug: hmrc-vat-return
- name: VatLiability
  property_count: 5
  slug: hmrc-vatliability
- name: VatPayment
  property_count: 2
  slug: hmrc-vatpayment
- name: VatReturn
  property_count: 1
  slug: hmrc-vatreturn
- name: VatReturnConfirmation
  property_count: 4
  slug: hmrc-vatreturnconfirmation
- name: VatReturnRequest
  property_count: 11
  slug: hmrc-vatreturnrequest
json_structures:
- name: HMRC UK Tax Authority Structure
  property_count: 0
  slug: hmrc-structure
jsonld:
- class_count: 4
  name: Hmrc Context
  property_count: 21
  slug: hmrc-context
layout: provider
modified: '2026-10-06'
name: HMRC UK Tax Authority
nav: Providers
network: true
overview: 'HMRC UK Tax Authority publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Liabilities API, Obligations API, Payments API, and 5 more. Tagged areas include Government, Making Tax Digital, Regulatory, Tax, and United Kingdom.


  The HMRC UK Tax Authority catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HMRC UK Tax Authority''s developer surface includes signup flow, pricing, engineering blog, authentication, developer portal, documentation, getting-started guide, and 22 more developer resources.'
plans:
- name: HMRC UK Tax Authority Plans Pricing
  plan_count: 2
  slug: hmrc-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: HMRC UK Tax Authority Rate Limits
  slug: hmrc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: HMRC UK Tax Authority — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: hmrc-jsonschema-spectral-rules
scopes:
- name: HMRC UK Tax Authority Scopes
  scope_count: 2
  slug: hmrc-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.48
      facet: regulatory
      mean: 13.3
      score: 36.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.91
  coverage:
    artifact_dirs: 26
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 9.8
    contract_quality: 63.3
    developer_ergonomics: 57.0
    discoverability: 64.3
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hmrc/hmrc-2026-06-20T182805.png
security:
- kind: authentication
  name: HMRC UK Tax Authority Authentication
  slug: hmrc-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: HMRC UK Tax Authority Domain Security
  slug: hmrc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: HMRC UK Tax Authority Vulnerability Disclosure
  slug: hmrc-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: hmrc
tags:
- Government
- Making Tax Digital
- Regulatory
- Tax
- United Kingdom
website: https://www.gov.uk/government/organisations/hm-revenue-customs
---
