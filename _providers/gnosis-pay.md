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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Gnosis Pay Agentic Access
  operation_count: 44
  slug: gnosis-pay-agentic-access
  summary_line: 44 operations · 22 acting
api_count: 1
apis:
- baseURL: https://core.prod.gnosispay.com/user-api
  baseurl_source: declared
  description: The Auth API from Gnosis Pay — 5 operation(s) for auth.
  name: Gnosis Pay Auth API
  phrasing_intents:
  - id: Auth_getSiweMessage
    intent: Get a Sign-in with Ethereum message
    question: How do I get the SIWE message a user must sign to log in?
  - id: Auth_verifySiwe
    intent: Verify a signed SIWE message and get tokens
    question: How do I turn a user's signed SIWE message into an access token?
  - id: EmailVerification_request
    intent: Send a 6-digit email verification code
    question: How do I send a one-time password to a user's email?
  - id: AuthSession_refresh
    intent: Refresh an access token with a refresh token
    question: How do I get a new access token when the old one expires?
  - id: AuthSession_logout
    intent: Log out and revoke all refresh tokens
    question: How do I log a user out of all sessions?
  phrasing_ops: 5
  slug: gnosis-pay-auth-api
- baseURL: https://core.prod.gnosispay.com/user-api
  baseurl_source: declared
  description: The Cards API from Gnosis Pay — 6 operation(s) for cards.
  name: Gnosis Pay Cards API
  phrasing_intents:
  - id: Cards_createVirtualCard
    intent: Create a virtual card
    question: How do I get a virtual card for online spending?
  - id: Cards_listCards
    intent: List my cards
    question: Which cards do I have, virtual and physical?
  - id: Cards_getCardLimit
    intent: Get a card's daily spending limit
    question: What daily spending limit is set on my card?
  - id: Cards_setCardLimit
    intent: Set a card's daily spending limit
    question: How do I cap how much my card spends each day?
  - id: Cards_blockCard
    intent: Block a card temporarily
    question: How do I stop a card from being used for transactions right away?
  - id: Cards_unblockCard
    intent: Unblock a blocked card
    question: How do I restore a blocked card to active status?
  - id: Cards_cancelCard
    intent: Cancel a card permanently
    question: How do I permanently cancel a card?
  phrasing_ops: 7
  slug: gnosis-pay-cards-api
- baseURL: https://core.prod.gnosispay.com/user-api
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Gnosis Pay — 1 operation(s) for health.
  name: Gnosis Pay Health API
  phrasing_intents:
  - id: Health_health
    intent: Check service health
    question: Is the service up and running?
  phrasing_ops: 1
  slug: gnosis-pay-health-api
- baseURL: https://core.prod.gnosispay.com/user-api
  baseurl_source: declared
  description: The KYC API from Gnosis Pay — 1 operation(s) for kyc.
  name: Gnosis Pay KYC API
  phrasing_intents:
  - id: KYC_importPartnerApplicant
    intent: Generate a KYC share token
    question: How do I share my verified identity with a partner?
  phrasing_ops: 1
  slug: gnosis-pay-kyc-api
- baseURL: https://core.prod.gnosispay.com/user-api
  baseurl_source: declared
  description: The PCI API from Gnosis Pay — 4 operation(s) for pci.
  name: Gnosis Pay PCI API
  phrasing_intents:
  - id: PCI_getCardChallenge
    intent: Get a challenge to view or change a card's details
    question: How do I get a signed challenge before reading a card's PAN or CVV?
  - id: PCI_getCardDetails
    intent: Read a card's PAN and CVV
    question: How do I decrypt a card's PAN and CVV with my own AES key?
  - id: PCI_getCardPin
    intent: Read a card's PIN
    question: Can I read a card's PIN with a signed challenge?
  - id: PCI_setCardPin
    intent: Set a card's PIN
    question: How do I change a card's PIN?
  - id: PCI_getPublicKey
    intent: Get the public key for encrypting session keys
    question: Where do I get the RSA public key to encrypt an AES session key?
  phrasing_ops: 5
  slug: gnosis-pay-pci-api
- baseURL: https://core.prod.gnosispay.com/user-api
  baseurl_source: declared
  description: The Phone API from Gnosis Pay — 2 operation(s) for phone.
  name: Gnosis Pay Phone API
  phrasing_intents:
  - id: Phone_getPhone
    intent: Get the user's phone number
    question: What phone number is on file for the user?
  - id: Phone_createPhone
    intent: Set the user's phone number
    question: How do I set the user's phone number?
  - id: Phone_updatePhone
    intent: Update the user's phone number
    question: Can I change the user's phone number without creating a cardholder?
  - id: Phone_requestVerification
    intent: Request a phone verification code
    question: How do I send a one-time code to verify a phone number?
  phrasing_ops: 4
  slug: gnosis-pay-phone-api
- baseURL: https://core.prod.gnosispay.com/user-api
  baseurl_source: declared
  description: The Source of Funds API from Gnosis Pay — 1 operation(s) for source of funds.
  name: Gnosis Pay Source of Funds API
  phrasing_intents:
  - id: SourceOfFunds_getQuestions
    intent: Get the Source of Funds questionnaire
    question: What questions do I need to answer about my source of funds?
  - id: SourceOfFunds_submitAnswers
    intent: Submit answers to the Source of Funds questionnaire
    question: How do I submit my answers to the source of funds questionnaire?
  phrasing_ops: 2
  slug: gnosis-pay-source-of-funds-api
- baseURL: https://core.prod.gnosispay.com/user-api
  baseurl_source: declared
  description: The Terms API from Gnosis Pay — 2 operation(s) for terms.
  name: Gnosis Pay Terms API
  phrasing_intents:
  - id: Terms_list
    intent: List available terms types and versions
    question: What terms types are available and which version is current?
  - id: UserTerms_acceptUserTerms
    intent: Accept terms
    question: How do I accept the terms I've been presented with?
  - id: UserTerms_getUserTerms
    intent: Check my terms acceptance status
    question: Have I accepted the current terms?
  phrasing_ops: 3
  slug: gnosis-pay-terms-api
- baseURL: https://core.prod.gnosispay.com/user-api
  baseurl_source: declared
  description: The User Account API from Gnosis Pay — 2 operation(s) for user account.
  name: Gnosis Pay User Account API
  phrasing_intents:
  - id: User_createUserAccount
    intent: Create an account for me
    question: How do I create an account for the authenticated user?
  - id: User_getUserAccount
    intent: Get my account details
    question: What are my account details?
  - id: User_getUserAccountLimit
    intent: Get my daily spending limit
    question: What is my daily spending limit?
  - id: User_setUserAccountLimit
    intent: Set my daily spending limit
    question: How do I cap my daily spending?
  phrasing_ops: 4
  slug: gnosis-pay-user-account-api
- baseURL: https://core.prod.gnosispay.com/user-api
  baseurl_source: declared
  description: The User API from Gnosis Pay — 2 operation(s) for user.
  name: Gnosis Pay User API
  phrasing_intents:
  - id: User_registerUser
    intent: Register a new user
    question: How do I sign up a new user and get a JWT?
  - id: User_getUser
    intent: Get the current user
    question: Who is the user I'm authenticated as?
  - id: User_getUserOnboarding
    intent: Check onboarding status
    question: What onboarding step am I on?
  phrasing_ops: 3
  slug: gnosis-pay-user-api
- baseURL: https://core.prod.gnosispay.com/user-api
  baseurl_source: declared
  description: The User Movements API from Gnosis Pay — 5 operation(s) for user movements.
  name: Gnosis Pay User Movements API
  phrasing_intents:
  - id: User_getUserBalancesV2
    intent: Get my spendable balances per currency
    question: How much spendable balance do I have in each currency?
  - id: User_getUserDeposits
    intent: List my deposit history
    question: How much have I deposited into my account?
  - id: User_getUserStatement
    intent: Get my account statement
    question: What transactions have moved through my account?
  - id: User_createUserWithdrawal
    intent: Withdraw funds
    question: How do I withdraw funds from my account?
  - id: User_getUserWithdrawals
    intent: List my withdrawal history
    question: Have my withdrawals gone through?
  phrasing_ops: 5
  slug: gnosis-pay-user-movements-api
- baseURL: https://core.prod.gnosispay.com/user-api
  baseurl_source: declared
  description: The 3 DS API from Gnosis Pay — 4 operation(s) for 3 ds.
  name: Gnosis Pay 3 DS API
  phrasing_intents:
  - id: ThreeDS_list
    intent: List 3D Secure challenges
    question: Which 3D Secure challenges are pending for a cardholder?
  - id: ThreeDS_get
    intent: Get a 3D Secure challenge
    question: What are the details of one 3D Secure challenge?
  - id: ThreeDS_decide
    intent: Decide on a 3D Secure challenge
    question: How does a cardholder approve or decline a 3D Secure challenge?
  - id: ThreeDS_createDecisionChallenge
    intent: Create a 3D Secure decision challenge
    question: How do I ask a cardholder to decide on a 3D Secure challenge?
  phrasing_ops: 4
  slug: gnosis-pay-3-ds-api
artifact_total: 64
asyncapis:
- description: ''
  name: Gnosis Pay Webhooks
  slug: gnosis-pay-webhooks
common:
- group: other
  href: https://artifacts.apis.io/gnosis-pay/capabilities/gnosis-pay-capability-edges.yml
  title: Gnosis Pay Business Capability Map
  type: CapabilityMap
  url: capabilities/gnosis-pay-capability-edges.yml
- group: start
  title: ''
  type: Login
  url: https://app.gnosispay.com/signin
- group: other
  href: https://artifacts.apis.io/gnosis-pay/vendors/gnosis-pay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gnosis-pay-vendors.yml
- group: agent
  href: https://artifacts.apis.io/gnosis-pay/agentic-access/gnosis-pay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gnosis-pay-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gnosis-pay/rules/gnosis-pay-rules.yml
  title: ''
  type: Spectral
  url: rules/gnosis-pay-rules.yml
- group: design
  href: https://artifacts.apis.io/gnosis-pay/json-ld/gnosis-pay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gnosis-pay-context.jsonld
- group: design
  href: https://artifacts.apis.io/gnosis-pay/vocabulary/gnosis-pay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gnosis-pay-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gnosis-pay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gnosis-pay/asyncapi/gnosis-pay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gnosis-pay-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gnosis-pay/data-model/gnosis-pay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gnosis-pay-data-model.yml
- group: start
  href: https://artifacts.apis.io/gnosis-pay/sandbox/gnosis-pay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gnosis-pay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/gnosis-pay/errors/gnosis-pay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gnosis-pay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gnosis-pay/conformance/gnosis-pay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gnosis-pay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gnosis-pay/llms/gnosis-pay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gnosis-pay-llms.txt
- group: other
  href: https://artifacts.apis.io/gnosis-pay/a2a/gnosis-pay-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gnosis-pay-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gnosis-pay/well-known/gnosis-pay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gnosis-pay-well-known.yml
- group: other
  href: https://artifacts.apis.io/gnosis-pay/hosts/gnosis-pay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gnosis-pay-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.gnosispay.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gnosispay.com/
- group: company
  title: ''
  type: Newsroom
  url: https://gnosispay.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gnosispay.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gnosispay.com/guides/onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gnosispay.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gnosispay.com/api-reference/auth/get-siwe-message
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gnosispay
- group: auth
  href: https://artifacts.apis.io/gnosis-pay/authentication/gnosis-pay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gnosis-pay-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gnosis-pay/security/gnosis-pay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gnosis-pay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gnosispay.com/
- group: company
  title: ''
  type: Blog
  url: https://gnosispay.com/blog
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gnosispay.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gnosispay.com/.well-known/skills/index.json
created: '2026-10-27'
description: Gnosis Pay is a decentralized payments network that removes the barriers between traditional finance and decentralized finance. It enables stablecoin‑backed card programs, seamless on‑ramp and off‑ramp solutions, and provides APIs for merchants and developers to integrate crypto payments, manage wallets, and comply with regulatory standards across multiple jurisdictions.
image: https://framerusercontent.com/assets/fjGAFaeqps5ZhiChsXMozeemvc.png
json_schemas:
- name: AcceptUserTermsRequest
  property_count: 1
  slug: gnosis-pay-accept-user-terms-request
- name: AcceptUserTermsSuccess
  property_count: 1
  slug: gnosis-pay-accept-user-terms-success
- name: AccountBalancesV2Response
  property_count: 1
  slug: gnosis-pay-account-balances-v2-response
- name: AccountLimit
  property_count: 7
  slug: gnosis-pay-account-limit
- name: Account
  property_count: 14
  slug: gnosis-pay-account
- name: CardLimit
  property_count: 7
  slug: gnosis-pay-card-limit
- name: CreateVirtualCardRequest
  property_count: 2
  slug: gnosis-pay-create-virtual-card-request
- name: CreateVirtualCardSuccess
  property_count: 1
  slug: gnosis-pay-create-virtual-card-success
- name: CreateWithdrawalRequest
  property_count: 2
  slug: gnosis-pay-create-withdrawal-request
- name: CreateWithdrawalSuccess
  property_count: 1
  slug: gnosis-pay-create-withdrawal-success
- name: GetPhoneResponse
  property_count: 2
  slug: gnosis-pay-get-phone-response
- name: GetSiweMessageResponse
  property_count: 2
  slug: gnosis-pay-get-siwe-message-response
- name: GetSOFQuestionsResponse
  property_count: 2
  slug: gnosis-pay-get-sofquestions-response
- name: GetTermsResponse
  property_count: 1
  slug: gnosis-pay-get-terms-response
- name: GetUserDepositsResponse
  property_count: 1
  slug: gnosis-pay-get-user-deposits-response
- name: GetUserResponse
  property_count: 9
  slug: gnosis-pay-get-user-response
- name: GetUserStatementResponse
  property_count: 2
  slug: gnosis-pay-get-user-statement-response
- name: GetUserTermsResponse
  property_count: 1
  slug: gnosis-pay-get-user-terms-response
- name: GetUserWithdrawalsResponse
  property_count: 1
  slug: gnosis-pay-get-user-withdrawals-response
- name: HealthResponse
  property_count: 1
  slug: gnosis-pay-health-response
- name: ImportPartnerApplicantRequest
  property_count: 2
  slug: gnosis-pay-import-partner-applicant-request
- name: ImportPartnerApplicantResponse
  property_count: 2
  slug: gnosis-pay-import-partner-applicant-response
- name: ListCardsSuccess
  property_count: 1
  slug: gnosis-pay-list-cards-success
- name: LogoutRequest
  property_count: 1
  slug: gnosis-pay-logout-request
- name: OnboardingStatus
  property_count: 0
  slug: gnosis-pay-onboarding-status
- name: PciChallengeResponse
  property_count: 4
  slug: gnosis-pay-pci-challenge-response
- name: PciPublicKeyResponse
  property_count: 2
  slug: gnosis-pay-pci-public-key-response
- name: PhoneVerificationSuccess
  property_count: 1
  slug: gnosis-pay-phone-verification-success
- name: RefreshRequest
  property_count: 1
  slug: gnosis-pay-refresh-request
- name: RefreshSuccess
  property_count: 3
  slug: gnosis-pay-refresh-success
- name: RequestPhoneVerificationRequest
  property_count: 1
  slug: gnosis-pay-request-phone-verification-request
- name: SetCardLimitRequest
  property_count: 2
  slug: gnosis-pay-set-card-limit-request
- name: SubmitSOFAnswersRequest
  property_count: 1
  slug: gnosis-pay-submit-sofanswers-request
- name: SubmitSOFAnswersSuccess
  property_count: 1
  slug: gnosis-pay-submit-sofanswers-success
- name: ThreeDSChallengeDetailResponse
  property_count: 2
  slug: gnosis-pay-three-dschallenge-detail-response
- name: ThreeDSChallengeListResponse
  property_count: 2
  slug: gnosis-pay-three-dschallenge-list-response
- name: ThreeDSDecisionChallengeResponse
  property_count: 4
  slug: gnosis-pay-three-dsdecision-challenge-response
- name: ThreeDSDecisionRequest
  property_count: 1
  slug: gnosis-pay-three-dsdecision-request
- name: UpdatePhoneRequest
  property_count: 2
  slug: gnosis-pay-update-phone-request
- name: UpdatePhoneSuccess
  property_count: 1
  slug: gnosis-pay-update-phone-success
- name: VerifySiweRequest
  property_count: 3
  slug: gnosis-pay-verify-siwe-request
- name: VerifySiweSuccess
  property_count: 3
  slug: gnosis-pay-verify-siwe-success
jsonld:
- class_count: 120
  name: Gnosis Pay Context
  property_count: 93
  slug: gnosis-pay-context
layout: provider
modified: '2026-10-27'
name: Gnosis Pay
nav: Providers
network: true
overview: 'Gnosis Pay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Auth API, Cards API, Health API, and 9 more. Tagged areas include Company, Payments, Cryptocurrency, and Stablecoins.


  The Gnosis Pay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Gnosis Pay''s developer surface includes sandbox, support, changelog, getting-started guide, documentation, API reference, authentication, and 24 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Gnosis Pay API Rules
  rule_count: 56
  severity_counts:
    error: 41
    hint: 0
    info: 6
    warn: 9
  slug: gnosis-pay-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 19.5
      score: 13.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.87
  coverage:
    artifact_dirs: 33
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 48.3
    discoverability: 66.1
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gnosis-pay/gnosis-pay-2026-11-03T132853.png
security:
- kind: authentication
  name: Gnosis Pay Authentication
  slug: gnosis-pay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gnosis Pay Domain Security
  slug: gnosis-pay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: gnosis-pay-create-virtual-card-and-list-cards
  slug: gnosis-pay-create-virtual-card-and-list-cards
  url: https://artifacts.apis.io/gnosis-pay/skills/gnosis-pay-create-virtual-card-and-list-cards.md
- name: gnosis-pay-register-and-fetch-user
  slug: gnosis-pay-register-and-fetch-user
  url: https://artifacts.apis.io/gnosis-pay/skills/gnosis-pay-register-and-fetch-user.md
- name: gnosis-pay-source-of-funds
  slug: gnosis-pay-source-of-funds
  url: https://artifacts.apis.io/gnosis-pay/skills/gnosis-pay-source-of-funds.md
- name: gnosis-pay-user-movements-overview
  slug: gnosis-pay-user-movements-overview
  url: https://artifacts.apis.io/gnosis-pay/skills/gnosis-pay-user-movements-overview.md
slug: gnosis-pay
tags:
- Company
- Payments
- Cryptocurrency
- Stablecoins
website: https://gnosispay.com/
---
