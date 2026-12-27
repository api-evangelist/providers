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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 12
apis:
- description: The Citi Accounts and Transactions API provides authorized third-party access to retail customer accounts, current and available balances, and transaction histories, enabling account-aggregation and p
  name: Citi Accounts and Transactions API
  slug: citi-accounts-transactions-api
- description: The Citi Money Movement API enables authorized payment initiation from Citi retail accounts, including domestic ACH, wire, and internal book transfers, on behalf of a consenting customer. It is one of
  name: Citi Money Movement API
  slug: citi-money-movement-api
- description: The Citi Authorize API handles the OAuth 2.0 authorization-code and customer-consent flows required for third-party applications to gain scoped access to a customer's Citi account data and to initiate
  name: Citi Authorize API
  slug: citi-authorize-api
- description: The Citi Customers API provides authorized access to retail customer profile information, including contact details and demographic data, for use in onboarding, personalization, and Know-Your-Customer
  name: Citi Customers API
  slug: citi-customers-api
- description: The Citi Onboarding API enables digital account opening, document submission, and KYC-driven origination workflows for onboarding new retail customers onto Citi products. It is one of the seven core p
  name: Citi Onboarding API
  slug: citi-onboarding-api
- description: The Citi Pay with Points API enables Citi cardholders to redeem ThankYou points and other rewards balances for purchases at merchant checkouts and inside partner applications. It is part of the Citi D
  name: Citi Pay with Points API
  slug: citi-pay-with-points-api
- description: The Citi Utilities API provides supporting reference data such as foreign-exchange rates, branch and ATM locators, and cut-off times used to support transactional workflows across Citi's retail and co
  name: Citi Utilities API
  slug: citi-utilities-api
- description: CitiConnect is the corporate treasury and trade integration channel within Citi's Treasury and Trade Solutions (TTS) business, exposing APIs for real-time payment initiation, payment status reporting,
  name: CitiConnect API
  slug: citiconnect-api
- description: The CitiConnect WorldLink Payment Services API delivers cross-border, multi-currency payment capabilities within the CitiConnect suite, including FX rate enquiry, FX deal booking, and cross-border pay
  name: CitiConnect WorldLink Payment Services API
  slug: citiconnect-worldlink-api
- description: The CitiConnect FX API provides real-time foreign-exchange information and execution for corporate treasury clients, supporting FX rate requests and the booking of FX contracts directly from ERP and T
  name: CitiConnect FX (Real-Time FX) API
  slug: citiconnect-fx-api
- description: The CitiConnect Statements and Reporting API delivers self-service reports, account statements, intraday and prior-day balance and transaction reporting, cut-off times, and proof-of-payment confirmati
  name: CitiConnect Statements and Reporting API
  slug: citiconnect-statements-reporting-api
- description: Citigroup's group-level institutional API platform (Citi Developer Experience / CitiConnect, from Treasury and Trade Solutions) that Citi Canada's corporate and institutional clients integrate with fo
  name: Citi Institutional (CitiConnect) API Platform
  slug: citi-institutional-citiconnect-api
artifact_total: 19
common:
- group: operate
  href: https://artifacts.apis.io/citigroup/lifecycle/citigroup-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/citigroup-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/citigroup/hosts/citigroup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citigroup-hosts.yml
- group: build
  href: https://artifacts.apis.io/citigroup/integrations/citigroup-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/citigroup-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/citigroup/vendors/citigroup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/citigroup-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.citigroup.com/global/news/article/2026/third-quarter-2026-earnings-call
- group: company
  title: ''
  type: Website
  url: https://www.citigroup.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.citi.com/
- group: start
  title: ''
  type: PartnerPortal
  url: https://partner.citi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://partner.citi.com/developers
- group: other
  title: ''
  type: APICatalog
  url: https://sandbox.developerhub.citi.com/api-catalog-list
- group: other
  title: ''
  type: CitiConnect
  url: https://www.citigroup.com/global/insights/citiconnect-api-portal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/citi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/citigroup
- group: company
  title: ''
  type: Blog
  url: https://www.citigroup.com/global/news
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.citigroup.com/global/investors
- group: auth
  href: https://artifacts.apis.io/citigroup/security/citigroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citigroup-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/citigroup/plans/citigroup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citigroup-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/citigroup/rate-limits/citigroup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/citigroup-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/citigroup/finops/citigroup-finops.yml
  title: ''
  type: FinOps
  url: finops/citigroup-finops.yml
- group: design
  href: https://artifacts.apis.io/citigroup/json-ld/citigroup-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/citigroup-context.jsonld
- group: design
  href: https://artifacts.apis.io/citigroup/rules/citigroup-rules.yml
  title: ''
  type: Spectral
  url: rules/citigroup-rules.yml
- group: auth
  href: https://artifacts.apis.io/citigroup/authentication/citigroup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/citigroup-authentication.yml
- group: design
  href: https://artifacts.apis.io/citigroup/conformance/citigroup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citigroup-conformance.yml
- group: design
  href: https://artifacts.apis.io/citigroup/lifecycle/citigroup-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/citigroup-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/citigroup/conventions/citigroup-conventions.yml
  title: ''
  type: Conventions
  url: conventions/citigroup-conventions.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.citi.com/apis/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://partner.citi.com/mcp
  - status: 200
    url: https://www.citigroup.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-23'
description: 'Citigroup (Citi) is a global, diversified money-center financial services holding company headquartered in New York City, serving consumers, corporations, governments, and institutions across roughly 90 countries. Citi exposes public API access through two distinct, voluntary developer surfaces. The retail Citi Developer Hub (developer.citi.com, now consolidated into the Citi Partner Portal at partner.citi.com) was one of the earliest bank open-banking programs, launched in 2016, and documents seven core API product families: Accounts, Authorize, Customers, Money Movement, Utilities, Onboarding, and Pay with Points, secured with OAuth 2.0 authorization-code and consent flows against a developer sandbox. The corporate surface is CitiConnect, part of Treasury and Trade Solutions (TTS), which has processed more than one billion API calls since 2017 and exposes real-time payments, cross-border WorldLink FX, statements and reporting, request-to-pay, proof-of-payment, and account-balance
  APIs across the full TTS footprint, integrated through ERP and TMS systems with OAuth 2.0 and mutual TLS. As a US institution Citi participates in voluntary open finance rather than a single mandated contract: it is a co-owner of the Akoya data-access network and shares consumer-permissioned data under emerging FDX / CFPB Section 1033 norms. No public downloadable OpenAPI, Swagger, SDK, or Postman artifacts are published; documentation is HTML and partner-gated, so entries below are documented humanURL references without harvested machine-readable specs.'
finops:
- has_sources: true
  method: generated
  name: Citigroup Finops
  primary_unit: ''
  service_category: Banking
  slug: citigroup-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/citigroup.png
jsonld:
- class_count: 17
  name: Citigroup Context
  property_count: 0
  slug: citigroup-context
layout: provider
modified: '2026-07-23'
name: Citigroup
nav: Providers
network: true
overview: 'Citigroup is listed with 12 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Financial Services, United States, Money Center Bank, and Open Banking.


  The Citigroup catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Citigroup''s developer surface includes documentation, engineering blog, authentication, and 23 more developer resources.'
plans:
- name: Citigroup Plans Pricing
  plan_count: 2
  slug: citigroup-plans-pricing
press:
- date: ''
  title: Introducing AI Agents
  url: https://www.citigroup.com/global/news/perspectives/2026/introducing-ai-agents-next-phase-citi-artificial-intelligence-journey
- date: ''
  title: How Citigroup Helps Employees Harness the Power of AI
  url: https://aimagazine.com/news/jane-fraser-on-how-citi-is-harnessing-ai
- date: ''
  title: Citi Wealth Unveils “Citi Sky” – An AI-Powered Member of ...
  url: https://www.citigroup.com/global/news/press-release/2026/citi-wealth-unveils-citi-sky-ai-powered-member-google-cloud-deepmind-technologies
- date: ''
  title: Citi is leveling up its AI game, according to a new memo ...
  url: https://www.facebook.com/techinsider/posts/citi-is-leveling-up-its-ai-game-according-to-a-new-memo-sent-wednesday-and-viewe/1093504075982401/
- date: ''
  title: Citi eyes AI productivity gains as it consolidates data systems
  url: https://www.ciodive.com/news/citigroup-data-compliance-modernization-generative-ai/745683/
random_paper: 22
rate_limits:
- limit_count: 2
  name: Citigroup Rate Limits
  slug: citigroup-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Citigroup API Rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: citigroup-rules
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 20.4
      score: 15.5
      weight: 0.15
    base: 24.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.74
  coverage:
    artifact_dirs: 23
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 29.5
    contract_quality: 12.7
    developer_ergonomics: 32.6
    discoverability: 82.1
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/citigroup/citigroup-2026-06-20T174411.png
security:
- kind: authentication
  name: Citigroup Authentication
  slug: citigroup-authentication
  summary_line: oauth2/mutualTLS · 3 schemes
- kind: domain-security
  name: Citigroup Domain Security
  slug: citigroup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: citigroup
tags:
- Banking
- Financial Services
- United States
- Money Center Bank
- Open Banking
- Open Finance
- Treasury and Trade Solutions
- Citi Connect
- Payments
- Foreign Exchange
- Corporate Banking
- Fortune 100
- Canada
- Schedule II Bank
- Institutional Banking
- Treasury and Trade
website: https://www.citigroup.com
---
