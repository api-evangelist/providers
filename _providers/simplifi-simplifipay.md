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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 31.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Simplifipay Agentic Access
  operation_count: 52
  slug: simplifi-simplifipay-agentic-access
  summary_line: 52 operations · 38 acting
api_count: 1
apis:
- baseURL: https://uat-lb.simplifipay.com
  baseurl_source: declared
  description: The Auth API from Simplifi/Simplifipay — 2 operation(s) for auth.
  name: Simplifi/Simplifipay Auth API
  phrasing_intents:
  - id: loginToGenerateJwtToken
    intent: Generate a company access token
    question: How do I get an access token to call the SimpliFi APIs?
  - id: loginToGenerateSdkAdminJwtToken
    intent: Generate an SDK admin token
    question: How do I get an SDK admin token for the SimpliFi SDK?
  phrasing_ops: 2
  slug: simplifi-simplifipay-auth-api
- baseURL: https://uat-lb.simplifipay.com
  baseurl_source: declared
  description: The Card API from Simplifi/Simplifipay — 12 operation(s) for card.
  name: Simplifi/Simplifipay Card API
  phrasing_intents:
  - id: listAllCards
    intent: List all cards
    question: Which cards exist under my company?
  - id: createACard
    intent: Issue a card to a user
    question: How do I issue a card to a user under a card program?
  - id: getCardDetails
    intent: Get a card's details
    question: What are the details of a specific card?
  - id: retrieveBalanceOnTheCard
    intent: Check a card's remaining balance
    question: How much money is left on a card?
  - id: activateACard
    intent: Activate an issued card
    question: How do I activate a card that has been issued but not yet activated?
  - id: manageCardStatus
    intent: Lock, disable or reissue a card
    question: How do I lock a card temporarily or disable it?
  - id: loadACard
    intent: Load funds onto an active card
    question: How do I add money to an active card?
  - id: unloadACard
    intent: Remove funds from a card back to its funding source
    question: How do I take money off a card and send it back to the funding source?
  phrasing_ops: 17
  slug: simplifi-simplifipay-card-api
- baseURL: https://uat-lb.simplifipay.com
  baseurl_source: declared
  description: The Card Program API from Simplifi/Simplifipay — 9 operation(s) for card program.
  name: Simplifi/Simplifipay Card Program API
  phrasing_intents:
  - id: createCardProgram
    intent: Create a card program
    question: How do I create a card program for issuing virtual and physical cards?
  - id: getCardProgram
    intent: Get a card program's details
    question: What are the details of a card program?
  - id: changeCardProgramStatus
    intent: Activate or suspend a card program
    question: How do I suspend a card program?
  - id: linkFundingSourceToCardProgram
    intent: Link a funding source to a card program
    question: How do I fund a card program with a bank account?
  - id: getBalanceOfFundingSource
    intent: Check a card program's funding source balance
    question: How much money is left in a card program's funding source?
  - id: transferFundsFromOneCardProgramToOther
    intent: Transfer funds between card programs
    question: Can I move funds from one card program to another?
  - id: raiseFundingDocumentUpload
    intent: Upload a proof-of-funds document
    question: How do I upload a proof of funds document before raising funding?
  - id: raiseFunding
    intent: Raise funding for a card program
    question: How do I request funds for a card program?
  phrasing_ops: 9
  slug: simplifi-simplifipay-card-program-api
- baseURL: https://uat-lb.simplifipay.com
  baseurl_source: declared
  description: The Fee API from Simplifi/Simplifipay — 5 operation(s) for fee.
  name: Simplifi/Simplifipay Fee API
  phrasing_intents:
  - id: addFeeConfiguration
    intent: Configure fees for a card program
    question: How do I charge a fee for a transaction type on a card program?
  - id: fetchFeeConfig
    intent: Get a fee configuration
    question: What fees are configured for a card program?
  - id: changeTheStatusOfFeeConfig
    intent: Activate or deactivate a fee configuration
    question: How do I turn a fee configuration on or off?
  - id: addFeeEventAgainstCardUuidInQueue
    intent: Queue a fee event on a card
    question: How do I queue a fee for a card?
  - id: applyFeeAgainstCardUuidPresentInQueue
    intent: Apply queued fees to a card
    question: How do I apply the fees that are queued on a card?
  phrasing_ops: 5
  slug: simplifi-simplifipay-fee-api
- baseURL: https://uat-lb.simplifipay.com
  baseurl_source: declared
  description: The Funding Source API from Simplifi/Simplifipay — 6 operation(s) for funding source.
  name: Simplifi/Simplifipay Funding Source API
  phrasing_intents:
  - id: createRuleGroupOnFundingAccount
    intent: Create a rule group on a funding account
    question: How do I set up a new rule group with transaction limits on a funding source?
  - id: updateRuleGroupOnFundingAccount
    intent: Update a rule group on a funding account
    question: How do I change the transaction limits on a funding account's rule group?
  - id: deleteRuleGroupOnFundingAccount
    intent: Delete a rule group from a funding account
    question: How do I remove a rule group from a funding source?
  - id: getRuleGroupsOnFundingAccount
    intent: List rule groups on a funding account
    question: Which rule groups are configured on a funding source?
  - id: appplyRuleGroupOnFundingAccount
    intent: Apply a rule group to a funding account
    question: How do I apply an existing rule group to a funding source?
  - id: removeRuleGroupOnFundingAccount
    intent: Remove a rule group from a funding account
    question: How do I detach a rule group from a funding source?
  phrasing_ops: 6
  slug: simplifi-simplifipay-funding-source-api
- baseURL: https://uat-lb.simplifipay.com
  baseurl_source: declared
  description: The Transaction API from Simplifi/Simplifipay — 3 operation(s) for transaction.
  name: Simplifi/Simplifipay Transaction API
  phrasing_intents:
  - id: listAllTransactions
    intent: List transactions over the last 90 days
    question: What transactions have been carried out on my card programs in the last 90 days?
  phrasing_ops: 1
  slug: simplifi-simplifipay-transaction-api
- baseURL: https://uat-lb.simplifipay.com
  baseurl_source: declared
  description: The User API from Simplifi/Simplifipay — 4 operation(s) for user.
  name: Simplifi/Simplifipay User API
  phrasing_intents:
  - id: listAllUsers
    intent: List company users
    question: Which users exist in my company's SimpliFi account?
  - id: createAUser
    intent: Create a company user
    question: How do I add a new employee to the company card program?
  - id: uploadDocument
    intent: Upload KYC documents for a user
    question: How do I upload an ID photo for a cardholder?
  - id: retrieveAUser
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: updateAUser
    intent: Update a user's details
    question: How do I correct a user's name or address?
  - id: deleteAUser
    intent: Deactivate a user
    question: How do I deactivate a user without deleting their data?
  - id: addUpdateAddressOfUser
    intent: Add or update a user's address
    question: How do I set a user's primary or delivery address?
  phrasing_ops: 7
  slug: simplifi-simplifipay-user-api
- baseURL: https://uat-lb.simplifipay.com
  baseurl_source: declared
  description: The Webhook API from Simplifi/Simplifipay — 4 operation(s) for webhook.
  name: Simplifi/Simplifipay Webhook API
  phrasing_intents:
  - id: getAllEvents
    intent: List webhook events
    question: Which webhook events have been fired for my account?
  - id: createAWebhook
    intent: Create a webhook
    question: How do I get webhook events posted to my own endpoint?
  - id: updateAWebhook
    intent: Update an existing webhook
    question: Can I change the endpoint or event types of a webhook I already created?
  - id: deleteAWebhook
    intent: Delete a webhook
    question: How do I stop webhook events from being sent to an endpoint?
  - id: updatesTheStatusOfWebhook
    intent: Enable or disable a webhook
    question: How do I pause a webhook without deleting it?
  phrasing_ops: 5
  slug: simplifi-simplifipay-webhook-api
artifact_total: 25
asyncapis:
- description: 'Outbound webhook events SimpliFi delivers to a client-configured HTTPS endpoint. Async model: an API call returns 2xx/202 on receipt; the outcome arrives here. Each delivery carries X-SimpliFi-Webhook'
  name: SimpliFi Webhooks
  slug: simplifi-simplifipay-webhooks-asyncapi
collections:
- collection_type: open
  name: SimpliFi Cards Auth API
  slug: open-simplifi-simplifipay-auth-api
- collection_type: open
  name: SimpliFi Cards Auth Card API
  slug: open-simplifi-simplifipay-card-api
- collection_type: open
  name: SimpliFi Cards Auth Card Program API
  slug: open-simplifi-simplifipay-card-program-api
- collection_type: open
  name: SimpliFi Cards Auth Document API
  slug: open-simplifi-simplifipay-document-api
- collection_type: open
  name: SimpliFi Cards Auth Fee API
  slug: open-simplifi-simplifipay-fee-api
- collection_type: open
  name: SimpliFi Cards Auth Funding Source API
  slug: open-simplifi-simplifipay-funding-source-api
- collection_type: open
  name: SimpliFi Cards Auth Transaction API
  slug: open-simplifi-simplifipay-transaction-api
- collection_type: open
  name: SimpliFi Cards Auth User API
  slug: open-simplifi-simplifipay-user-api
- collection_type: open
  name: SimpliFi Cards Auth Webhook API
  slug: open-simplifi-simplifipay-webhook-api
common:
- group: other
  href: https://artifacts.apis.io/simplifi-simplifipay/capabilities/simplifi-simplifipay-capability-edges.yml
  title: Simplifi/Simplifipay Business Capability Map
  type: CapabilityMap
  url: capabilities/simplifi-simplifipay-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/simplifi-simplifipay/overlays/simplifi-simplifipay-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/simplifi-simplifipay-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidoc.simplifipay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidoc.simplifipay.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidoc.simplifipay.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://apidoc.simplifipay.com/introduction-1207172m0
- group: start
  title: ''
  type: SignUp
  url: https://simplifipay.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://prod-portal.simplifipay.com/simplifi-webapp/
- group: operate
  title: ''
  type: Support
  url: mailto:info@simplifipay.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simplifipay.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simplifipay.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/simplifi-simplifipay/authentication/simplifi-simplifipay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simplifi-simplifipay-authentication.yml
- group: agent
  href: https://artifacts.apis.io/simplifi-simplifipay/agentic-access/simplifi-simplifipay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simplifi-simplifipay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/simplifi-simplifipay/security/simplifi-simplifipay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplifi-simplifipay-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/simplifi-simplifipay/llms/simplifi-simplifipay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplifi-simplifipay-llms.txt
- group: design
  href: https://artifacts.apis.io/simplifi-simplifipay/errors/simplifi-simplifipay-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/simplifi-simplifipay-error-codes.yml
- group: docs
  href: https://artifacts.apis.io/simplifi-simplifipay/asyncapi/simplifi-simplifipay-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/simplifi-simplifipay-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/simplifi-simplifipay/asyncapi/simplifi-simplifipay-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/simplifi-simplifipay-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/simplifi-simplifipay/conventions/simplifi-simplifipay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simplifi-simplifipay-conventions.yml
- group: start
  href: https://artifacts.apis.io/simplifi-simplifipay/sandbox/simplifi-simplifipay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/simplifi-simplifipay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/simplifi-simplifipay/components/simplifi-simplifipay-components.yml
  title: ''
  type: Components
  url: components/simplifi-simplifipay-components.yml
- group: agent
  href: https://artifacts.apis.io/simplifi-simplifipay/mcp/simplifi-simplifipay-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/simplifi-simplifipay-mcp.yml
- group: design
  href: https://artifacts.apis.io/simplifi-simplifipay/data-model/simplifi-simplifipay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simplifi-simplifipay-data-model.yml
- group: design
  href: https://artifacts.apis.io/simplifi-simplifipay/lifecycle/simplifi-simplifipay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simplifi-simplifipay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simplifi-simplifipay/conformance/simplifi-simplifipay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplifi-simplifipay-conformance.yml
- group: auth
  href: https://artifacts.apis.io/simplifi-simplifipay/conformance/simplifi-simplifipay-conformance.yml
  title: ''
  type: Compliance
  url: conformance/simplifi-simplifipay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simplifi-simplifipay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://simplifipay.com
- group: commercial
  href: https://artifacts.apis.io/simplifi-simplifipay/terms/simplifi-simplifipay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/simplifi-simplifipay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/simplifi-simplifipay/privacy/simplifi-simplifipay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simplifi-simplifipay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/simplifi-simplifipay/eligibility/simplifi-simplifipay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/simplifi-simplifipay-eligibility.yml
created: '2026-07-17'
description: SimpliFi (simplifipay.com) is a Cards-as-a-Service platform powering virtual and physical card programs for fintechs, startups, and enterprises across the GCC (UAE, Saudi Arabia, Kuwait, Bahrain, Oman, Qatar). Regulated by the Dubai Financial Services Authority (DFSA), SimpliFi offers off-the-shelf and fully customizable card programs with multi-currency support (50+ currencies), digital-wallet enablement (Apple/Google/Samsung Pay), programmable authorization, velocity, and merchant controls, and real-time transaction and fraud monitoring. Its developer platform exposes a JWT-authenticated REST API (card programs, funding sources, cards, users, transactions, fees, rule groups, and webhook management) on an asynchronous, webhook-driven architecture, plus a PCI-DSS-compliant Virtual Card SDK for securely displaying card data. Surfaced as a 500 Global portfolio company and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simplifi-simplifipay.png
layout: provider
modified: '2026-09-15'
name: Simplifipay
nav: Providers
network: true
overview: 'Simplifipay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Simplifi/Simplifipay Auth API, Simplifi/Simplifipay Card API, Simplifi/Simplifipay Card Program API, and 5 more. Tagged areas include Company, Cards, Card Issuing, Virtual Cards, and Fintech.


  The Simplifipay catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Simplifipay''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, authentication, sandbox, and 24 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Simplifipay API Rules
  rule_count: 71
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 11
  slug: simplifi-simplifipay-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 19.5
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.13
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 61.8
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/simplifi-simplifipay/simplifi-simplifipay-2026-08-17T081912.png
security:
- kind: authentication
  name: Simplifipay Authentication
  slug: simplifi-simplifipay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Simplifipay Domain Security
  slug: simplifi-simplifipay-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Apply spend controls to a SimpliFi card
  slug: simplifi-simplifipay-apply-card-controls
  url: https://artifacts.apis.io/simplifi-simplifipay/skills/simplifi-simplifipay-apply-card-controls.md
- name: Create and fund a SimpliFi card program
  slug: simplifi-simplifipay-fund-card-program
  url: https://artifacts.apis.io/simplifi-simplifipay/skills/simplifi-simplifipay-fund-card-program.md
- name: Issue and activate a SimpliFi card
  slug: simplifi-simplifipay-issue-and-activate-card
  url: https://artifacts.apis.io/simplifi-simplifipay/skills/simplifi-simplifipay-issue-and-activate-card.md
slug: simplifi-simplifipay
tags:
- Company
- Cards
- Card Issuing
- Virtual Cards
- Fintech
- Payments
- Banking as a Service
- Embedded Finance
- GCC
- Webhook
website: https://simplifipay.com
---
