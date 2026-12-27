---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    event_surface_described: verified
    idempotency: documented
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
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: ClearBank Agentic Access
  operation_count: 31
  slug: clearbank-agentic-access
  summary_line: 31 operations · 29 acting
api_count: 11
apis:
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The Accounts API from ClearBank — 2 operation(s) for accounts.
  name: ClearBank Accounts API
  slug: clearbank-accounts-api
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The CreateFxQuoteEndpoint API from ClearBank — 1 operation(s) for createfxquoteendpoint.
  name: ClearBank Create Fx Quote Endpoint API
  slug: clearbank-createfxquoteendpoint-api
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The Customer API from ClearBank — 6 operation(s) for customer.
  name: ClearBank Customer API
  slug: clearbank-customer-api
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The Customer Due Diligence API from ClearBank — 1 operation(s) for customer due diligence.
  name: ClearBank Customer Due Diligence API
  slug: clearbank-customer-due-diligence-api
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The ExternalCrossBorderCustomerPaymentsV4 API from ClearBank — 1 operation(s) for externalcrossbordercustomerpaymentsv4.
  name: ClearBank External Cross Border Customer Payments V4 API
  slug: clearbank-externalcrossbordercustomerpaymentsv4-api
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The ExternalCustomerPaymentsV6 API from ClearBank — 1 operation(s) for externalcustomerpaymentsv6.
  name: ClearBank External Customer Payments V6 API
  slug: clearbank-externalcustomerpaymentsv6-api
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The ExternalInstitutionPaymentsV6 API from ClearBank — 1 operation(s) for externalinstitutionpaymentsv6.
  name: ClearBank External Institution Payments V6 API
  slug: clearbank-externalinstitutionpaymentsv6-api
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The ExternalReturnPaymentsV6 API from ClearBank — 1 operation(s) for externalreturnpaymentsv6.
  name: ClearBank External Return Payments V6 API
  slug: clearbank-externalreturnpaymentsv6-api
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The FpsPayments API from ClearBank — 2 operation(s) for fpspayments.
  name: ClearBank Fps Payments API
  slug: clearbank-fpspayments-api
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The Fx Orders API from ClearBank — 1 operation(s) for fx orders.
  name: ClearBank Fx Orders API
  slug: clearbank-fx-orders-api
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The Payments API from ClearBank — 3 operation(s) for payments.
  name: ClearBank Payments API
  slug: clearbank-payments-api
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The Retail API from ClearBank — 2 operation(s) for retail.
  name: ClearBank Retail API
  slug: clearbank-retail-api
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The SCT Payments API from ClearBank — 4 operation(s) for sct payments.
  name: ClearBank SCT Payments API
  slug: clearbank-sct-payments-api
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The SecondaryReferenceData API from ClearBank — 1 operation(s) for secondaryreferencedata.
  name: ClearBank Secondary Reference Data API
  slug: clearbank-secondaryreferencedata-api
- baseURL: https://institution-api.clearbank.co.uk
  baseurl_source: declared
  description: The Co P API from ClearBank — 1 operation(s) for co p.
  name: ClearBank Co P API
  slug: clearbank-co-p-api
artifact_total: 39
asyncapis:
- description: ''
  name: Clearbank Webhooks
  slug: clearbank-webhooks
collections:
- collection_type: open
  name: ClearBank CHAPS RTGS FI API V6
  slug: open-clearbank-chaps-v6
- collection_type: open
  name: ClearBank.CoP.Outbound.Api 1.0
  slug: open-clearbank-cop-outbound-v1
- collection_type: open
  name: ClearBank Cross-Border Sterling FI API V4
  slug: open-clearbank-cross-border-v4
- collection_type: open
  name: ClearBank Retail Customer V2 APIs
  slug: open-clearbank-customers_v2_retail
- collection_type: open
  name: FI Initiation API 3.0
  slug: open-clearbank-fps-initiate-payment-v3
- collection_type: open
  name: FX Orchestrator API
  slug: open-clearbank-fx-orchestrator-rfq
- collection_type: open
  name: Customer Due Diligence API
  slug: open-clearbank-know-your-customer-v1
- collection_type: open
  name: Accounts API
  slug: open-clearbank-mccy-accounts-v2
- collection_type: open
  name: Mccy Payment Orchestrator External Api V1
  slug: open-clearbank-mccy-payments-v1
- collection_type: open
  name: ClearBank.Sepa.Ct.Orchestrator.Api
  slug: open-clearbank-sepa-ct-v1
- collection_type: open
  name: ClearBank Financial Institutions API
  slug: open-clearbank-sterling-v4
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://clear.bank/legal/pricing-disclosure-emt-minting-and-redemption-service
- group: commercial
  href: https://artifacts.apis.io/clearbank/plans/clearbank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clearbank-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/clearbank/capabilities/clearbank-capability-edges.yml
  title: ClearBank Business Capability Map
  type: CapabilityMap
  url: capabilities/clearbank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clearbank/mcp/clearbank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/clearbank-mcp.yml
- group: auth
  href: https://artifacts.apis.io/clearbank/security/clearbank-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clearbank-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clearbank/security/clearbank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearbank-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/clearbank/agentic-access/clearbank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clearbank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clearbank/authentication/clearbank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clearbank-authentication.yml
- group: design
  href: https://artifacts.apis.io/clearbank/conventions/clearbank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clearbank-conventions.yml
- group: design
  href: https://artifacts.apis.io/clearbank/conventions/clearbank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clearbank-conventions.yml
- group: design
  href: https://artifacts.apis.io/clearbank/errors/clearbank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clearbank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clearbank/lifecycle/clearbank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clearbank-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://clearbank.statuspage.io/
- group: operate
  title: ''
  type: Deprecation
  url: https://clearbank.github.io/uk/docs/api/support-life-cycle
- group: start
  href: https://artifacts.apis.io/clearbank/sandbox/clearbank-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/clearbank-sandbox.yml
- group: design
  href: https://artifacts.apis.io/clearbank/asyncapi/clearbank-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clearbank-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clearbank/conformance/clearbank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clearbank-conformance.yml
- group: design
  href: https://artifacts.apis.io/clearbank/data-model/clearbank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clearbank-data-model.yml
- group: build
  href: https://artifacts.apis.io/clearbank/packages/clearbank-packages.yml
  title: ''
  type: Packages
  url: packages/clearbank-packages.yml
- group: build
  title: ''
  type: Postman
  url: https://github.com/clearbank/fi-api-postman
- group: agent
  href: https://artifacts.apis.io/clearbank/well-known/clearbank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clearbank-well-known.yml
- group: auth
  href: https://artifacts.apis.io/clearbank/well-known/clearbank-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clearbank-security.txt
- group: agent
  href: https://artifacts.apis.io/clearbank/llms/clearbank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearbank-llms.txt
- group: agent
  href: https://artifacts.apis.io/clearbank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/clearbank/overlays/clearbank-sterling-v4-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clearbank-sterling-v4-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clearbank/overlays/clearbank-fps-initiate-payment-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clearbank-fps-initiate-payment-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clearbank/overlays/clearbank-chaps-v6-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clearbank-chaps-v6-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clearbank/overlays/clearbank-cross-border-v4-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clearbank-cross-border-v4-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clearbank/overlays/clearbank-mccy-accounts-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clearbank-mccy-accounts-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clearbank/overlays/clearbank-mccy-payments-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clearbank-mccy-payments-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clearbank/overlays/clearbank-fx-orchestrator-rfq-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clearbank-fx-orchestrator-rfq-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clearbank/overlays/clearbank-sepa-ct-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clearbank-sepa-ct-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clearbank/overlays/clearbank-cop-outbound-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clearbank-cop-outbound-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clearbank/overlays/clearbank-know-your-customer-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clearbank-know-your-customer-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clearbank/overlays/clearbank-customers_v2_retail-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clearbank-customers_v2_retail-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.clear.bank/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://clearbank.github.io/
- group: docs
  title: ''
  type: Documentation
  url: https://clearbank.github.io/uk/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://clearbank.github.io/uk/docs/api/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://clear.bank/explore-our-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clearbank
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clearbank
- group: company
  title: ''
  type: Blog
  url: https://clear.bank/newsroom
- group: auth
  title: ''
  type: Security
  url: https://clear.bank/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clear.bank/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clear.bank/data-protection-and-privacy
- group: commercial
  href: https://artifacts.apis.io/clearbank/terms/clearbank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clearbank-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/clearbank/deprecation/clearbank-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/clearbank-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/clearbank/eligibility/clearbank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clearbank-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clearbank/data-license/clearbank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clearbank-data-license.yml
created: '2026-07-23'
description: ClearBank is a UK clearing and Banking-as-a-Service bank, founded in 2015 by Nick Ogden (founder of WorldPay) and Charles McManus and granted a banking licence in December 2016 as the first new UK clearing bank in more than 250 years. ClearBank Limited is authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the Prudential Regulation Authority (FRN 754568), with a European subsidiary, ClearBank Europe N.V., authorised by the European Central Bank. It is privately owned, backed by Apax Partners and PPF Group. Built cloud-native on Microsoft Azure, ClearBank is a direct participant in the UK payment schemes (Faster Payments, CHAPS, Bacs) and offers Agency Banking, Embedded Banking, and Transaction Banking to banks, fintechs, and corporates through a single proprietary JSON REST API. Unlike the CMA9 retail banks, ClearBank is not a mandated Open Banking ASPSP and does not publish the OBIE Open Data (ATMs/Branches/Products) or OBIE
  Read/Write (AISP/PISP/CBPII) APIs; its public developer surface is the token-authenticated, RSA-signed ClearBank Financial Institutions API covering GBP accounts and payments, multi-currency accounts, FX, SEPA, cross-border payments, Confirmation of Payee, customer due diligence (KYC), and embedded/retail banking, with a full simulation environment for onboarding.
finops:
- has_sources: true
  method: derived
  name: ClearBank Finops
  primary_unit: ''
  service_category: ''
  slug: clearbank-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: ClearBank
nav: Providers
network: true
overview: 'ClearBank publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Accounts API, Create Fx Quote Endpoint API, Customer API, and 12 more. Tagged areas include Financial Services, Banking, Banking as a Service, Embedded Banking, and Payments.


  The ClearBank catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ClearBank''s developer surface includes pricing, authentication, sandbox, documentation, getting-started guide, API reference, engineering blog, and 43 more developer resources.'
plans:
- name: ClearBank Plans Pricing
  plan_count: 0
  slug: clearbank-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: ClearBank API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 5
  slug: clearbank-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 20.4
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 47.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.27
  coverage:
    artifact_dirs: 37
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 47.9
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/clearbank/clearbank-2026-07-25T205542.png
security:
- kind: authentication
  name: ClearBank Authentication
  slug: clearbank-authentication
  summary_line: http/custom-signature · 3 schemes
- kind: domain-security
  name: ClearBank Domain Security
  slug: clearbank-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ClearBank Vulnerability Disclosure
  slug: clearbank-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: Run a Confirmation of Payee check
  slug: clearbank-confirmation-of-payee
  url: https://artifacts.apis.io/clearbank/skills/clearbank-confirmation-of-payee.md
- name: Initiate a CHAPS RTGS payment
  slug: clearbank-initiate-chaps-payment
  url: https://artifacts.apis.io/clearbank/skills/clearbank-initiate-chaps-payment.md
- name: Initiate a UK Faster Payment
  slug: clearbank-initiate-faster-payment
  url: https://artifacts.apis.io/clearbank/skills/clearbank-initiate-faster-payment.md
- name: Onboard a retail embedded-banking customer
  slug: clearbank-onboard-retail-customer
  url: https://artifacts.apis.io/clearbank/skills/clearbank-onboard-retail-customer.md
- name: Open a ClearBank sterling account
  slug: clearbank-open-sterling-account
  url: https://artifacts.apis.io/clearbank/skills/clearbank-open-sterling-account.md
slug: clearbank
tags:
- Financial Services
- Banking
- Banking as a Service
- Embedded Banking
- Payments
- Clearing
- Faster Payments
- CHAPS
- Multi-Currency
- Foreign Exchange
- Open Banking
- United Kingdom
- Fintech
website: https://www.clear.bank/
---
