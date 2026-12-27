---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Nacha Agentic Access
  operation_count: 30
  slug: nacha-agentic-access
  summary_line: 30 operations · 19 acting
api_count: 24
apis:
- baseURL: https://api.afinis.org/v1
  baseurl_source: contract
  description: The Account Validation API from Nacha — 1 operation(s) for account validation.
  name: Nacha Account Validation API
  slug: nacha-account-validation-api
- baseURL: https://api.asig.org/v1
  baseurl_source: declared
  description: The Accounts API from Nacha — 4 operation(s) for accounts.
  name: Nacha Accounts API
  slug: nacha-accounts-api
- baseURL: https://api.asig.org/v1
  baseurl_source: declared
  description: The ACH Payments API from Nacha — 2 operation(s) for ach payments.
  name: Nacha ACH Payments API
  slug: nacha-ach-payments-api
- baseURL: https://api.afinis.org/v1
  baseurl_source: contract
  description: The ACH Transaction Status API from Nacha — 4 operation(s) for ach transaction status.
  name: Nacha ACH Transaction Status API
  slug: nacha-ach-transaction-status-api
- baseURL: https://api.afinis.org/v1
  baseurl_source: contract
  description: The Authorize to Pay API from Nacha — 1 operation(s) for authorize to pay.
  name: Nacha Authorize to Pay API
  slug: nacha-authorize-to-pay-api
- baseURL: https://api.afinis.org/v1
  baseurl_source: contract
  description: The Banks API from Nacha — 1 operation(s) for banks.
  name: Nacha Banks API
  slug: nacha-banks-api
- baseURL: https://api.afinis.org/ASIG/Bank_Contact_v2/1.0.5
  baseurl_source: contract
  description: The Expand Bank Contact V2 API from Nacha — 1 operation(s) for expand bank contact v2.
  name: Nacha Expand Bank Contact V2 API
  slug: nacha-expand-bank-contact-v2-api
- baseURL: https://api.afinis.org/accounts/v1
  baseurl_source: contract
  description: The Get Corporate Account Balances API from Nacha — 1 operation(s) for get corporate account balances.
  name: Nacha Get Corporate Account Balances API
  slug: nacha-get-corporate-account-balances-api
- baseURL: https://api.afinis.org/ASIG/Get_Transaction_Detail_API/1.0.0/accounts/v1
  baseurl_source: contract
  description: The Get Corporate Transaction History API from Nacha — 2 operation(s) for get corporate transaction history.
  name: Nacha Get Corporate Transaction History API
  slug: nacha-get-corporate-transaction-history-api
- baseURL: https://api.afinis.org/participants/v2
  baseurl_source: contract
  description: The Get Participants Profile API from Nacha — 1 operation(s) for get participants profile.
  name: Nacha Get Participants Profile API
  slug: nacha-get-participants-profile-api
- baseURL: https://api.asig.org/payments/v1
  baseurl_source: contract
  description: The Initiate Payment API from Nacha — 1 operation(s) for initiate payment.
  name: Nacha Initiate Payment API
  slug: nacha-initiate-payment-api
- baseURL: https://api.asig.org/payments/v1
  baseurl_source: contract
  description: The Instant Payment API from Nacha — 1 operation(s) for instant payment.
  name: Nacha Instant Payment API
  slug: nacha-instant-payment-api
- baseURL: https://api.asig.org/payments/v1
  baseurl_source: contract
  description: The Instant Payment Transfer API from Nacha — 1 operation(s) for instant payment transfer.
  name: Nacha Instant Payment Transfer API
  slug: nacha-instant-payment-transfer-api
- baseURL: https://api.asig.org/payments/v1
  baseurl_source: contract
  description: The International ACH Remittance (IAR) API from Nacha — 2 operation(s) for international ach remittance (iar).
  name: Nacha International ACH Remittance (IAR) API
  slug: nacha-international-ach-remittance-iar-api
- baseURL: https://api.afinis.org/banks/v1
  baseurl_source: contract
  description: The Proof of Authorization API from Nacha — 1 operation(s) for proof of authorization.
  name: Nacha Proof of Authorization API
  slug: nacha-proof-of-authorization-api
- baseURL: https://api.afinis.org/payments/ach/v1
  baseurl_source: contract
  description: The Reporting ACH Return Payments API from Nacha — 1 operation(s) for reporting ach return payments.
  name: Nacha Reporting ACH Return Payments API
  slug: nacha-reporting-ach-return-payments-api
- baseURL: https://api.afinis.org/ASIG/Pay_Me_API/1.0.10
  baseurl_source: contract
  description: The Route Billing Information API from Nacha — 1 operation(s) for route billing information.
  name: Nacha Route Billing Information API
  slug: nacha-route-billing-information-api
- baseURL: https://api.asig.org/payments/v1
  baseurl_source: contract
  description: The Wire Transfer API from Nacha — 2 operation(s) for wire transfer.
  name: Nacha Wire Transfer API
  slug: nacha-wire-transfer-api
- baseURL: https://api.afinis.org/ASIG/Written_Statement_of_Unauthorized_Debit/1.0.0/accounts/v1
  baseurl_source: contract
  description: The Written Statement of Unauthorized Debit (WSUD) API from Nacha — 1 operation(s) for written statement of unauthorized debit (wsud).
  name: Nacha Written Statement of Unauthorized Debit (WSUD) API
  slug: nacha-written-statement-of-unauthorized-debit-wsud-api
artifact_total: 50
collections:
- collection_type: open
  name: AV + Name + Return
  slug: open-nacha-account-validation-plus-name-ret
- collection_type: open
  name: Account Validation Plus Ownership API
  slug: open-nacha-account-validation-plus-name
- collection_type: open
  name: Account Validation APIs
  slug: open-nacha-account-validation
- collection_type: open
  name: Debit Authorizations
  slug: open-nacha-authorize-to-pay
- collection_type: open
  name: Bank Contact V2
  slug: open-nacha-bank-contact-v2
- collection_type: open
  name: Bank Contacts APIs
  slug: open-nacha-bank-contacts
- collection_type: open
  name: Get Corporate Account Balances API
  slug: open-nacha-corporate-account-balances
- collection_type: open
  name: Get Transaction Detail API
  slug: open-nacha-corporate-transaction-detail
- collection_type: open
  name: Get Corporate Transaction History API
  slug: open-nacha-corporate-transaction-history
- collection_type: open
  name: Get Wire Status
  slug: open-nacha-get-wire-status
- collection_type: open
  name: IAR Plus API
  slug: open-nacha-iar-plus
- collection_type: open
  name: IAR_API
  slug: open-nacha-iar
- collection_type: open
  name: Initiate Instant Payment API (IIP)
  slug: open-nacha-initiate-instant-payment
- collection_type: open
  name: Initiate Payment API
  slug: open-nacha-initiate-payment-api
- collection_type: open
  name: Initiate Payment API
  slug: open-nacha-initiate-payment
- collection_type: open
  name: Initiate Wire Payment API
  slug: open-nacha-initiate-wire-payment
- collection_type: open
  name: Instant Payment Transfer (IPT)
  slug: open-nacha-instant-payment-transfer
- collection_type: open
  name: Pay Me API
  slug: open-nacha-pay-me
- collection_type: open
  name: Payee Profile API
  slug: open-nacha-payee-profile
- collection_type: open
  name: Proof of Authorization API
  slug: open-nacha-proof-of-authorization
- collection_type: open
  name: Real Time Billing Account Validation User Story 1
  slug: open-nacha-realtime-billing-account-validation
- collection_type: open
  name: RET (Reporting ACH Return Payments) API
  slug: open-nacha-ret
- collection_type: open
  name: Transaction Status API
  slug: open-nacha-transaction-status
- collection_type: open
  name: Request Copy of Written Statement of Unauthorized Debit (WSUD) API
  slug: open-nacha-wsud
common:
- group: other
  href: https://artifacts.apis.io/nacha/capabilities/nacha-capability-edges.yml
  title: Nacha Business Capability Map
  type: CapabilityMap
  url: capabilities/nacha-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-initiate-payment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-initiate-payment-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-iar-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-iar-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-iar-plus-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-iar-plus-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-transaction-status-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-transaction-status-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-initiate-wire-payment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-initiate-wire-payment-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-get-wire-status-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-get-wire-status-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-initiate-instant-payment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-initiate-instant-payment-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-instant-payment-transfer-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-instant-payment-transfer-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-initiate-payment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-initiate-payment-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-ret-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-ret-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-authorize-to-pay-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-authorize-to-pay-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-pay-me-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-pay-me-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-account-validation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-account-validation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-account-validation-plus-name-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-account-validation-plus-name-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-account-validation-plus-name-ret-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-account-validation-plus-name-ret-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-realtime-billing-account-validation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-realtime-billing-account-validation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-corporate-account-balances-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-corporate-account-balances-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-corporate-transaction-history-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-corporate-transaction-history-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-corporate-transaction-detail-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-corporate-transaction-detail-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-payee-profile-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-payee-profile-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-wsud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-wsud-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-proof-of-authorization-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-proof-of-authorization-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-bank-contacts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-bank-contacts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nacha/overlays/nacha-bank-contact-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacha-bank-contact-v2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nacha/skills/nacha-initiate-ach-payment.md
  title: ''
  type: AgentSkill
  url: skills/nacha-initiate-ach-payment.md
- group: start
  title: ''
  type: Login
  url: https://www.nacha.org/user/login
- group: auth
  href: https://artifacts.apis.io/nacha/security/nacha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nacha-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nacha/agentic-access/nacha-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nacha-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nacha/authentication/nacha-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nacha-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.nacha.org/
- group: company
  title: ''
  type: About
  url: https://www.nacha.org/content/about-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.nacha.org/content/apis-development
- group: docs
  title: ''
  type: APIReference
  url: https://www.nacha.org/content/afinis-api-catalog
- group: docs
  title: ''
  type: Documentation
  url: https://www.nacha.org/content/afinis-interoperability-standards
- group: start
  title: ''
  type: GettingStarted
  url: https://achdevguide.nacha.org/
- group: design
  title: ''
  type: Rules
  url: https://www.nacha.org/rules
- group: company
  title: ''
  type: Blog
  url: https://www.nacha.org/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nacha
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nacha.org/content/legal-information
- group: design
  href: https://artifacts.apis.io/nacha/conventions/nacha-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nacha-conventions.yml
- group: design
  href: https://artifacts.apis.io/nacha/errors/nacha-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nacha-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nacha/conformance/nacha-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nacha-conformance.yml
- group: design
  href: https://artifacts.apis.io/nacha/lifecycle/nacha-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nacha-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/nacha/mcp/nacha-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nacha-mcp.yml
- group: build
  href: https://artifacts.apis.io/nacha/mcp/nacha-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nacha-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nacha/llms/nacha-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nacha-llms.txt
- group: design
  href: https://artifacts.apis.io/nacha/data-model/nacha-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nacha-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nacha/skills/_index.yml
  title: ''
  type: AgentSkills
  url: skills/_index.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nacha.org/content/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/nacha/terms/nacha-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nacha-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nacha/privacy/nacha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nacha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nacha/eligibility/nacha-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nacha-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nacha/ai-preferences/nacha-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nacha-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nacha/data-license/nacha-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nacha-data-license.yml
created: '2026-07-24'
description: 'Nacha (formerly the National Automated Clearing House Association) is the nonprofit, member-governed steward of the ACH Network, the batch-based account-to-account payment rail that moves consumer and business direct deposits, direct payments, bill pay, and B2B transfers across the United States — more than 30 billion payments and over $80 trillion in value annually. Nacha writes and enforces the Nacha Operating Rules that bind the network''s participating depository financial institutions, but it is not itself an ACH Operator (the Federal Reserve and The Clearing House clear and settle the files). Nacha is documentation- and rulebook-first rather than a self-serve PSP: it does not operate a public production payments API of its own. Its API posture is delivered through Afinis Interoperability Standards, the Nacha-stewarded group that publishes royalty-free, standardized financial-services API specifications (payment initiation, account validation, transaction status, returns
  reporting, and directory services) as Swagger/OpenAPI documents on SwaggerHub, and through Phixius, its payment-information exchange platform. Its home market is the United States.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Nacha
nav: Providers
network: true
overview: 'Nacha publishes 24 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account Validation API, Accounts API, ACH Payments API, and 16 more. Tagged areas include Payments, United States, ACH, Account-to-Account, and Real-Time Payments.


  The Nacha catalog on APIs.io includes 1 Spectral governance ruleset.


  Nacha''s developer surface includes authentication, API reference, documentation, getting-started guide, engineering blog, and 50 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Nacha API Rules
  rule_count: 61
  severity_counts:
    error: 42
    hint: 0
    info: 8
    warn: 11
  slug: nacha-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.37
  coverage:
    artifact_dirs: 27
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 51.1
    developer_ergonomics: 52.9
    discoverability: 78.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 36.8
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nacha/nacha-2026-08-07T184604.png
security:
- kind: authentication
  name: Nacha Authentication
  slug: nacha-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nacha Domain Security
  slug: nacha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Initiate an ACH payment and track its status
  slug: nacha-initiate-ach-payment
  url: https://artifacts.apis.io/nacha/skills/nacha-initiate-ach-payment.md
- name: Report an ACH return
  slug: nacha-report-ach-return
  url: https://artifacts.apis.io/nacha/skills/nacha-report-ach-return.md
- name: Validate a bank account before an ACH transfer
  slug: nacha-validate-account
  url: https://artifacts.apis.io/nacha/skills/nacha-validate-account.md
slug: nacha
tags:
- Payments
- United States
- ACH
- Account-to-Account
- Real-Time Payments
- Account Validation
- Payment Rails
- ISO 20022
- Standards
- Afinis
website: https://www.nacha.org/
---
