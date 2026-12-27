---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: PSD2-compliant account information service (AIS) API for Spain. Allows authorized third parties to access customer payment account information including account lists, balances, transaction history, a
  name: BBVA Accounts PSD2 API
  slug: accounts-psd2
- description: PSD2-compliant payment initiation service (PIS) API for Spain. Allows authorized third parties to initiate payments on behalf of customers including SEPA transfers, immediate payments, Bank of Spain F
  name: BBVA Payments PSD2 API
  slug: payments-psd2
- description: 'Business payment processing API for Mexico enabling bulk payments, payroll disbursements, and supplier payments through BBVA Mexico''s banking infrastructure. Supports SPEI transfers and other Mexican '
  name: BBVA Mexico Business Payments API
  slug: mexico-business-payments
- description: Open data API providing access to BBVA branch and ATM location data. Available for Spain and Mexico, this API returns geolocation data, operating hours, services available, and accessibility informati
  name: BBVA Locations API
  slug: locations
artifact_total: 27
common:
- group: commercial
  href: https://artifacts.apis.io/bbva/plans/bbva-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bbva-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bbva/rate-limits/bbva-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bbva-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bbva/finops/bbva-finops.yml
  title: ''
  type: FinOps
  url: finops/bbva-finops.yml
- group: auth
  href: https://artifacts.apis.io/bbva/security/bbva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bbva-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BBVA
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bbva
- group: start
  title: ''
  type: Portal
  url: https://www.bbvaapimarket.com/en/
- group: company
  title: ''
  type: Website
  url: https://www.bbva.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bbvaapimarket.com/en/api-developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bbvaapimarket.com/en/api-developers/
- group: start
  title: ''
  type: Sandbox
  url: https://www.bbvaapimarket.com/en/api-developers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bbva.com/en/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bbva.com/en/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.bbvaapimarket.com/en/api-world/
- group: design
  href: https://artifacts.apis.io/bbva/rules/bbva-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/bbva-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bbva/vocabulary/bbva-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/bbva-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/bbva/json-ld/bbva-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bbva-context.jsonld
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/BBVA/apicheck/blob/8f455e8d3863c56ed75fc5d68df0a52830c7749b/tools-edge/oas-checker/spectral.yml
- group: commercial
  href: https://artifacts.apis.io/bbva/terms/bbva-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bbva-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bbva/eligibility/bbva-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bbva-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bbva/data-license/bbva-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bbva-data-license.yml
created: '2025-02-08'
description: BBVA is a multinational Spanish financial services group operating in over 30 countries. The BBVA API Market provides a comprehensive catalog of banking APIs covering accounts, payments, collections, financing, identity, and open data across Spain, Mexico, Latin America, and other global markets. BBVA is a recognized open banking leader offering PSD2-compliant APIs, treasury management solutions, and digital ecosystem integrations.
examples:
- key_count: 8
  name: Account Balance Example
  slug: account-balance-example
features:
- description: All European banking APIs are fully compliant with the PSD2 Payment Services Directive, including AIS and PIS services.
  name: PSD2 Compliance
- description: APIs available across 15+ countries including Spain, Mexico, Peru, Colombia, Argentina, Belgium, France, UK, Turkey, and USA.
  name: Multi-Country Coverage
- description: Multi-country treasury APIs for global enterprises to manage payments, collections, and cash positions.
  name: Treasury Management
- description: APIs enabling businesses to embed BBVA banking services into their own digital platforms and applications.
  name: Digital Ecosystems
- description: Developer sandbox environment for testing and validating API integrations before production deployment.
  name: Sandbox Environment
- description: Publicly accessible location and branch data APIs available without authentication for branch/ATM locators.
  name: Open Data APIs
finops:
- has_sources: false
  method: generated
  name: BBVA Finops
  primary_unit: request
  service_category: API
  slug: bbva-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bbva.png
integrations:
- description: Spanish payment gateway and PSD2 infrastructure through which BBVA PSD2 APIs are registered and deployed.
  name: Redsys
- description: Single Euro Payments Area integration for European payment transfers in Spain and EU markets.
  name: SEPA
- description: Mexican interbank payment system integration for Mexico business payment APIs.
  name: SPEI
- description: ERP integration for treasury management customers connecting SAP financial systems with BBVA APIs.
  name: SAP
jsonld:
- class_count: 0
  name: Bbva Context
  property_count: 10
  slug: bbva-context
layout: provider
modified: '2026-07-25'
name: BBVA
nav: Providers
network: true
overview: 'BBVA is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Financial Services, Open Banking, PSD2, and Spain.


  The BBVA catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  BBVA''s developer surface includes developer portal, documentation, getting-started guide, sandbox, engineering blog, and 16 more developer resources.'
plans:
- name: BBVA Plans Pricing
  plan_count: 3
  slug: bbva-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: BBVA Rate Limits
  slug: bbva-rate-limits
rules:
- authorship: provider
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: BBVA — apicheck rules
  rule_count: 23
  severity_counts:
    error: 9
    hint: 5
    info: 0
    warn: 9
  slug: bbva-apicheck-spectral-rules
- authorship: unmarked
  effective_rule_count: 6
  extends: []
  name: BBVA API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 3
  slug: bbva-spectral-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 20.4
      score: 9.5
      weight: 0.15
    base: 31.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 71.5
    catalog_earned_first_party: 18.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 68.2
    contract_quality: 12.7
    developer_ergonomics: 39.5
    discoverability: 62.5
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
    - latin-america
  previous_composite: 30.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bbva/bbva-2026-06-20T173058.png
security:
- kind: domain-security
  name: BBVA Domain Security
  slug: bbva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bbva
tags:
- Banking
- Financial Services
- Open Banking
- PSD2
- Spain
- Mexico
use_cases:
- description: Build personal finance and wealth management apps that aggregate BBVA account data across accounts.
  name: Account Aggregation
- description: Enable one-click checkout and payment initiation from customer bank accounts in Spain and other PSD2 markets.
  name: Payment Initiation
- description: Automate corporate treasury operations including bulk payments, collections, and cash management across BBVA markets.
  name: Treasury Automation
- description: Access transaction and account data to power credit scoring, risk analysis, and financial advisory services.
  name: Financial Data Analytics
- description: Integrate BBVA branch and ATM location data into customer-facing applications using the open locations API.
  name: Branch Locator
website: https://www.bbva.com/
---
