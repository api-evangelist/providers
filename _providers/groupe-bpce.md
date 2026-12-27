---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Groupe BPCE Agentic Access
  operation_count: 32
  slug: groupe-bpce-agentic-access
  summary_line: 32 operations · 15 acting
api_count: 10
apis:
- baseURL: https://www.{etab}.oba-bad-me-live-api.banquepopulaire.fr/stet/psd2/v1.6.2
  baseurl_source: declared
  description: The AISP API from Groupe BPCE — 9 operation(s) for aisp.
  name: Groupe BPCE AISP API
  phrasing_intents:
  - id: accountsGet
    intent: List the user's accounts
    question: Which accounts does the user have access to as an account information service provider?
  - id: accountsOwnersGet
    intent: Get the owners of an account
    question: Who owns a particular account?
  - id: accountsBalancesGet
    intent: Get an account's balances
    question: What is the current balance of an account?
  - id: accountsTransactionsGet
    intent: Get an account's transactions
    question: What transactions have been made on an account?
  - id: accountsTransactionsDetailsGet
    intent: Get a transaction's details
    question: What are the details of a specific transaction?
  - id: accountsOverdraftsGet
    intent: Get an account's overdrafts
    question: What overdraft facilities are available on an account?
  - id: consentsPut
    intent: Forward the PSU's consent for accounts
    question: How does an AISP forward the user's consent for account access?
  - id: EndUserIdentityGet
    intent: Retrieve the end-user's identity
    question: What identity details does the bank hold for the PSU who granted me access?
  phrasing_ops: 9
  slug: groupe-bpce-aisp-api
- baseURL: https://www.{etab}.oba-bad-me-live-api.banquepopulaire.fr/stet/psd2/v1.6.2
  baseurl_source: declared
  description: The CBPII API from Groupe BPCE — 1 operation(s) for cbpii.
  name: Groupe BPCE CBPII API
  phrasing_intents:
  - id: fundsConfirmationsPost
    intent: Check if a card payment can be covered
    question: Can I check whether a card has enough funds before I charge it?
  phrasing_ops: 1
  slug: groupe-bpce-cbpii-api
- baseURL: https://www.{etab}.oba-bad-me-live-api.banquepopulaire.fr/stet/psd2/v1.6.2
  baseurl_source: declared
  description: 'External Accounts Management: Searching for accounts or declaring new ones.'
  name: Groupe BPCE External Accounts API
  phrasing_intents:
  - id: getExternalAccounts
    intent: List external accounts usable for transfers
    question: Which external bank accounts can I credit in a transfer?
  - id: createExternalAccount
    intent: Add an external account for transfers
    question: How do I add a new external bank account to credit in transfers?
  phrasing_ops: 2
  slug: groupe-bpce-external-accounts-api
- baseURL: https://www.{etab}.oba-bad-me-live-api.banquepopulaire.fr/stet/psd2/v1.6.2
  baseurl_source: declared
  description: Internal Accounts Management.
  name: Groupe BPCE Internal Accounts API
  phrasing_intents:
  - id: getInternalAccounts
    intent: List internal accounts for transfers
    question: Which internal accounts can I debit in a transfer?
  phrasing_ops: 1
  slug: groupe-bpce-internal-accounts-api
- baseURL: https://www.{etab}.oba-bad-me-live-api.banquepopulaire.fr/stet/psd2/v1.6.2
  baseurl_source: declared
  description: The PISP API from Groupe BPCE — 5 operation(s) for pisp.
  name: Groupe BPCE PISP API
  phrasing_intents:
  - id: paymentRequestsPost
    intent: Initiate a payment request
    question: How do I send a payment request on behalf of a merchant?
  - id: paymentRequestsGet
    intent: Get a payment request
    question: What is the status of a payment request I sent?
  - id: paymentRequestPut
    intent: Cancel a payment or transfer request
    question: How do I cancel a payment request I sent?
  - id: paymentRequestConfirmationPost
    intent: Confirm a payment request with an OAuth code
    question: How do I confirm a payment request using an OAuth2 authorization code?
  - id: paymentRequestTransactionsGet
    intent: List transactions of a payment request
    question: Which credit transfers were processed for a payment request?
  - id: paymentRequestOConfirmationPost
    intent: Confirm a payment request over OAuth
    question: How does a payment initiation service provider confirm a consumer's payment?
  phrasing_ops: 6
  slug: groupe-bpce-pisp-api
- baseURL: https://www.{etab}.oba-bad-me-live-api.banquepopulaire.fr/stet/psd2/v1.6.2
  baseurl_source: declared
  description: OAuth2 Dynamic Client Registration & Management
  name: Groupe BPCE Registration API
  phrasing_intents:
  - id: registrationPost
    intent: Register a payment service provider client
    question: How do I register a TPP client with the authorization server?
  - id: registrationGet
    intent: Get a client's registration
    question: What redirect URIs and grant types does a registered client have?
  - id: registrationPut
    intent: Update a client's registration
    question: How do I change a client's redirect URIs after registration?
  - id: registrationDelete
    intent: Deprovision a client's registration
    question: How do I deprovision a client from the authorization server?
  phrasing_ops: 4
  slug: groupe-bpce-registration-api
- baseURL: https://www.{etab}.oba-bad-me-live-api.banquepopulaire.fr/stet/psd2/v1.6.2
  baseurl_source: declared
  description: Creating and validating transfers.
  name: Groupe BPCE Transfers API
  phrasing_intents:
  - id: createTransferRequest
    intent: Create a transfer request
    question: How do I batch several transfers into one request before confirming?
  - id: getTransferRequestErrors
    intent: List errors in a transfer request
    question: Which lines in my transfer request failed validation?
  - id: getTransferRequest
    intent: Read a transfer request
    question: What is the status of a transfer request I created?
  - id: deleteTransferRequest
    intent: Delete a transfer request
    question: Can I cancel a whole transfer request before confirming it?
  - id: createTransferRequestConfirmation
    intent: Confirm a transfer request
    question: How do I confirm a transfer request so it goes ahead?
  - id: createTransferRequestTransferRequestLine
    intent: Add transfers to a transfer request
    question: Can I add more transfers to a transfer request that hasn't been confirmed yet?
  - id: getTransferRequestTransferRequestLines
    intent: List lines of a transfer request
    question: Which transfers are in a transfer request?
  - id: getTransferRequestTransferRequestLine
    intent: Get one transfer request line
    question: What are the details of a single transfer in a transfer request?
  phrasing_ops: 9
  slug: groupe-bpce-transfers-api
artifact_total: 43
common:
- group: other
  href: https://artifacts.apis.io/groupe-bpce/capabilities/groupe-bpce-capability-edges.yml
  title: Groupe BPCE Business Capability Map
  type: CapabilityMap
  url: capabilities/groupe-bpce-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/groupe-bpce/agentic-access/groupe-bpce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/groupe-bpce-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/groupe-bpce/rate-limits/groupe-bpce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/groupe-bpce-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/groupe-bpce/plans/groupe-bpce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groupe-bpce-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/groupe-bpce/rules/groupe-bpce-rules.yml
  title: ''
  type: Spectral
  url: rules/groupe-bpce-rules.yml
- group: design
  href: https://artifacts.apis.io/groupe-bpce/rules/groupe-bpce-bpce-api-guidelines-rulesets-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/groupe-bpce-bpce-api-guidelines-rulesets-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/groupe-bpce/json-ld/groupe-bpce-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/groupe-bpce-context.jsonld
- group: design
  href: https://artifacts.apis.io/groupe-bpce/vocabulary/groupe-bpce-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/groupe-bpce-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/groupe-bpce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/groupe-bpce/data-model/groupe-bpce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/groupe-bpce-data-model.yml
- group: operate
  href: https://artifacts.apis.io/groupe-bpce/changelog/groupe-bpce-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/groupe-bpce-changelog.yml
- group: design
  href: https://artifacts.apis.io/groupe-bpce/conventions/groupe-bpce-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/groupe-bpce-conventions.yml
- group: design
  href: https://artifacts.apis.io/groupe-bpce/conventions/groupe-bpce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/groupe-bpce-conventions.yml
- group: start
  href: https://artifacts.apis.io/groupe-bpce/sandbox/groupe-bpce-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/groupe-bpce-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/groupe-bpce/security/groupe-bpce-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/groupe-bpce-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://apistore.groupebpce.com/api/account-information-services-3
- group: design
  href: https://artifacts.apis.io/groupe-bpce/lifecycle/groupe-bpce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/groupe-bpce-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/groupe-bpce/errors/groupe-bpce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/groupe-bpce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/groupe-bpce/conformance/groupe-bpce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groupe-bpce-conformance.yml
- group: other
  href: https://artifacts.apis.io/groupe-bpce/overlays/groupe-bpce-natixis-psd2-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/groupe-bpce-natixis-psd2-accounts-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/groupe-bpce/well-known/groupe-bpce-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/groupe-bpce-security.txt
- group: auth
  href: https://artifacts.apis.io/groupe-bpce/well-known/groupe-bpce-groupebpce-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/groupe-bpce-groupebpce-security.txt
- group: agent
  href: https://artifacts.apis.io/groupe-bpce/well-known/groupe-bpce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groupe-bpce-well-known.yml
- group: other
  href: https://artifacts.apis.io/groupe-bpce/hosts/groupe-bpce-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groupe-bpce-hosts.yml
- group: other
  href: https://artifacts.apis.io/groupe-bpce/vendors/groupe-bpce-vendors.yml
  title: ''
  type: Vendors
  url: vendors/groupe-bpce-vendors.yml
- group: auth
  href: https://artifacts.apis.io/groupe-bpce/scopes/groupe-bpce-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/groupe-bpce-scopes.yml
- group: auth
  href: https://artifacts.apis.io/groupe-bpce/authentication/groupe-bpce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groupe-bpce-authentication.yml
- group: auth
  href: https://artifacts.apis.io/groupe-bpce/security/groupe-bpce-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/groupe-bpce-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/groupe-bpce/security/groupe-bpce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groupe-bpce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://groupebpce.com/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/BPCE/bpce-api-guidelines-rulesets/blob/14005808ecd2f75f7c05c67f4625cb4e6542e65a/rulesets/oas-ruleset.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apistore.groupebpce.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apistore.groupebpce.com/apis
- group: docs
  title: ''
  type: Documentation
  url: https://apistore.groupebpce.com/developer-catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://apistore.groupebpce.com/solution/psd2-regulatory-apis
- group: operate
  title: ''
  type: Support
  url: https://apistore.groupebpce.com/support-technique
- group: operate
  title: ''
  type: FAQ
  url: https://apistore.groupebpce.com/faq
- group: operate
  title: ''
  type: Contact
  url: https://apistore.groupebpce.com/support-commercial
- group: start
  title: ''
  type: Login
  url: https://apistore.groupebpce.com/user/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apistore.groupebpce.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apistore.groupebpce.com/protection-of-personal-data
- group: company
  title: ''
  type: Blog
  url: https://www.groupebpce.com/toute-l-actualite/
- group: company
  title: ''
  type: Newsroom
  url: https://newsroom.groupebpce.fr/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BPCE
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bpce
- group: commercial
  href: https://artifacts.apis.io/groupe-bpce/terms/groupe-bpce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/groupe-bpce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/groupe-bpce/privacy/groupe-bpce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/groupe-bpce-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/groupe-bpce/deprecation/groupe-bpce-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/groupe-bpce-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/groupe-bpce/eligibility/groupe-bpce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/groupe-bpce-eligibility.yml
created: '2026-10-09'
description: Groupe BPCE is the second-largest banking group in France, operating retail banking and insurance through its main brands Banque Populaire, Caisse d'Epargne and Natixis (per groupebpce.com). Through its Group BPCE API STORE (apistore.groupebpce.com) it publishes an API product catalog and developer center covering payment and collection services and PSD2 (DSP2) regulatory APIs for account information, payment initiation and funds confirmation for authorized payment service providers, with technical and sales support. It also publishes its API design guidelines and Spectral rulesets on GitHub (github.com/BPCE).
finops:
- has_sources: true
  method: derived
  name: Groupe BPCE Finops
  primary_unit: ''
  service_category: ''
  slug: groupe-bpce-finops
  template: true
image: https://avatars.githubusercontent.com/u/105843508?v=4
json_schemas:
- name: Access
  property_count: 7
  slug: groupe-bpce-access
- name: ConfirmationResource
  property_count: 2
  slug: groupe-bpce-confirmation-resource
- name: Error
  property_count: 3
  slug: groupe-bpce-error
- name: ExternalAccount
  property_count: 10
  slug: groupe-bpce-external-account
- name: HalAccounts
  property_count: 2
  slug: groupe-bpce-hal-accounts
- name: HalAuthenticationRequest
  property_count: 3
  slug: groupe-bpce-hal-authentication-request
- name: HalBalances
  property_count: 2
  slug: groupe-bpce-hal-balances
- name: HalBeneficiaries
  property_count: 2
  slug: groupe-bpce-hal-beneficiaries
- name: HalCreditTransfertTransactions
  property_count: 2
  slug: groupe-bpce-hal-credit-transfert-transactions
- name: HalOwners
  property_count: 3
  slug: groupe-bpce-hal-owners
- name: HalPaymentCoverageReport
  property_count: 3
  slug: groupe-bpce-hal-payment-coverage-report
- name: HalPaymentRequest
  property_count: 2
  slug: groupe-bpce-hal-payment-request
- name: HalTransactions
  property_count: 2
  slug: groupe-bpce-hal-transactions
- name: InternalAccount
  property_count: 9
  slug: groupe-bpce-internal-account
- name: PaymentCoverageRequestResource
  property_count: 4
  slug: groupe-bpce-payment-coverage-request-resource
- name: RegistrationRecord
  property_count: 24
  slug: groupe-bpce-registration-record
- name: RegistrationRequest
  property_count: 19
  slug: groupe-bpce-registration-request
- name: TransferRequestLine
  property_count: 20
  slug: groupe-bpce-transfer-request-line
- name: TransferRequestLineSummary
  property_count: 11
  slug: groupe-bpce-transfer-request-line-summary
- name: TransferRequestSummary
  property_count: 8
  slug: groupe-bpce-transfer-request-summary
jsonld:
- class_count: 120
  name: Groupe Bpce Context
  property_count: 277
  slug: groupe-bpce-context
layout: provider
modified: '2026-10-09'
name: Groupe BPCE
nav: Providers
network: true
overview: 'Groupe BPCE publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including AISP API, CBPII API, External Accounts API, and 4 more. Tagged areas include Company, Banking, Financial Services, Open Banking, and PSD2.


  The Groupe BPCE catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Groupe BPCE''s developer surface includes changelog, sandbox, authentication, API reference, documentation, getting-started guide, support, and 42 more developer resources.'
plans:
- name: Groupe BPCE Plans Pricing
  plan_count: 1
  slug: groupe-bpce-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Groupe BPCE Rate Limits
  slug: groupe-bpce-rate-limits
rules:
- authorship: provider
  effective_rule_count: 43
  extends:
  - spectral:oas
  name: Groupe BPCE — bpce api guidelines rulesets rules
  rule_count: 2
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 1
  slug: groupe-bpce-bpce-api-guidelines-rulesets-spectral-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Groupe BPCE API Rules
  rule_count: 18
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 4
  slug: groupe-bpce-rules
scopes:
- name: Groupe BPCE Scopes
  scope_count: 12
  slug: groupe-bpce-scopes
  summary_line: 12 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 20.4
      score: 38.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.12
  coverage:
    artifact_dirs: 41
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 75.8
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 63.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 85.7
      derived: 0
      marker_coverage: 14.3
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 38.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/groupe-bpce/groupe-bpce-2026-10-11T105034.png
security:
- kind: authentication
  name: Groupe BPCE Authentication
  slug: groupe-bpce-authentication
  summary_line: mutualTLS/oauth2 · 5 schemes
- kind: domain-security
  name: Groupe BPCE Domain Security
  slug: groupe-bpce-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Groupe BPCE Vulnerability Disclosure
  slug: groupe-bpce-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: groupe-bpce-open-finance-transfer
  slug: groupe-bpce-open-finance-transfer
  url: https://artifacts.apis.io/groupe-bpce/skills/groupe-bpce-open-finance-transfer.md
- name: groupe-bpce-psd2-account-information
  slug: groupe-bpce-psd2-account-information
  url: https://artifacts.apis.io/groupe-bpce/skills/groupe-bpce-psd2-account-information.md
- name: groupe-bpce-psd2-funds-confirmation
  slug: groupe-bpce-psd2-funds-confirmation
  url: https://artifacts.apis.io/groupe-bpce/skills/groupe-bpce-psd2-funds-confirmation.md
- name: groupe-bpce-psd2-payment-initiation
  slug: groupe-bpce-psd2-payment-initiation
  url: https://artifacts.apis.io/groupe-bpce/skills/groupe-bpce-psd2-payment-initiation.md
- name: groupe-bpce-psd2-tpp-registration
  slug: groupe-bpce-psd2-tpp-registration
  url: https://artifacts.apis.io/groupe-bpce/skills/groupe-bpce-psd2-tpp-registration.md
slug: groupe-bpce
tags:
- Company
- Banking
- Financial Services
- Open Banking
- PSD2
- Payments
- Insurance
- France
website: https://groupebpce.com/
---
