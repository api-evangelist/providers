---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Single API onto the SIX financial data universe - real-time, intraday, end-of-day, and historical pricing across asset classes, reference data, corporate actions, tax, and ESG datasets from 900+ price
  name: SIX Web API
  slug: six-web-api
- description: REST/JSON bulk retrieval of the entire SIX financial data catalog - corporate actions, equities and fixed income reference data, and end-of-day pricing - as full extracts or delta updates since a give
  name: SIX Bulk API
  slug: six-bulk-api
- description: Switzerland's open banking platform connecting banks and third-party service providers over RESTful JSON/XML APIs with OAuth consent flows - Account Information Services (AIS), Payment Submission Serv
  name: SIX bLink API
  slug: blink-api
- baseURL: https://api.six-group.com/api/debix/bank/v2
  baseurl_source: declared
  description: REST API for card issuers on the debiX debit and mobile payment platform - transaction processing, card token lifecycle, push notifications, and bulk operations - with publicly downloadable OpenAPI 3.
  name: SIX Debi X API
  phrasing_intents:
  - id: orderCard
    intent: Order a new card
    question: How do I order a new physical or virtual card?
  - id: mutateCardDetails
    intent: Update card details (legacy endpoint)
    question: Can I change a card's details through the older /cards endpoint?
  - id: reverseCardOrder
    intent: Reverse a card order (token path)
    question: Can I cancel a card order using the card token path?
  - id: getCardDetails
    intent: Get a card's details by token
    question: What are the details of a card when I have its token?
  - id: putCardsByCardToken
    intent: Update a card's details by token
    question: Can I update a card's details using its card token?
  - id: updateCardStatus
    intent: Change a card's status
    question: How do I block or reactivate a card?
  - id: getCardCredentials
    intent: Get a card's PAN and CVV
    question: Can I retrieve the PAN and CVV of a card?
  - id: getPin
    intent: Get a card's PIN
    question: How do I get the PIN of a card?
  phrasing_ops: 25
  slug: debix-api
- baseURL: https://api.six-group.com/api/debix-auth/provider-auth/v2
  baseurl_source: declared
  description: Bidirectional authentication API pair between SIX and auth providers supporting the 3DS out-of-band (OOB) authentication flow for debiX debit cards, with publicly downloadable OpenAPI definitions cove
  name: SIX debiX Auth Provider API
  phrasing_intents:
  - id: authenticationRequest
    intent: Start 3D Secure authentication
    question: How do I kick off 3D Secure authentication for a card transaction?
  - id: authenticationRequestCancel
    intent: Cancel 3D Secure authentication
    question: How do I cancel 3D Secure authentication that is still in progress?
  phrasing_ops: 2
  slug: debix-auth-provider-api
- baseURL: https://api.six-group.com/api/epcd/bankmaster/v3
  baseurl_source: declared
  description: Master data required for electronic payments in Switzerland - bank master records in JSON and CSV plus IBAN tooling - published openly on the SIX API portal; the documented production endpoints respon
  name: Swiss Bank Master API
  phrasing_intents:
  - id: getIbanInformation
    intent: Validate an IBAN and get bank details
    question: Is this IBAN valid and which bank account does it belong to?
  phrasing_ops: 1
  slug: swiss-bank-master-api
- baseURL: https://api.six-group.com/api/sic/pci_p/status/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Current operational status of the electronic payment services run by SIX Interbank Clearing Ltd, publicly documented with downloadable OpenAPI; GET /servicestatus on the documented production host ret
  name: SIC Service Status API
  phrasing_intents:
  - id: getServiceStatusJson
    intent: Get the status of SIX Interbank Clearing services
    question: Are the SIX Interbank Clearing payment services up and running?
  - id: headServiceStatusJson
    intent: Check the SIC service status without a body
    question: Can I check the SIC service status with just a HEAD request?
  phrasing_ops: 2
  slug: sic-service-status-api
- baseURL: https://api.six-group.com/api/epcd/clearingday/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Scheduling information for the electronic payment services provided by SIX Interbank Clearing Ltd - clearing day calendar lookups - publicly documented on the SIX API portal with a downloadable OpenAP
  name: SIC Clearing Day Calendar API
  phrasing_intents:
  - id: getClearingDayCalendarJson
    intent: Get the clearing day calendar as JSON
    question: What are the clearing day events for a given day?
  - id: headClearingDayCalendarJson
    intent: Check the clearing day calendar JSON size
    question: How big is the calendar JSON file?
  - id: getClearingDayCalendarCsv
    intent: Download the clearing day calendar as CSV
    question: Can I download the calendar as a CSV file?
  - id: headClearingDayCalendarCsv
    intent: Check the clearing day calendar file
    question: Is the clearing day calendar file available today?
  phrasing_ops: 4
  slug: sic-clearing-day-calendar-api
- baseURL: https://api.six-group.com/custody/cockpit/setlInfo/v1
  baseurl_source: declared
  description: Security settlement information reporting from the SIX custody cockpit for the Swiss market, publicly documented on the SIX API portal with a downloadable OpenAPI 3.0 definition (CC BY-ND 4.0 licensed
  name: Settlement Info Reporting API
  phrasing_intents:
  - id: getDetailedSettlementInfo
    intent: Get detailed settlement info for a security
    question: What settlement instructions does a security need?
  phrasing_ops: 1
  slug: settlement-info-reporting-api
- baseURL: https://api.six-group.com/api/debix/bank/v2
  baseurl_source: declared
  description: 3DS lifecycle, 3DS details, OTRC order.
  name: SIX 3 DS API
  phrasing_intents:
  - id: threeDsRegister
    intent: Register a card for 3D Secure
    question: How do I register a card for 3D Secure?
  - id: threeDsUpdate
    intent: Update 3D Secure data for a card
    question: How do I change the 3D Secure settings on a card?
  - id: threeDsDelete
    intent: Deregister a card from 3D Secure
    question: How do I remove a card from 3D Secure?
  - id: threeDsDetails
    intent: Get 3D Secure details for a card
    question: What 3D Secure details are registered for a card?
  - id: otrcOrder
    intent: Order an online 3D Secure registration code
    question: How do I get an online one-time 3D Secure registration code?
  - id: otrcOrderDatamailer
    intent: Order a 3D Secure registration code by datamailer
    question: Can I send a 3D Secure registration code by datamailer?
  - id: postCards3ds
    intent: Register a card for 3D Secure (legacy endpoint)
    question: Can I register a card for 3D Secure through the legacy /cards/3ds endpoint?
  - id: putCards3ds
    intent: Update 3D Secure data (legacy endpoint)
    question: Can I update 3D Secure data through the legacy /cards/3ds endpoint?
  phrasing_ops: 12
  slug: six-group-3-ds-api
- baseURL: https://api.six-group.com/api/debix/bank/v2
  baseurl_source: declared
  conformant_ops: 2
  description: '**Bankmaster API** All public REST endpoints of the bank master data are located here, such as the bank master data as JSON and downloadable files.'
  name: SIX Bank Master API
  phrasing_intents:
  - id: getBankmaster
    intent: Get the Swiss bank master data as JSON
    question: Which Swiss banks are listed in the bank master?
  - id: headBankmaster
    intent: Check the bank master JSON without downloading it
    question: Is the bank master JSON available before I download it?
  - id: getBankmasterCsv
    intent: Download the Swiss bank master as a CSV
    question: Where can I download the Swiss bank master as a CSV file?
  - id: headBankmasterCsv
    intent: Check the bank master CSV without downloading it
    question: Can I check the bank master CSV file size before downloading it?
  - id: getBankmasterJson
    intent: Get the Swiss bank master as a JSON object
    question: Can I fetch the bank master data as a JSON object?
  - id: headBankmasterJson
    intent: Get the bank master data update timestamp
    question: When did the Swiss bank master data file last update?
  phrasing_ops: 6
  slug: six-group-bank-master-api
artifact_total: 39
asyncapis:
- description: ''
  name: Six Group Debix Push Webhooks
  slug: six-group-debix-push-webhooks
collections:
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS API'
  slug: open-six-group-3ds-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS 3DS Authentication API'
  slug: open-six-group-3ds-authentication-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS Alias Directory (Beta) API'
  slug: open-six-group-alias-directory-beta-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS Authentication callback API'
  slug: open-six-group-authentication-callback-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS bankmaster API'
  slug: open-six-group-bankmaster-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS BulkSubscriptionManagement API'
  slug: open-six-group-bulksubscriptionmanagement-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS BulkSubscriptionResults API'
  slug: open-six-group-bulksubscriptionresults-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS calendar API'
  slug: open-six-group-calendar-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS Card Management API'
  slug: open-six-group-card-management-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS Card Usage API'
  slug: open-six-group-card-usage-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS Click to Pay Issuer Offered API'
  slug: open-six-group-click-to-pay-issuer-offered-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS debiX PUSH Management (Beta) API'
  slug: open-six-group-debix-push-management-beta-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS Deprecated API'
  slug: open-six-group-deprecated-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS DetailedSettlementInformation API'
  slug: open-six-group-detailedsettlementinformation-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS Health check API'
  slug: open-six-group-health-check-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS healthcheck API'
  slug: open-six-group-healthcheck-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS iban API'
  slug: open-six-group-iban-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS status API'
  slug: open-six-group-status-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS Token Lifecycle Management API'
  slug: open-six-group-token-lifecycle-management-api
- collection_type: open
  name: 'debiX Auth Provider API: Provider-to-SIX 3DS Token Provisioning API'
  slug: open-six-group-token-provisioning-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.six-group.com/en/blog.html
- group: company
  title: ''
  type: BlogRSS
  url: https://www.six-group.com/en/blog.rss.xml
- group: other
  href: https://artifacts.apis.io/six-group/capabilities/six-group-capability-edges.yml
  title: SIX Business Capability Map
  type: CapabilityMap
  url: capabilities/six-group-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/six-group/security/six-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/six-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/six-group/security/six-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/six-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.six-group.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.six-group.com/en/home.html
- group: docs
  title: ''
  type: Documentation
  url: https://apiportal.six-group.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/six-group
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sixgroup
- group: company
  title: ''
  type: Blog
  url: https://www.six-group.com/en/newsroom.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.six-group.com/en/services/legal/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.six-group.com/en/services/legal/privacy-statement.html
- group: operate
  title: ''
  type: Support
  url: https://www.six-group.com/en/contacts.html
- group: build
  href: https://artifacts.apis.io/six-group/packages/six-group-packages.yml
  title: ''
  type: Packages
  url: packages/six-group-packages.yml
- group: design
  href: https://artifacts.apis.io/six-group/components/six-group-components.yml
  title: ''
  type: Components
  url: components/six-group-components.yml
- group: agent
  href: https://artifacts.apis.io/six-group/well-known/six-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/six-group-well-known.yml
- group: auth
  href: https://artifacts.apis.io/six-group/well-known/six-group-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/six-group-security.txt
- group: agent
  href: https://artifacts.apis.io/six-group/mcp/six-group-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/six-group-mcp.yml
- group: agent
  href: https://artifacts.apis.io/six-group/llms/six-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/six-group-llms.txt
- group: design
  href: https://artifacts.apis.io/six-group/conformance/six-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/six-group-conformance.yml
- group: design
  href: https://artifacts.apis.io/six-group/errors/six-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/six-group-problem-types.yml
- group: design
  href: https://artifacts.apis.io/six-group/lifecycle/six-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/six-group-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/six-group/lifecycle/six-group-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/six-group-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/six-group/authentication/six-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/six-group-authentication.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/six-group
- group: start
  href: https://artifacts.apis.io/six-group/sandbox/six-group-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/six-group-sandbox.yml
- group: design
  href: https://artifacts.apis.io/six-group/conventions/six-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/six-group-conventions.yml
- group: operate
  href: https://artifacts.apis.io/six-group/changelog/six-group-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/six-group-changelog.yml
- group: design
  href: https://artifacts.apis.io/six-group/data-model/six-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/six-group-data-model.yml
- group: design
  href: https://artifacts.apis.io/six-group/asyncapi/six-group-debix-push-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/six-group-debix-push-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/six-group/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.six-group.com/en/home.html
- group: docs
  title: ''
  type: APIReference
  url: https://apiportal.six-group.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.debix.six-group.com/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://apiportal.six-group.com/register
- group: build
  title: ''
  type: Postman
  url: https://docs.blink.six-group.com/docs/downloads
- group: commercial
  href: https://artifacts.apis.io/six-group/terms/six-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/six-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/six-group/privacy/six-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/six-group-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/six-group/data-license/six-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/six-group-data-license.yml
created: '2026-07-21'
description: SIX operates the financial market infrastructure of Switzerland and Spain, including SIX Swiss Exchange, BME, and Swiss interbank clearing and securities services, alongside SIX Financial Information, one of the largest global market data vendors. It sells real-time, intraday, end-of-day, and historical pricing, reference data, corporate actions, and regulatory/ESG datasets from more than 900 price sources, delivered via the SIX Web API (REST/JSON, GraphQL, WebSocket), the SIX Bulk API, streaming Market Data Feed, SIX Flex and Valordata Feed files, and Snowflake cloud shares. A public developer portal at developer.six-group.com fronts the bLink open banking platform, the debiX debit card API, and a shared Kong-based API catalog with Swiss interbank clearing and settlement APIs. Financial data access is enterprise and sales-gated with MTLS certificate authentication, while several Swiss payment infrastructure APIs are publicly documented with downloadable OpenAPI.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/six-group.png
layout: provider
modified: '2026-10-06'
name: SIX
nav: Providers
network: true
overview: 'SIX publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including bLink API, Debi X API, debiX Auth Provider API, and 8 more. Tagged areas include Finance, Market Data, Stocks, Reference Data, and Corporate Actions.


  The SIX catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SIX''s developer surface includes engineering blog, developer portal, documentation, support, authentication, sandbox, changelog, and 33 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: SIX API Rules
  rule_count: 59
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 13
  slug: six-group-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.78
      facet: regulatory
      mean: 20.4
      score: 32.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.18
  coverage:
    artifact_dirs: 34
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 57.0
    developer_ergonomics: 69.2
    discoverability: 69.6
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 53.2
  provenance:
    conformance: first-party
    contracts:
      callable: 94.7
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 32.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/six-group/six-group-2026-07-22T202623.png
security:
- kind: authentication
  name: SIX Authentication
  slug: six-group-authentication
  summary_line: mutualTLS/oauth2/none · 6 schemes
- kind: domain-security
  name: SIX Domain Security
  slug: six-group-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SIX Vulnerability Disclosure
  slug: six-group-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Order and manage a debiX debit card
  slug: six-group-debix-card-issuance
  url: https://artifacts.apis.io/six-group/skills/six-group-debix-card-issuance.md
- name: Check Swiss interbank clearing status and clearing days
  slug: six-group-sic-operational-check
  url: https://artifacts.apis.io/six-group/skills/six-group-sic-operational-check.md
- name: Look up Swiss bank master and IBAN data
  slug: six-group-swiss-bank-lookup
  url: https://artifacts.apis.io/six-group/skills/six-group-swiss-bank-lookup.md
slug: six-group
tags:
- Finance
- Market Data
- Stocks
- Reference Data
- Corporate Actions
- Real-Time
- Exchange
- Open Banking
- Payments
- Switzerland
website: https://www.six-group.com/
---
