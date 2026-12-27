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
    idempotency: false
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
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 68
  human_in_the_loop: 0
  name: PayCaddy Agentic Access
  operation_count: 92
  slug: paycaddy-agentic-access
  summary_line: 92 operations · 68 acting
api_count: 1
apis:
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The ACHTokenGeneration API from PayCaddy, for achtokengeneration.
  name: PayCaddy ACH Token Generation API
  slug: paycaddy-achtokengeneration-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The ApiKeyAuxAdd API from PayCaddy, for apikeyauxadd.
  name: PayCaddy API Key Aux Add API
  slug: paycaddy-apikeyauxadd-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The ApiKeyBlock API from PayCaddy, for apikeyblock.
  name: PayCaddy API Key Block API
  slug: paycaddy-apikeyblock-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The BlockListC42 API from PayCaddy, for blocklistc42.
  name: PayCaddy Block List C42 API
  slug: paycaddy-blocklistc42-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The CardLink API from PayCaddy, for cardlink.
  name: PayCaddy Card Link API
  slug: paycaddy-cardlink-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The cardOperation API from PayCaddy, for cardoperation.
  name: PayCaddy Card Operation API
  slug: paycaddy-cardoperation-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The CardsByWalletId API from PayCaddy, for cardsbywalletid.
  name: PayCaddy Cards By Wallet ID API
  slug: paycaddy-cardsbywalletid-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The ChangeExpirationValue API from PayCaddy, for changeexpirationvalue.
  name: PayCaddy Change Expiration Value API
  slug: paycaddy-changeexpirationvalue-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The ChangeInterestCredit API from PayCaddy, for changeinterestcredit.
  name: PayCaddy Change Interest Credit API
  slug: paycaddy-changeinterestcredit-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The ChargeBackEnlist API from PayCaddy, for chargebackenlist.
  name: PayCaddy Charge Back Enlist API
  slug: paycaddy-chargebackenlist-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The ChargeBackOperation API from PayCaddy, for chargebackoperation.
  name: PayCaddy Charge Back Operation API
  slug: paycaddy-chargebackoperation-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The ChargeBackStatusChange API from PayCaddy, for chargebackstatuschange.
  name: PayCaddy Charge Back Status Change API
  slug: paycaddy-chargebackstatuschange-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The CheckCreditOperation API from PayCaddy, for checkcreditoperation.
  name: PayCaddy Check Credit Operation API
  slug: paycaddy-checkcreditoperation-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The debitCard API from PayCaddy, for debitcard.
  name: PayCaddy Debit Card API
  slug: paycaddy-debitcard-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The EndUserSRv2 API from PayCaddy, for endusersrv2.
  name: PayCaddy End User S Rv2 API
  slug: paycaddy-endusersrv2-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The EndUserv2 API from PayCaddy, for enduserv2.
  name: PayCaddy End Userv2 API
  slug: paycaddy-enduserv2-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The GetSettledValue API from PayCaddy, for getsettledvalue.
  name: PayCaddy Get Settled Value API
  slug: paycaddy-getsettledvalue-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The MCCOperations API from PayCaddy, for mccoperations.
  name: PayCaddy MCC Operations API
  slug: paycaddy-mccoperations-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The MerchantUserSRv2 API from PayCaddy, for merchantusersrv2.
  name: PayCaddy Merchant User S Rv2 API
  slug: paycaddy-merchantusersrv2-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The MerchantUserv2 API from PayCaddy, for merchantuserv2.
  name: PayCaddy Merchant Userv2 API
  slug: paycaddy-merchantuserv2-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The notificationenlist API from PayCaddy, for notificationenlist.
  name: PayCaddy Notificationenlist API
  slug: paycaddy-notificationenlist-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The payIn API from PayCaddy, for payin.
  name: PayCaddy Pay In API
  slug: paycaddy-payin-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The payOut API from PayCaddy, for payout.
  name: PayCaddy Pay Out API
  slug: paycaddy-payout-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The prepaidCard API from PayCaddy, for prepaidcard.
  name: PayCaddy Prepaid Card API
  slug: paycaddy-prepaidcard-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The ReportPayCredit API from PayCaddy, for reportpaycredit.
  name: PayCaddy Report Pay Credit API
  slug: paycaddy-reportpaycredit-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The ReportPayCreditCapital API from PayCaddy, for reportpaycreditcapital.
  name: PayCaddy Report Pay Credit Capital API
  slug: paycaddy-reportpaycreditcapital-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The TransactionDetailList API from PayCaddy, for transactiondetaillist.
  name: PayCaddy Transaction Detail List API
  slug: paycaddy-transactiondetaillist-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The TransactionDetailListByWallet API from PayCaddy, for transactiondetaillistbywallet.
  name: PayCaddy Transaction Detail List By Wallet API
  slug: paycaddy-transactiondetaillistbywallet-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The TransactionDetailListByWalletCredit API from PayCaddy, for transactiondetaillistbywalletcredit.
  name: PayCaddy Transaction Detail List By Wallet Credit API
  slug: paycaddy-transactiondetaillistbywalletcredit-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The TransactionDetailListByWalletv2 API from PayCaddy, for transactiondetaillistbywalletv2.
  name: PayCaddy Transaction Detail List By Walletv2 API
  slug: paycaddy-transactiondetaillistbywalletv2-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The transfer API from PayCaddy, for transfer.
  name: PayCaddy Transfer API
  slug: paycaddy-transfer-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The userOperation API from PayCaddy, for useroperation.
  name: PayCaddy User Operation API
  slug: paycaddy-useroperation-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The UserUpdateData API from PayCaddy, for userupdatedata.
  name: PayCaddy User Update Data API
  slug: paycaddy-userupdatedata-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The wallet API from PayCaddy, for wallet.
  name: PayCaddy Wallet API
  slug: paycaddy-wallet-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The WalletCredit API from PayCaddy, for walletcredit.
  name: PayCaddy Wallet Credit API
  slug: paycaddy-walletcredit-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The WalletDescriptionUpdate API from PayCaddy, for walletdescriptionupdate.
  name: PayCaddy Wallet Description Update API
  slug: paycaddy-walletdescriptionupdate-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The WalletLimitPayInUpdate API from PayCaddy, for walletlimitpayinupdate.
  name: PayCaddy Wallet Limit Pay In Update API
  slug: paycaddy-walletlimitpayinupdate-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The WalletsPerUserId API from PayCaddy, for walletsperuserid.
  name: PayCaddy Wallets Per User ID API
  slug: paycaddy-walletsperuserid-api
- baseURL: https://lab.api.paycaddy.dev/
  baseurl_source: declared
  description: The Credit card API from PayCaddy, for credit card.
  name: PayCaddy Credit card API
  slug: paycaddy-credit-card-api
artifact_total: 57
asyncapis:
- description: ''
  name: Paycaddy Webhooks
  slug: paycaddy-webhooks
common:
- group: design
  href: https://artifacts.apis.io/paycaddy/asyncapi/paycaddy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paycaddy-webhooks.yml
- group: build
  href: https://artifacts.apis.io/paycaddy/integrations/paycaddy-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/paycaddy-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/paycaddy/agentic-access/paycaddy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paycaddy-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/paycaddy/rules/paycaddy-rules.yml
  title: ''
  type: Spectral
  url: rules/paycaddy-rules.yml
- group: design
  href: https://artifacts.apis.io/paycaddy/json-ld/paycaddy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paycaddy-context.jsonld
- group: design
  href: https://artifacts.apis.io/paycaddy/vocabulary/paycaddy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paycaddy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/paycaddy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paycaddy/data-model/paycaddy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paycaddy-data-model.yml
- group: operate
  href: https://artifacts.apis.io/paycaddy/changelog/paycaddy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paycaddy-changelog.yml
- group: design
  href: https://artifacts.apis.io/paycaddy/conventions/paycaddy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paycaddy-conventions.yml
- group: start
  href: https://artifacts.apis.io/paycaddy/sandbox/paycaddy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paycaddy-sandbox.yml
- group: design
  href: https://artifacts.apis.io/paycaddy/lifecycle/paycaddy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paycaddy-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/paycaddy/errors/paycaddy-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/paycaddy-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/paycaddy/errors/paycaddy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paycaddy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paycaddy/conformance/paycaddy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paycaddy-conformance.yml
- group: other
  href: https://artifacts.apis.io/paycaddy/overlays/paycaddy-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paycaddy-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/paycaddy/hosts/paycaddy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paycaddy-hosts.yml
- group: other
  href: https://artifacts.apis.io/paycaddy/vendors/paycaddy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paycaddy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/paycaddy/authentication/paycaddy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paycaddy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paycaddy/security/paycaddy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paycaddy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paycaddy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://paycaddy.com/en/developers/documentation.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paycaddy.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.paycaddy.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://paycaddy.com/en/blog/index.html
- group: operate
  title: ''
  type: Support
  url: https://support.paycaddy.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paycaddy
- group: company
  title: ''
  type: LinkedIn
  url: https://pa.linkedin.com/company/paycaddy
- group: operate
  title: ''
  type: Contact
  url: https://paycaddy.com/en/company/contact.html
- group: company
  title: ''
  type: About
  url: https://paycaddy.com/en/company/about.html
created: '2026-12-23'
description: PayCaddy is a Y Combinator-backed (W22) fintech infrastructure company for Latin America, headquartered in Panama, offering cards-as-a-service, BIN sponsorship and wallets-as-a-service. Its API-first card issuing platform lets businesses create natural and legal users with KYC, open wallets, issue debit, prepaid and credit Mastercard cards, move funds through pay-ins, pay-outs and transfers, apply transactional controls, and receive transaction and credit notifications by webhook. PayCaddy also sells Express, a white-label platform with a back office, branded web app and WhatsApp banking chatbot.
image: https://paycaddy.com/paycaddy-logo/og-image.png
json_schemas:
- name: endUserSRv2Response
  property_count: 19
  slug: paycaddy-end-user-srv2-response
- name: endUserv2Response
  property_count: 17
  slug: paycaddy-end-userv2-response
- name: merchantUserSRv2PostRequest
  property_count: 16
  slug: paycaddy-merchant-user-srv2-post-request
- name: merchantUserSRv2Response
  property_count: 20
  slug: paycaddy-merchant-user-srv2-response
- name: merchantUserv2PostRequest
  property_count: 16
  slug: paycaddy-merchant-userv2-post-request
- name: merchantUserv2Response
  property_count: 20
  slug: paycaddy-merchant-userv2-response
jsonld:
- class_count: 120
  name: Paycaddy Context
  property_count: 124
  slug: paycaddy-context
layout: provider
modified: '2026-12-23'
name: PayCaddy
nav: Providers
network: true
overview: 'PayCaddy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including ACH Token Generation API, API Key Aux Add API, API Key Block API, and 36 more. Tagged areas include Company, Card Issuing, Payments, Fintech, and Banking as a Service.


  The PayCaddy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PayCaddy''s developer surface includes changelog, sandbox, authentication, documentation, engineering blog, support, and 24 more developer resources.'
plans:
- name: PayCaddy Plans Pricing
  plan_count: 0
  slug: paycaddy-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: PayCaddy Rate Limits
  slug: paycaddy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: PayCaddy API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: paycaddy-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.46
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 39
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PayCaddy Authentication
  slug: paycaddy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PayCaddy Domain Security
  slug: paycaddy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: paycaddy-card-controls
  slug: paycaddy-card-controls
  url: https://artifacts.apis.io/paycaddy/skills/paycaddy-card-controls.md
- name: paycaddy-fund-wallet-and-move-money
  slug: paycaddy-fund-wallet-and-move-money
  url: https://artifacts.apis.io/paycaddy/skills/paycaddy-fund-wallet-and-move-money.md
- name: paycaddy-onboard-end-user-and-issue-card
  slug: paycaddy-onboard-end-user-and-issue-card
  url: https://artifacts.apis.io/paycaddy/skills/paycaddy-onboard-end-user-and-issue-card.md
- name: paycaddy-register-webhooks
  slug: paycaddy-register-webhooks
  url: https://artifacts.apis.io/paycaddy/skills/paycaddy-register-webhooks.md
slug: paycaddy
tags:
- Company
- Card Issuing
- Payments
- Fintech
- Banking as a Service
- Wallets
- Latin America
- Mastercard
website: https://paycaddy.com/
---
