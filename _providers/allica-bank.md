---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Allica Bank Agentic Access
  operation_count: 37
  slug: allica-bank-agentic-access
  summary_line: 37 operations · 11 acting
api_count: 2
apis:
- description: Allica Bank's UK Open Banking Confirmation of Funds (CBPII) capability, exposed through the OBIE Read/Write Standard and the `fundsconfirmations` OAuth scope, allowing authorised Card-Based Payment In
  name: Allica Bank Confirmation of Funds API
  slug: allica-bank-confirmation-of-funds-api
- description: OBIE Dynamic Client Registration (DCR) v3.2 endpoint used by regulated Third Party Providers to register OAuth clients with Allica Bank using Software Statement Assertions issued by the Open Banking D
  name: Allica Bank Dynamic Client Registration API
  slug: allica-bank-dynamic-client-registration-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Account Access API from Allica Bank — 2 operation(s) for account access.
  name: Allica Bank Account Access API
  slug: allica-bank-account-access-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Accounts API from Allica Bank — 2 operation(s) for accounts.
  name: Allica Bank Accounts API
  slug: allica-bank-accounts-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Balances API from Allica Bank — 2 operation(s) for balances.
  name: Allica Bank Balances API
  slug: allica-bank-balances-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Beneficiaries API from Allica Bank — 1 operation(s) for beneficiaries.
  name: Allica Bank Beneficiaries API
  slug: allica-bank-beneficiaries-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Direct Debits API from Allica Bank — 1 operation(s) for direct debits.
  name: Allica Bank Direct Debits API
  slug: allica-bank-direct-debits-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Domestic Payments API from Allica Bank — 5 operation(s) for domestic payments.
  name: Allica Bank Domestic Payments API
  slug: allica-bank-domestic-payments-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Domestic Scheduled Payments API from Allica Bank — 4 operation(s) for domestic scheduled payments.
  name: Allica Bank Domestic Scheduled Payments API
  slug: allica-bank-domestic-scheduled-payments-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Domestic Standing Orders API from Allica Bank — 4 operation(s) for domestic standing orders.
  name: Allica Bank Domestic Standing Orders API
  slug: allica-bank-domestic-standing-orders-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The File Payments API from Allica Bank — 5 operation(s) for file payments.
  name: Allica Bank File Payments API
  slug: allica-bank-file-payments-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Offers API from Allica Bank — 1 operation(s) for offers.
  name: Allica Bank Offers API
  slug: allica-bank-offers-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Parties API from Allica Bank — 2 operation(s) for parties.
  name: Allica Bank Parties API
  slug: allica-bank-parties-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Payment Details API from Allica Bank — 3 operation(s) for payment details.
  name: Allica Bank Payment Details API
  slug: allica-bank-payment-details-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Products API from Allica Bank — 1 operation(s) for products.
  name: Allica Bank Products API
  slug: allica-bank-products-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Scheduled Payments API from Allica Bank — 1 operation(s) for scheduled payments.
  name: Allica Bank Scheduled Payments API
  slug: allica-bank-scheduled-payments-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Standing Orders API from Allica Bank — 1 operation(s) for standing orders.
  name: Allica Bank Standing Orders API
  slug: allica-bank-standing-orders-api
- baseURL: https://rs1.api.ob.allica.bank/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Transactions API from Allica Bank — 1 operation(s) for transactions.
  name: Allica Bank Transactions API
  slug: allica-bank-transactions-api
artifact_total: 29
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.allica.bank/blog/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.allica.bank/fees/rewards-account-fees-and-limits
- group: commercial
  href: https://artifacts.apis.io/allica-bank/plans/allica-bank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allica-bank-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/allica-bank/capabilities/allica-bank-capability-edges.yml
  title: Allica Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/allica-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/allica-bank/agentic-access/allica-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/allica-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/allica-bank/security/allica-bank-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/allica-bank-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/allica-bank/security/allica-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allica-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/allica-bank/scopes/allica-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/allica-bank-scopes.yml
- group: auth
  href: https://artifacts.apis.io/allica-bank/authentication/allica-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allica-bank-authentication.yml
- group: agent
  href: https://artifacts.apis.io/allica-bank/well-known/allica-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allica-bank-well-known.yml
- group: auth
  href: https://artifacts.apis.io/allica-bank/well-known/allica-bank-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/allica-bank-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.allica.bank/responsible-disclosure
- group: design
  href: https://artifacts.apis.io/allica-bank/conventions/allica-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allica-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/allica-bank/conventions/allica-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/allica-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/allica-bank/errors/allica-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allica-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/allica-bank/lifecycle/allica-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/allica-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/allica-bank/conformance/allica-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allica-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/allica-bank/data-model/allica-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allica-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/allica-bank/mcp/allica-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/allica-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/allica-bank/llms/allica-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allica-bank-llms.txt
- group: start
  href: https://artifacts.apis.io/allica-bank/sandbox/allica-bank-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/allica-bank-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/allica-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/allica-bank/overlays/allica-bank-account-information-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/allica-bank-account-information-overlay.yaml
- group: other
  href: https://artifacts.apis.io/allica-bank/overlays/allica-bank-payment-initiation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/allica-bank-payment-initiation-overlay.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.api.ob.allica.bank/perry/developer/welcome
- group: company
  title: ''
  type: Website
  url: https://www.allica.bank/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.api.ob.allica.bank/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.api.ob.allica.bank/perry/developer/welcome
- group: auth
  title: ''
  type: Authentication
  url: https://auth1.api.ob.allica.bank/.well-known/openid-configuration
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/allicabank
- group: company
  title: ''
  type: Blog
  url: https://www.allica.bank/blog
- group: operate
  title: ''
  type: Support
  url: https://help.allica.bank/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.allica.bank/website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.allica.bank/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/allica-bank/terms/allica-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allica-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allica-bank/privacy/allica-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allica-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/allica-bank/eligibility/allica-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/allica-bank-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/allica-bank/data-license/allica-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/allica-bank-data-license.yml
created: '2026-07-23'
description: Allica Bank Limited is a UK financial-technology bank built specifically for established small and medium-sized businesses, offering business current accounts, savings, commercial mortgages, asset finance, and invoice finance. It is a privately owned, venture-backed challenger bank (not a mutual or building society), authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and PRA (FRN 821851), registered in England and Wales (company number 07706156). As an FCA-authorised ASPSP it participates in UK Open Banking under the Open Banking Implementation Entity (OBIE) Read/Write Standard and PSD2 - it is not one of the nine CMA9 mandated banks, but publishes a public developer portal exposing Account and Transaction Information (AIS), Payment Initiation (PIS), and Confirmation of Funds (fundsconfirmations) APIs for its Business Rewards accounts. Access is secured with FAPI-grade OAuth2/OIDC, PSD2 strong customer authentication, mutual-TLS
  client authentication, and dynamic client registration using Open Banking Directory / eIDAS certificates and Software Statement Assertions.
finops:
- has_sources: true
  method: derived
  name: Allica Bank Finops
  primary_unit: transaction
  service_category: ''
  slug: allica-bank-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Allica Bank
nav: Providers
network: true
overview: 'Allica Bank publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account Access API, Accounts API, Balances API, and 15 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The Allica Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Allica Bank''s developer surface includes pricing, authentication, sandbox, getting-started guide, documentation, engineering blog, support, and 31 more developer resources.'
plans:
- name: Allica Bank Plans Pricing
  plan_count: 4
  slug: allica-bank-plans-pricing
- name: Allica Bank Price Estimates
  plan_count: 0
  slug: allica-bank-price-estimates
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Allica Bank API Rules
  rule_count: 70
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 3
  slug: allica-bank-rules
scopes:
- name: Allica Bank Scopes
  scope_count: 17
  slug: allica-bank-scopes
  summary_line: 17 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.47
      facet: regulatory
      mean: 20.4
      score: 50.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.59
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 52.6
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2-sca
    - jurisdiction: UK
      standard: obie
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 50.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/allica-bank/allica-bank-2026-07-25T195713.png
security:
- kind: authentication
  name: Allica Bank Authentication
  slug: allica-bank-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Allica Bank Domain Security
  slug: allica-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Allica Bank Vulnerability Disclosure
  slug: allica-bank-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Initiate an Allica Bank domestic payment
  slug: allica-bank-initiate-domestic-payment
- name: Retrieve Allica Bank account information
  slug: allica-bank-retrieve-account-information
slug: allica-bank
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- FAPI
- United Kingdom
- Payments
- Account Information
- Small Business
- Business Banking
- Fintech
website: https://www.allica.bank/
---
