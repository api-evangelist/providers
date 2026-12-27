---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://cdr.energymadeeasy.gov.au/agl/cds-au/v1
  baseurl_source: declared
  description: Data Holder Customer endpoints
  name: Australian Energy Regulator Data Holder Customers API
  phrasing_intents:
  - id: getCustomer
    intent: Get basic info on the authorised customer
    question: What basic information is available about the customer who authorised this session?
  - id: getCustomerDetail
    intent: Get detailed profile of the authorised customer
    question: Can I get the detailed customer record for the logged-in user, beyond the basic info?
  phrasing_ops: 2
  slug: aer-data-holder-customers-api
- baseURL: https://cdr.energymadeeasy.gov.au/agl/cds-au/v1
  baseurl_source: declared
  description: Data Holder Operations endpoints
  name: Australian Energy Regulator Data Holder Operations API
  phrasing_intents:
  - id: getStatus
    intent: Check the implementation health
    question: Is the data holder implementation healthy right now?
  - id: getOutages
    intent: List scheduled outages
    question: When is the data holder going to be down for scheduled maintenance?
  phrasing_ops: 2
  slug: aer-data-holder-operations-api
- baseURL: https://cdr.energymadeeasy.gov.au/agl/cds-au/v1
  baseurl_source: declared
  description: Distributed Energy Resource endpoints
  name: Australian Energy Regulator Distributed Energy Resources API
  phrasing_intents:
  - id: getElectricityDERForServicePoint
    intent: Get distributed energy data for one service point
    question: What solar and battery generation data is recorded for a single meter service point?
  - id: listElectricityDERBulk
    intent: Get DER data for all service points
    question: Can I get distributed energy resource data for every service point tied to a customer?
  - id: listElectricityDERForSpecificServicePoints
    intent: Get DER data for selected service points
    question: How do I request DER data for a specific list of service points?
  phrasing_ops: 3
  slug: aer-distributed-energy-resources-api
- baseURL: https://cdr.energymadeeasy.gov.au/agl/cds-au/v1
  baseurl_source: declared
  description: Electricity Service Point endpoints
  name: Australian Energy Regulator Electricity Service Points API
  phrasing_intents:
  - id: listElectricityServicePoints
    intent: List electricity service points
    question: Which electricity service points do I own?
  - id: getElectricityServicePointDetail
    intent: Get an electricity service point
    question: What standing information is held for one electricity service point?
  phrasing_ops: 2
  slug: aer-electricity-service-points-api
- baseURL: https://cdr.energymadeeasy.gov.au/agl/cds-au/v1
  baseurl_source: declared
  description: Electricity Usage endpoints
  name: Australian Energy Regulator Electricity Usage API
  phrasing_intents:
  - id: getElectricityServicePointUsage
    intent: Get electricity usage for one service point
    question: How much electricity did a single service point use last month?
  - id: listElectricityUsageBulk
    intent: Get electricity usage for all my service points
    question: What is my total electricity usage across every meter?
  - id: listElectricityUsageForServicePoints
    intent: Get electricity usage for specific service points
    question: How do I get usage for a list of meters in one request?
  phrasing_ops: 3
  slug: aer-electricity-usage-api
- baseURL: https://cdr.energymadeeasy.gov.au/agl/cds-au/v1
  baseurl_source: declared
  description: Energy Account Balance endpoints
  name: Australian Energy Regulator Energy Account Balances API
  phrasing_intents:
  - id: getEnergyAccountBalance
    intent: Get one energy account's balance
    question: What is the current balance of a single energy account?
  - id: listEnergyAccountBalancesBulk
    intent: Get current balances for all energy accounts
    question: How do I get the current balance for every energy account at once?
  - id: listEnergyAccountBalancesSpecificAccounts
    intent: Get balances for selected energy accounts
    question: How do I get the balances of a specific list of energy accounts?
  phrasing_ops: 3
  slug: aer-energy-account-balances-api
- baseURL: https://cdr.energymadeeasy.gov.au/agl/cds-au/v1
  baseurl_source: declared
  description: Energy Account Billing endpoints
  name: Australian Energy Regulator Energy Account Billing API
  phrasing_intents:
  - id: getEnergyAccountInvoices
    intent: List invoices for one energy account
    question: How do I see the invoices issued to a single energy account?
  - id: listEnergyAccountInvoicesBulk
    intent: List invoices for all energy accounts
    question: Can I get invoices for every energy account at once?
  - id: listEnergyInvoicesForSpecificAccounts
    intent: Get invoices for a list of energy accounts
    question: Can I fetch invoices for several energy accounts in one request?
  - id: getBillingForEnergyAccount
    intent: List billing transactions for one energy account
    question: How do I see the billing transactions for a single energy account?
  - id: listEnergyAccountBillingBulk
    intent: List billing transactions for all energy accounts
    question: Can I get billing transactions for every energy account at once?
  - id: listEnergyAccountBillingForSpecificAccounts
    intent: Get billing transactions for a list of energy accounts
    question: Can I fetch billing transactions for several energy accounts in one request?
  phrasing_ops: 6
  slug: aer-energy-account-billing-api
- baseURL: https://cdr.energymadeeasy.gov.au/agl/cds-au/v1
  baseurl_source: declared
  description: Energy Account endpoints
  name: Australian Energy Regulator Energy Accounts API
  phrasing_intents:
  - id: listEnergyAccounts
    intent: List energy accounts
    question: Which energy accounts does the customer have open or closed?
  - id: getEnergyAccountDetail
    intent: Get an energy account's details
    question: What are the full details of one energy account?
  - id: getEnergyAccountPaymentSchedule
    intent: Get an energy account's payment schedule
    question: What is the agreed payment schedule for an energy account?
  - id: getEnergyAccountConcessions
    intent: Get concessions on an energy account
    question: What concessions or arrangements apply to an energy account?
  phrasing_ops: 4
  slug: aer-energy-accounts-api
- baseURL: https://cdr.energymadeeasy.gov.au/agl/cds-au/v1
  baseurl_source: declared
  description: Energy Plan endpoints
  name: Australian Energy Regulator Energy Plans API
  phrasing_intents:
  - id: listEnergyPlans
    intent: List energy plans offered to the market
    question: What energy plans are currently on offer to customers?
  - id: getEnergyPlanDetail
    intent: Get details of one energy plan
    question: What are the details of a specific energy plan?
  phrasing_ops: 2
  slug: aer-energy-plans-api
artifact_total: 18
collections:
- collection_type: open
  name: CDR Energy API
  slug: open-cdr-energy-api
- collection_type: open
  name: CDR Common API
  slug: open-cds-common-api
common:
- group: auth
  href: https://artifacts.apis.io/aer/security/aer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aer.gov.au/
- group: company
  title: ''
  type: About
  url: https://www.aer.gov.au/about
- group: operate
  title: ''
  type: Contact
  url: https://www.aer.gov.au/about/contact-us
- group: docs
  title: ''
  type: Documentation
  url: https://www.aer.gov.au/energy-product-reference-data
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: start
  title: ''
  type: Registers
  url: https://www.aer.gov.au/industry/registers
- group: start
  title: ''
  type: Registers
  url: https://www.aer.gov.au/industry/registers/authorisations
- group: start
  title: ''
  type: DataPortal
  url: https://www.aer.gov.au/industry/registers/charts
- group: other
  title: ''
  type: Reports
  url: https://www.aer.gov.au/industry/wholesale/performance
- group: company
  title: ''
  type: Website
  url: https://www.energymadeeasy.gov.au/
- group: company
  title: ''
  type: Blog
  url: https://www.aer.gov.au/news
- group: other
  title: ''
  type: RSS
  url: https://www.aer.gov.au/rss.xml
- group: other
  title: ''
  type: Regulation
  url: https://www.cdr.gov.au/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.aer.gov.au/documents/fact-sheet-accessing-energy-product-reference-data
- group: operate
  title: ''
  type: Support
  url: https://www.aer.gov.au/about/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aer.gov.au/about/policies/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aer.gov.au/about/policies/disclaimer-copyright
- group: other
  title: ''
  type: Accessibility
  url: https://www.aer.gov.au/about/policies/accessibility
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aergovau/
- group: operate
  title: ''
  type: StatusPage
  url: https://cdr.energymadeeasy.gov.au/agl/cds-au/v1/discovery/status
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/includes/endpoint-version-schedule/index.html
- group: auth
  title: ''
  type: Security
  url: https://www.aer.gov.au/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/aer/well-known/aer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aer-security.txt
- group: agent
  href: https://artifacts.apis.io/aer/well-known/aer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aer-well-known.yml
- group: auth
  href: https://artifacts.apis.io/aer/security/aer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aer/authentication/aer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aer-authentication.yml
- group: design
  href: https://artifacts.apis.io/aer/conventions/aer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aer-conventions.yml
- group: design
  href: https://artifacts.apis.io/aer/errors/aer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aer/lifecycle/aer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aer-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/aer/rate-limits/aer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aer-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/aer/conformance/aer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aer-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aer/conformance/aer-conformance.yml
  title: ''
  type: Compliance
  url: conformance/aer-conformance.yml
- group: operate
  href: https://artifacts.apis.io/aer/changelog/aer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aer-changelog.yml
- group: design
  href: https://artifacts.apis.io/aer/data-model/aer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aer-data-model.yml
- group: agent
  href: https://artifacts.apis.io/aer/mcp/aer-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/aer-mcp.yml
- group: build
  href: https://artifacts.apis.io/aer/mcp/aer-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aer-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aer/llms/aer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aer-llms.txt
- group: other
  href: https://artifacts.apis.io/aer/overlays/aer-cdr-energy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aer-cdr-energy-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aer/overlays/aer-cds-common-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aer-cds-common-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/aer/openapi/_original/cds-common-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/cds-common-api-openapi.json
created: '2026-07-27'
description: 'The Australian Energy Regulator (AER) is the independent national economic regulator of Australia''s energy markets, established under the Competition and Consumer Act 2010 and operating alongside the ACCC. It sets network revenues and prices, enforces the National Electricity, Gas and Energy Retail Rules, monitors wholesale and retail market conduct, sets the Default Market Offer, keeps the public registers of authorised retailers and exemptions, and operates Energy Made Easy, the government price-comparison service. Its API posture is the strongest found among Australian energy regulators and it is genuinely implemented rather than merely mandated. The AER is a designated data holder under the Competition and Consumer (Consumer Data Right) Rules 2020 and it serves the Consumer Data Standards energy Product Reference Data endpoints — Get Generic Plans and Get Generic Plan Detail — anonymously, with no accreditation, no API key and no signup, returning live retail plan, tariff,
  fee, discount and eligibility data for the six jurisdictions that adopted the National Energy Customer Framework. Verified on 2026-07-27, 79 of the 84 energy data-holder brands in the ACCC CDR Register point their productBaseUri at the AER''s own host, cdr.energymadeeasy.gov.au, which makes the regulator the actual operator of the product-data API layer for nearly the whole Australian retail energy industry. The split matters: the AER''s open surface is product and tariff data only. It holds and exposes no individual consumer usage or billing data — the CDR consumer endpoints 404 on its host — because those flow from retailers as primary data holders and AEMO as the secondary data holder gateway, behind ACCC accreditation, OAuth2/OIDC and mTLS. The AER''s own market statistics, wholesale performance reporting and public registers are published as web pages, charts and document downloads, not as an API, and no developer., developers., api., docs. or data. subdomain resolves.'
image: https://www.aer.gov.au/sites/default/files/2023-08/logo-2x.png
layout: provider
modified: '2026-09-16'
name: Australian Energy Regulator
nav: Providers
network: true
overview: 'Australian Energy Regulator publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Data Holder Customers API, Data Holder Operations API, Distributed Energy Resources API, and 6 more. Tagged areas include Energy, Australia, Utilities, Electricity, and Gas.


  The Australian Energy Regulator catalog on APIs.io includes 1 Spectral governance ruleset.


  Australian Energy Regulator''s developer surface includes documentation, API reference, engineering blog, getting-started guide, support, authentication, changelog, and 35 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 3
  name: Australian Energy Regulator Rate Limits
  slug: aer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Australian Energy Regulator API Rules
  rule_count: 54
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 3
  slug: aer-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.05
      facet: regulatory
      mean: 13.2
      score: 26.9
      weight: 0.15
    base: 40.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.54
  coverage:
    artifact_dirs: 26
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 48.7
    developer_ergonomics: 34.3
    discoverability: 66.1
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 42.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aer/aer-2026-08-17T121411.png
security:
- kind: authentication
  name: Australian Energy Regulator Authentication
  slug: aer-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Australian Energy Regulator Domain Security
  slug: aer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Australian Energy Regulator Vulnerability Disclosure
  slug: aer-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Compare Australian retail energy plans
  slug: aer-compare-energy-plans
  url: https://artifacts.apis.io/aer/skills/aer-compare-energy-plans.md
- name: Sweep the national retail energy plan catalogue
  slug: aer-sweep-national-plan-catalogue
  url: https://artifacts.apis.io/aer/skills/aer-sweep-national-plan-catalogue.md
slug: aer
tags:
- Energy
- Australia
- Utilities
- Electricity
- Gas
- Energy Markets
- Consumer Data Right
- Retail Energy
- Regulations
- Government
- Open Data
- Smart Metering
website: https://www.aer.gov.au/
---
