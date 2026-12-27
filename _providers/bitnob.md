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
  band: agent-native
  dimensions:
    agent_card: conformant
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 2
  name: Bitnob Agentic Access
  operation_count: 108
  slug: bitnob-agentic-access
  summary_line: 108 operations · 50 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: Crypto deposit addresses, for your company or for a customer.
  name: Bitnob Addresses API
  slug: bitnob-addresses-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Assets API from Bitnob — 3 operation(s) for assets.
  name: Bitnob Assets API
  slug: bitnob-assets-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: Check that your requests are signed correctly.
  name: Bitnob Authentication API
  slug: bitnob-authentication-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: Wallet balances.
  name: Bitnob Balances API
  slug: bitnob-balances-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: Banks and account lookups for payouts.
  name: Bitnob Banks API
  slug: bitnob-banks-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: Saved payout recipients.
  name: Bitnob Beneficiaries API
  slug: bitnob-beneficiaries-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: 'Virtual cards: issue, fund, withdraw, freeze, terminate, and the card KYC and corporate onboarding behind them. ## Card programs Every card belongs to one card program, named by `card_program` on card'
  name: Bitnob Cards API
  slug: bitnob-cards-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: The people and businesses you serve. Creating and editing them needs the customers feature.
  name: Bitnob Customers API
  slug: bitnob-customers-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: Rates and conversions.
  name: Bitnob Exchange rates API
  slug: bitnob-exchange-rates-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Gasstations API from Bitnob — 4 operation(s) for gasstations.
  name: Bitnob Gasstations API
  slug: bitnob-gasstations-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Insights/estimate-network-fees API from Bitnob — 1 operation(s) for insights/estimate-network-fees.
  name: Bitnob Insights/estimate Network Fees API
  slug: bitnob-insights-estimate-network-fees-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Kyt/categories API from Bitnob — 1 operation(s) for kyt/categories.
  name: Bitnob Kyt/categories API
  slug: bitnob-kyt-categories-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Kyt/risk-profiles API from Bitnob — 3 operation(s) for kyt/risk-profiles.
  name: Bitnob Kyt/risk Profiles API
  slug: bitnob-kyt-risk-profiles-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: Lightning invoices and payments.
  name: Bitnob Lightning API
  slug: bitnob-lightning-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: Lightning addresses, LNURL withdraw links and LNURL payments.
  name: Bitnob LNURL API
  slug: bitnob-lnurl-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Meta API from Bitnob — 9 operation(s) for meta.
  name: Bitnob Meta API
  slug: bitnob-meta-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: Blockchain node access.
  name: Bitnob Nodes API
  slug: bitnob-nodes-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: 'Pay out to bank accounts and mobile money: quote, initialize, finalize.'
  name: Bitnob Payouts API
  slug: bitnob-payouts-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Policies API from Bitnob — 11 operation(s) for policies.
  name: Bitnob Policies API
  slug: bitnob-policies-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Rpc API from Bitnob — 1 operation(s) for rpc.
  name: Bitnob Rpc API
  slug: bitnob-rpc-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Sponsored-transfers API from Bitnob — 3 operation(s) for sponsored-transfers.
  name: Bitnob Sponsored Transfers API
  slug: bitnob-sponsored-transfers-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Subscriptions API from Bitnob — 6 operation(s) for subscriptions.
  name: Bitnob Subscriptions API
  slug: bitnob-subscriptions-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: Quotes and orders for buying and selling.
  name: Bitnob Trading API
  slug: bitnob-trading-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Transactions API from Bitnob — 6 operation(s) for transactions.
  name: Bitnob Transactions API
  slug: bitnob-transactions-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: Balance transfers between Bitnob organisations.
  name: Bitnob Transfers API
  slug: bitnob-transfers-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Users API from Bitnob — 1 operation(s) for users.
  name: Bitnob Users API
  slug: bitnob-users-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Vaults API from Bitnob — 2 operation(s) for vaults.
  name: Bitnob Vaults API
  slug: bitnob-vaults-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: Naira accounts that receive bank transfers, for your company or for a customer, and temporary KES and UGX accounts that collect one mobile money payment.
  name: Bitnob Virtual accounts API
  slug: bitnob-virtual-accounts-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Wallets API from Bitnob — 9 operation(s) for wallets.
  name: Bitnob Wallets API
  slug: bitnob-wallets-api
- baseURL: https://api.platform.bitnob.com
  baseurl_source: declared
  description: The Webhooks API from Bitnob — 7 operation(s) for webhooks.
  name: Bitnob Webhooks API
  slug: bitnob-webhooks-api
- baseURL: https://api.bitnob.com
  baseurl_source: declared
  description: Crypto withdrawals.
  name: Bitnob Withdrawals API
  slug: bitnob-withdrawals-api
artifact_total: 53
common:
- group: other
  href: https://artifacts.apis.io/bitnob/capabilities/bitnob-capability-edges.yml
  title: Bitnob Business Capability Map
  type: CapabilityMap
  url: capabilities/bitnob-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bitnob.dev/docs/getting-started/about
- group: docs
  title: ''
  type: Documentation
  url: https://help.bitnob.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.bitnob.dev/llms.txt
- group: agent
  href: https://artifacts.apis.io/bitnob/agentic-access/bitnob-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitnob-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bitnob/rules/bitnob-rules.yml
  title: ''
  type: Spectral
  url: rules/bitnob-rules.yml
- group: design
  href: https://artifacts.apis.io/bitnob/json-ld/bitnob-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bitnob-context.jsonld
- group: design
  href: https://artifacts.apis.io/bitnob/vocabulary/bitnob-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bitnob-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bitnob/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bitnob/data-model/bitnob-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitnob-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bitnob/changelog/bitnob-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bitnob-changelog.yml
- group: design
  href: https://artifacts.apis.io/bitnob/conventions/bitnob-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bitnob-conventions.yml
- group: design
  href: https://artifacts.apis.io/bitnob/conventions/bitnob-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitnob-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://bitnob.com/bug-bounty-policy.md
- group: auth
  href: https://artifacts.apis.io/bitnob/authentication/bitnob-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitnob-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitnob/conformance/bitnob-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitnob-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bitnob/llms/bitnob-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitnob-llms.txt
- group: other
  href: https://artifacts.apis.io/bitnob/a2a/bitnob-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bitnob-a2a.yml
- group: auth
  href: https://artifacts.apis.io/bitnob/well-known/bitnob-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bitnob-security.txt
- group: agent
  href: https://artifacts.apis.io/bitnob/well-known/bitnob-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitnob-well-known.yml
- group: other
  href: https://artifacts.apis.io/bitnob/hosts/bitnob-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitnob-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitnob/vendors/bitnob-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitnob-vendors.yml
- group: build
  href: https://artifacts.apis.io/bitnob/packages/bitnob-packages.yml
  title: ''
  type: SDKs
  url: packages/bitnob-packages.yml
- group: build
  href: https://artifacts.apis.io/bitnob/packages/bitnob-packages.yml
  title: ''
  type: Packages
  url: packages/bitnob-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://bitnob.com/en-US/resources/press
- group: auth
  href: https://artifacts.apis.io/bitnob/security/bitnob-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bitnob-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bitnob/security/bitnob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitnob-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitnob.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bitnob.com/en-US/
- group: operate
  title: ''
  type: Support
  url: http://help.bitnob.com/
- group: company
  title: ''
  type: Blog
  url: https://bitnob.com/en-US/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitnob
- group: start
  title: ''
  type: SignUp
  url: https://accounts.bitnob.com/auth/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitnob.com/en-US/legal?tab=terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitnob.com/en-US/legal?tab=privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/bitnob/workspace/bitnob-api
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bitnob/bitnob-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bitnob/bitnob-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.bitnob.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.bitnob.com/.well-known/skills/index.json
created: '2026-11-16'
description: Bitnob Technologies Limited is a fintech platform focused on simplifying cross‑border Bitcoin payments and financial services across Africa and beyond. Founded in 2020, Bitnob offers a suite of products including wallet‑as‑a‑service, corporate treasury, node services, and payment processing, empowering businesses and individuals to send, receive, save, and manage Bitcoin with speed and transparency. The company emphasizes security, SOC & ISO certifications, and partnerships with licensed financial institutions to ensure compliance and trust.
image: https://bitnob.com/og-image.png
json_schemas:
- name: CardsCreateRequest
  property_count: 15
  slug: bitnob-cards-create-request
- name: CardsInitiateKycRequest
  property_count: 14
  slug: bitnob-cards-initiate-kyc-request
- name: CreateTransactionRequest
  property_count: 13
  slug: bitnob-create-transaction-request
- name: GasStationResponse
  property_count: 20
  slug: bitnob-gas-station-response
- name: PayoutsCreateQuoteRequest
  property_count: 11
  slug: bitnob-payouts-create-quote-request
- name: PayoutsInitializeRequest
  property_count: 6
  slug: bitnob-payouts-initialize-request
- name: PublicEvaluateRequest
  property_count: 22
  slug: bitnob-public-evaluate-request
- name: PublicPolicyResponse
  property_count: 16
  slug: bitnob-public-policy-response
- name: SignatureResponse
  property_count: 22
  slug: bitnob-signature-response
- name: TradingSubmitOrderRequest
  property_count: 8
  slug: bitnob-trading-submit-order-request
- name: TransactionResponse
  property_count: 35
  slug: bitnob-transaction-response
- name: VirtualAccountsCreateRequest
  property_count: 13
  slug: bitnob-virtual-accounts-create-request
jsonld:
- class_count: 50
  name: Bitnob Context
  property_count: 139
  slug: bitnob-context
layout: provider
modified: '2026-11-16'
name: Bitnob
nav: Providers
network: true
overview: 'Bitnob publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Addresses API, Assets API, Authentication API, and 28 more. Tagged areas include Company, Bitcoin, Payments, and Fintech.


  The Bitnob catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bitnob''s developer surface includes getting-started guide, documentation, API reference, changelog, authentication, support, engineering blog, and 33 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Bitnob API Rules
  rule_count: 51
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 6
  slug: bitnob-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 48.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.34
  coverage:
    artifact_dirs: 27
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 66.9
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Bitnob Authentication
  slug: bitnob-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Bitnob Domain Security
  slug: bitnob-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bitnob Vulnerability Disclosure
  slug: bitnob-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: bitnob-create-and-fund-card
  slug: bitnob-create-and-fund-card
  url: https://artifacts.apis.io/bitnob/skills/bitnob-create-and-fund-card.md
- name: bitnob-create-and-retrieve-customer
  slug: bitnob-create-and-retrieve-customer
  url: https://artifacts.apis.io/bitnob/skills/bitnob-create-and-retrieve-customer.md
- name: bitnob-create-payout
  slug: bitnob-create-payout
  url: https://artifacts.apis.io/bitnob/skills/bitnob-create-payout.md
- name: bitnob-lnurl-create-and-pay
  slug: bitnob-lnurl-create-and-pay
  url: https://artifacts.apis.io/bitnob/skills/bitnob-lnurl-create-and-pay.md
slug: bitnob
tags:
- Company
- Bitcoin
- Payments
- Fintech
website: https://bitnob.com/
---
