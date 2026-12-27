---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: InsumerAPI Agentic Access
  operation_count: 46
  slug: insumermodel-com-agentic-access
  summary_line: 46 operations · 30 acting
api_count: 1
apis:
- baseURL: https://api.insumermodel.com
  baseurl_source: declared
  description: The same discount decision returned in ACP (OpenAI/Stripe) and UCP (Google) formats for AI agent commerce flows.
  name: insumermodel-com Agent Commerce Protocols API
  phrasing_intents:
  - id: acpDiscount
    intent: Check discount eligibility in ACP format
    question: Can I check whether a customer qualifies for a discount using the ACP protocol?
  - id: ucpDiscount
    intent: Check discount eligibility in UCP format
    question: Can I check a customer's discount eligibility with the UCP shopping protocol?
  phrasing_ops: 2
  slug: insumermodel-com-agent-commerce-protocols-api
- baseURL: https://api.insumermodel.com
  baseurl_source: declared
  description: 'How software gets and keeps access with no human in the loop. Buy a key or top up credits with USDC; the transaction sender wallet becomes the key identity, and the payment, signed by that wallet, is '
  name: insumermodel-com Agent Onboarding API
  phrasing_intents:
  - id: buyKey
    intent: Buy an API key with USDC
    question: How do I buy an Insumer API key by paying USDC to the platform wallet?
  - id: purchaseTieredKey
    intent: Buy a tiered prepaid API key by email
    question: Can I buy a Pro or Enterprise tier API key by sending USDC and providing my email?
  - id: buyCredits
    intent: Buy verification credits with USDC
    question: How do I buy verification credits by paying USDC to the platform wallet?
  phrasing_ops: 3
  slug: insumermodel-com-agent-onboarding-api
- baseURL: https://api.insumermodel.com
  baseurl_source: declared
  description: Turn a condition verdict into a price. Calculate a discount, create a signed code (INSR-XXXXX, valid 30 minutes), validate that code from a merchant backend, and confirm stablecoin payment.
  name: insumermodel-com Discounts & Codes API
  phrasing_intents:
  - id: checkDiscount
    intent: Calculate a customer's discount tier
    question: How much discount does a customer qualify for at my merchant?
  - id: createVerification
    intent: Create a signed discount code
    question: How do I generate a discount code for a customer?
  - id: confirmPayment
    intent: Confirm a USDC payment for a discount code
    question: How do I verify a customer paid USDC for a discount?
  - id: validateCode
    intent: Validate a discount code at checkout
    question: How do I check a discount code during checkout?
  phrasing_ops: 4
  slug: insumermodel-com-discounts-codes-api
- baseURL: https://api.insumermodel.com
  baseurl_source: declared
  conformant_ops: 4
  description: Browse merchants, tokens, and NFT collections in the public directory.
  name: insumermodel-com Discovery API
  phrasing_intents:
  - id: listMerchants
    intent: Browse the public merchant directory
    question: Which stores accept a given token?
  - id: getMerchant
    intent: Get a merchant's profile
    question: What token tiers and NFT collections does a store offer?
  - id: listTokens
    intent: List registered tokens and NFTs
    question: Which NFT collections are registered?
  - id: getRegistryTokens
    intent: List active registry tokens and NFTs
    question: Which tokens and NFTs should my wallet scan for?
  - id: getRegistryMerchants
    intent: List public directory merchants with domains
    question: Which stores have recognized domains?
  phrasing_ops: 5
  slug: insumermodel-com-discovery-api
- baseURL: https://api.insumermodel.com
  baseurl_source: declared
  description: Key lifecycle and billing. Free email signup, on-chain purchase, card subscriptions, credit balance and top-ups, account lookup, billing portal.
  name: insumermodel-com Keys & Billing API
  phrasing_intents:
  - id: getCredits
    intent: Check my verification credit balance
    question: How many verification credits do I have left on my account?
  - id: createFreeKey
    intent: Create a free-tier API key
    question: How do I get a free API key without a card?
  - id: createKeyCheckout
    intent: Start a card subscription for a Pro or Enterprise key
    question: How do I upgrade to a Pro or Enterprise key with a card?
  - id: retrieveKeyAfterCheckout
    intent: Retrieve a purchased key after checkout
    question: Where do I get my new key after paying for a Pro or Enterprise tier?
  - id: lookupAccount
    intent: Look up a key's account details
    question: How do I find out which account owns a given key?
  - id: buyCreditsWithCard
    intent: Buy extra verification credits by card
    question: How do I buy more verification credits with a card?
  - id: openBillingPortal
    intent: Open the billing portal for a subscribed key
    question: How do I manage or cancel my Pro or Enterprise subscription?
  phrasing_ops: 7
  slug: insumermodel-com-keys-billing-api
- baseURL: https://api.insumermodel.com
  baseurl_source: declared
  description: Create and administer a merchant programmatically. Token and NFT tiers, discount settings, domain verification, directory publishing, credits, ownership claims, and registry submissions. The API key t
  name: insumermodel-com Merchant Setup API
  phrasing_intents:
  - id: createMerchant
    intent: Create a merchant programmatically
    question: How do I create a merchant programmatically with my own API key?
  - id: updateMerchantTokens
    intent: Set up a merchant's token tiers
    question: How do I set up my own token and partner tokens with discount tiers?
  - id: updateMerchantNfts
    intent: Set up NFT collections that grant discounts
    question: How do I set up NFT collections that give customers discounts?
  - id: updateMerchantSettings
    intent: Update a merchant's discount and USDC settings
    question: How do I change how discounts stack and cap?
  - id: buyMerchantCredits
    intent: Buy credits for a store's owner key with USDC
    question: How do I buy credits for my store's owner key with USDC?
  - id: publishToDirectory
    intent: Publish a merchant in the public directory
    question: How do I publish my store in the public directory?
  - id: getMerchantStatus
    intent: Get a merchant's full private details
    question: What credits and token configs does my merchant have?
  - id: requestDomainVerification
    intent: Request a domain verification token
    question: How do I get a token to prove I own a domain for my merchant?
  phrasing_ops: 14
  slug: insumermodel-com-merchant-setup-api
- baseURL: https://api.insumermodel.com
  baseurl_source: declared
  conformant_ops: 1
  description: Service health and chain-support requests.
  name: insumermodel-com Platform API
  phrasing_intents:
  - id: healthCheck
    intent: Check the service health
    question: Is the Insumer API up and running?
  - id: requestChainSupport
    intent: Request support for a new blockchain
    question: How do I ask Insumer to add support for a new chain?
  phrasing_ops: 2
  slug: insumermodel-com-platform-api
- baseURL: https://api.insumermodel.com
  baseurl_source: declared
  description: 'In-person recognition. Partner-operated scanner PINs, login-less scanner sessions, and pass verification. The partner builds only UI; signing stays inside the primitive and is never exposed as an API '
  name: insumermodel-com Point of Sale API
  phrasing_intents:
  - id: manageMerchantScanners
    intent: Add or remove a branded scanner PIN
    question: How do I let a partner run a login-less branded scanner?
  - id: listMerchantScanners
    intent: List a merchant's branded scanners
    question: Which branded scanners are configured on a merchant I manage?
  - id: scannerSession
    intent: Authenticate a branded scanner with its PIN
    question: How does a partner's branded scanner authenticate without an account?
  - id: verifyPass
    intent: Verify a scanned loyalty pass and compute its discount
    question: How does a scanner check a loyalty pass and compute the discount?
  phrasing_ops: 4
  slug: insumermodel-com-point-of-sale-api
- baseURL: https://api.insumermodel.com
  baseurl_source: declared
  description: Structured, signed fact profiles for a wallet, organized by dimension, singly or in batches. No score, no opinion, just cryptographically verifiable evidence. Reachable with an API key, with wallet-si
  name: insumermodel-com Trust Fact Profiles API
  phrasing_intents:
  - id: walletTrust
    intent: Get a signed wallet trust profile
    question: Is my wallet address a holder of any stablecoins across 27 chains?
  - id: batchWalletTrust
    intent: Get trust profiles for several wallets
    question: Can I profile up to ten wallets in one request?
  phrasing_ops: 2
  slug: insumermodel-com-trust-fact-profiles-api
- baseURL: https://api.insumermodel.com
  baseurl_source: declared
  conformant_ops: 2
  description: The primitive. Read wallet state, evaluate it against caller-supplied conditions, return a signed boolean. Conditions in, signed attestations out. Balances are never exposed. This group also carries t
  name: insumermodel-com Wallet Auth API
  phrasing_intents:
  - id: getJwks
    intent: Get the public keys for verifying attestations
    question: Where do I get the public keys to verify InsumerAPI attestation signatures?
  - id: listComplianceTemplates
    intent: List KYC compliance templates
    question: What KYC templates are available for wallet attestation conditions?
  - id: createAttestation
    intent: Verify on-chain conditions and return signed booleans
    question: How do I check a user's token balance or NFT ownership across chains?
  phrasing_ops: 3
  slug: insumermodel-com-wallet-auth-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/insumermodel-com/capabilities/insumermodel-com-capability-edges.yml
  title: InsumerAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/insumermodel-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/insumermodel-com/changelog/insumermodel-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/insumermodel-com-changelog.yml
- group: operate
  href: https://artifacts.apis.io/insumermodel-com/rate-limits/insumermodel-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/insumermodel-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/insumermodel-com/plans/insumermodel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/insumermodel-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/insumermodel-com/integrations/insumermodel-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/insumermodel-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/insumermodel-com/agentic-access/insumermodel-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/insumermodel-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/insumermodel-com/rules/insumermodel-com-rules.yml
  title: ''
  type: Spectral
  url: rules/insumermodel-com-rules.yml
- group: design
  href: https://artifacts.apis.io/insumermodel-com/json-ld/insumermodel-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/insumermodel-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/insumermodel-com/vocabulary/insumermodel-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/insumermodel-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/insumermodel-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/insumermodel-com/data-model/insumermodel-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/insumermodel-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/insumermodel-com/security/insumermodel-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/insumermodel-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/insumermodel-com/errors/insumermodel-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/insumermodel-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/insumermodel-com/conformance/insumermodel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insumermodel-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/insumermodel-com/llms/insumermodel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insumermodel-com-llms.txt
- group: build
  href: https://artifacts.apis.io/insumermodel-com/mcp/insumermodel-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/insumermodel-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/insumermodel-com/mcp/insumermodel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/insumermodel-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/insumermodel-com/well-known/insumermodel-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/insumermodel-com-security.txt
- group: auth
  href: https://artifacts.apis.io/insumermodel-com/well-known/insumermodel-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/insumermodel-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/insumermodel-com/well-known/insumermodel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insumermodel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/insumermodel-com/hosts/insumermodel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insumermodel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/insumermodel-com/vendors/insumermodel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insumermodel-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/insumermodel-com/packages/insumermodel-com-packages.yml
  title: ''
  type: SDKs
  url: packages/insumermodel-com-packages.yml
- group: build
  href: https://artifacts.apis.io/insumermodel-com/packages/insumermodel-com-packages.yml
  title: ''
  type: Packages
  url: packages/insumermodel-com-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://insumermodel.com/developers/changelog/
- group: company
  title: ''
  type: Blog
  url: https://insumermodel.com/blog/
- group: auth
  href: https://artifacts.apis.io/insumermodel-com/authentication/insumermodel-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/insumermodel-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/insumermodel-com/security/insumermodel-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/insumermodel-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/insumermodel-com/security/insumermodel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insumermodel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insumermodel.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://insumermodel.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://insumermodel.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://insumermodel.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://insumermodel.com/developers/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://insumermodel.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://insumermodel.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://insumermodel.com/developers/quickstart/
- group: other
  title: ''
  type: ContentSignal
  url: https://insumermodel.com/robots.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insumermodel.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insumermodel.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/insumerapi
- group: commercial
  href: https://artifacts.apis.io/insumermodel-com/terms/insumermodel-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/insumermodel-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/insumermodel-com/privacy/insumermodel-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/insumermodel-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/insumermodel-com/eligibility/insumermodel-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/insumermodel-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/insumermodel-com/ai-preferences/insumermodel-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/insumermodel-com-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://insumermodel.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: InsumerAPI, built by The Insumer Model™, provides condition‑based wallet authentication for developers and AI agents across 37 blockchain networks. By sending a wallet address and a programmable condition, callers receive an ECDSA‑signed boolean attestation that can be verified offline. The service never exposes wallet balances and supports optional Merkle proofs for on‑chain verification. It offers endpoints for token balance checks, NFT ownership, EAS attestations, custom view calls, and compliance templates, all secured without shared secrets or identity‑first credentials. Products are available for stores, clubs, and communities, and the platform is licensed to partners such as Skye Meta.
image: https://insumermodel.com/images/homepage-og.webp?v=6
json_schemas:
- name: ChainId
  property_count: 0
  slug: insumermodel-com-chain-id
- name: Condition
  property_count: 23
  slug: insumermodel-com-condition
- name: Meta
  property_count: 2
  slug: insumermodel-com-meta
- name: NftConfig
  property_count: 7
  slug: insumermodel-com-nft-config
- name: SenderSignature
  property_count: 0
  slug: insumermodel-com-sender-signature
- name: TokenConfig
  property_count: 10
  slug: insumermodel-com-token-config
- name: WalletProof
  property_count: 2
  slug: insumermodel-com-wallet-proof
jsonld:
- class_count: 22
  name: Insumermodel Com Context
  property_count: 125
  slug: insumermodel-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.insumermodel.com.
  name: InsumerAPI MCP Server
  slug: insumermodel-com-mcp-yml
modified: '2026-12-05'
name: InsumerAPI
nav: Providers
network: true
overview: 'InsumerAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including insumermodel-com Agent Commerce Protocols API, insumermodel-com Agent Onboarding API, insumermodel-com Discounts & Codes API, and 7 more. Tagged areas include Wallet Auth, Blockchain, AI Agents, Condition-Based Access, and Cryptocurrency.


  The InsumerAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InsumerAPI''s developer surface includes changelog, engineering blog, authentication, documentation, API reference, getting-started guide, support, and 39 more developer resources.'
plans:
- name: InsumerAPI Plans Pricing
  plan_count: 3
  slug: insumermodel-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: InsumerAPI Rate Limits
  slug: insumermodel-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: InsumerAPI API Rules
  rule_count: 70
  severity_counts:
    error: 60
    hint: 0
    info: 5
    warn: 5
  slug: insumermodel-com-rules
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 19.5
      score: 30.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.99
  coverage:
    artifact_dirs: 37
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 76.1
    developer_ergonomics: 69.1
    discoverability: 85.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/insumermodel-com/insumermodel-com-2026-11-03T133907.png
security:
- kind: authentication
  name: InsumerAPI Authentication
  slug: insumermodel-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: InsumerAPI Domain Security
  slug: insumermodel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: InsumerAPI Vulnerability Disclosure
  slug: insumermodel-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: get-jwks
  slug: insumermodel-com-getJwks-skill
  url: https://artifacts.apis.io/insumermodel-com/skills/insumermodel-com-getJwks-skill.md
- name: insumermodel-com-main
  slug: insumermodel-com-main-skill
  url: https://artifacts.apis.io/insumermodel-com/skills/insumermodel-com-main-skill.md
slug: insumermodel-com
tags:
- Wallet Auth
- Blockchain
- AI Agents
- Condition-Based Access
- Cryptocurrency
- Developer Tools
- x402
website: https://insumermodel.com/
---
