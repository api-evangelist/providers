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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: three_quarters
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Agentcard Agentic Access
  operation_count: 22
  slug: agentcard-agentic-access
  summary_line: 22 operations · 14 acting
api_count: 2
apis:
- baseURL: https://api.agentcard.sh
  baseurl_source: declared
  description: 'Verify a connected user''s identity: upload their ID, submit any extra fields we ask for, then show a short face scan.'
  name: Agentcard Identity verification API
  slug: agentcard-identity-verification-api
- baseURL: https://api.agentcard.sh
  baseurl_source: declared
  description: The Member cards API from Agentcard — 4 operation(s) for member cards.
  name: Agentcard Member cards API
  slug: agentcard-member-cards-api
- baseURL: https://api.agentcard.sh
  baseurl_source: declared
  description: The Purchase API from Agentcard — 4 operation(s) for purchase.
  name: Agentcard Purchase API
  slug: agentcard-purchase-api
- baseURL: https://api.agentcard.sh
  baseurl_source: declared
  description: Exchange your client credentials for a platform access token, and introspect what a token acts as.
  name: Agentcard Authentication API
  slug: agentcard-authentication-api
- baseURL: https://api.agentcard.sh
  baseurl_source: declared
  description: The Cards API from Agentcard — 13 operation(s) for cards.
  name: Agentcard Cards API
  slug: agentcard-cards-api
- baseURL: https://api.agentcard.sh
  baseurl_source: declared
  description: The Company wallet API from Agentcard — 7 operation(s) for company wallet.
  name: Agentcard Company wallet API
  slug: agentcard-company-wallet-api
- baseURL: https://api.agentcard.sh
  baseurl_source: declared
  description: 'Connect a user to your platform: send a one-time code, verify it, record consent, and keep the connection alive.'
  name: Agentcard Connect API
  slug: agentcard-connect-api
- baseURL: https://api.agentcard.sh
  baseurl_source: declared
  description: The Transactions API from Agentcard — 2 operation(s) for transactions.
  name: Agentcard Transactions API
  slug: agentcard-transactions-api
- baseURL: https://api.agentcard.sh
  baseurl_source: declared
  description: The User balance API from Agentcard — 6 operation(s) for user balance.
  name: Agentcard User balance API
  slug: agentcard-user-balance-api
- baseURL: https://api.agentcard.sh
  baseurl_source: declared
  description: The Users API from Agentcard — 1 operation(s) for users.
  name: Agentcard Users API
  slug: agentcard-users-api
- baseURL: https://api.agentcard.sh
  baseurl_source: declared
  description: The Wallet transfers API from Agentcard — 2 operation(s) for wallet transfers.
  name: Agentcard Wallet transfers API
  slug: agentcard-wallet-transfers-api
arazzos:
- description: Connect an end user, record consent, and run identity verification (KYC) end to end.
  name: Agentcard — connect a user and verify identity
  slug: agentcard-connect-and-verify.arazzo
- description: Verify a user's phone, create an Apple/Google Pay funding session, and poll it to completion.
  name: Agentcard — verify phone and fund wallet
  slug: agentcard-fund-wallet.arazzo
artifact_total: 48
asyncapis:
- description: Event notifications Agentcard delivers to destinations you register in the dashboard. Every delivery is a POST with a signed envelope { id, type, created, livemode, data }. Verify the AgentCard-Signat
  name: Agentcard Webhooks
  slug: agentcard-webhooks-asyncapi
- description: ''
  name: Agentcard Webhooks
  slug: agentcard-webhooks
collections:
- collection_type: open
  name: Agentcard Authentication API
  slug: open-agentcard-authentication-api
- collection_type: open
  name: Agentcard Authentication Connect API
  slug: open-agentcard-connect-api
- collection_type: open
  name: Agentcard Authentication Identity verification API
  slug: open-agentcard-identity-verification-api
- collection_type: open
  name: Agentcard Authentication Wallet funding API
  slug: open-agentcard-wallet-funding-api
- collection_type: open
  name: Agentcard Authentication Withdrawals API
  slug: open-agentcard-withdrawals-api
common:
- group: operate
  title: ''
  type: StatusPage
  url: https://agentcard.checkly-status-page.com
- group: commercial
  href: https://artifacts.apis.io/agentcard/plans/agentcard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentcard-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentcard/rules/agentcard-rules.yml
  title: ''
  type: Spectral
  url: rules/agentcard-rules.yml
- group: design
  href: https://artifacts.apis.io/agentcard/json-ld/agentcard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentcard-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentcard/vocabulary/agentcard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentcard-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentcard/asyncapi/agentcard-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/agentcard-webhooks-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/agentcard/security/agentcard-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/agentcard-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/agentcard/hosts/agentcard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentcard-hosts.yml
- group: build
  href: https://artifacts.apis.io/agentcard/integrations/agentcard-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/agentcard-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agentcard/vendors/agentcard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentcard-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentcard/security/agentcard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentcard-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/agentcard/capabilities/agentcard-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/agentcard-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/agentcard/overview
- group: other
  href: https://artifacts.apis.io/agentcard/overlays/agentcard-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agentcard-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/agentcard/a2a/agentcard-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentcard-a2a.yml
- group: company
  title: ''
  type: Website
  url: https://www.agentcard.sh
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.agentcard.sh
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agentcard.sh
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agentcard.sh/companies/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agentcard.sh/companies/getting-started/quickstart
- group: start
  title: ''
  type: Quickstart
  url: https://docs.agentcard.sh/personal/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.agentcard.sh/personal/support
- group: company
  title: ''
  type: Blog
  url: https://www.agentcard.sh/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentcard
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.agentcard.sh/personal/plans
- group: start
  title: ''
  type: SignUp
  url: https://app.agentcard.sh
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agentcard.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agentcard.sh/privacy
- group: build
  title: ''
  type: Postman
  url: https://docs.agentcard.sh/companies/api/postman
- group: auth
  href: https://artifacts.apis.io/agentcard/authentication/agentcard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentcard-authentication.yml
- group: agent
  href: https://artifacts.apis.io/agentcard/agentic-access/agentcard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentcard-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agentcard/security/agentcard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentcard-domain-security.yml
- group: build
  href: https://artifacts.apis.io/agentcard/packages/agentcard-packages.yml
  title: ''
  type: Packages
  url: packages/agentcard-packages.yml
- group: build
  href: https://artifacts.apis.io/agentcard/packages/agentcard-packages.yml
  title: ''
  type: SDKs
  url: packages/agentcard-packages.yml
- group: build
  href: https://artifacts.apis.io/agentcard/cli/agentcard-cli.yml
  title: ''
  type: CLI
  url: cli/agentcard-cli.yml
- group: agent
  href: https://artifacts.apis.io/agentcard/mcp/agentcard-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentcard-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentcard/llms/agentcard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentcard-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentcard/well-known/agentcard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentcard-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentcard/well-known/agentcard-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/agentcard-api-catalog.json
- group: design
  href: https://artifacts.apis.io/agentcard/errors/agentcard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentcard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentcard/conventions/agentcard-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentcard-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentcard/conventions/agentcard-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentcard-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentcard/lifecycle/agentcard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentcard-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/agentcard/sandbox/agentcard-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agentcard-sandbox.yml
- group: design
  href: https://artifacts.apis.io/agentcard/conformance/agentcard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentcard-conformance.yml
- group: design
  href: https://artifacts.apis.io/agentcard/data-model/agentcard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentcard-data-model.yml
- group: docs
  href: https://artifacts.apis.io/agentcard/asyncapi/agentcard-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/agentcard-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/agentcard/asyncapi/agentcard-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agentcard-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/agentcard/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentcard/arazzo/agentcard-connect-and-verify.arazzo.yml
  title: ''
  type: Arazzo
  url: arazzo/agentcard-connect-and-verify.arazzo.yml
- group: commercial
  href: https://artifacts.apis.io/agentcard/terms/agentcard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentcard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentcard/privacy/agentcard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentcard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentcard/eligibility/agentcard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentcard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentcard/ai-preferences/agentcard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentcard-ai-preferences.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://www.agentcard.sh/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://agentcard.sh/.well-known/agent-skills/index.json
created: '2026-07-17'
description: 'Agentcard is a Y Combinator (Summer 2026) startup building card-issuing payments infrastructure for AI agents. It issues virtual Visa cards that are funded with a fixed USD amount and close after their first charge, giving agents scoped, single-use spending power with hard budget limits and no overdraft risk. Access is available three ways over one host: a REST v2 API, a hosted Model Context Protocol (MCP) server, and first-party CLIs. There are two products: Personal (an individual gives their own agent a card, funded via Apple Pay / Google Pay) and Companies ("Connect with Agentcard" — a platform issues cards to many users through OAuth 2.1 + PKCE). The platform covers user connect, identity verification (KYC), wallet funding, withdrawals, virtual card creation, transactions, and merchant shopping (buy) with HMAC-signed webhooks and a sandbox mode split from live by credential.'
image: https://www.agentcard.sh/favicon.ico
json_schemas:
- name: AttachedCard
  property_count: 6
  slug: agentcard-attached-card
- name: Card
  property_count: 17
  slug: agentcard-card
- name: CompanyWalletTransfer
  property_count: 15
  slug: agentcard-company-wallet-transfer
- name: ConnectAttempt
  property_count: 4
  slug: agentcard-connect-attempt
- name: ConnectionRefreshed
  property_count: 5
  slug: agentcard-connection-refreshed
- name: Connection
  property_count: 6
  slug: agentcard-connection
- name: Consent
  property_count: 5
  slug: agentcard-consent
- name: FlowStatus
  property_count: 7
  slug: agentcard-flow-status
- name: KycState
  property_count: 7
  slug: agentcard-kyc-state
- name: MemberCard
  property_count: 14
  slug: agentcard-member-card
- name: PaymentSource
  property_count: 3
  slug: agentcard-payment-source
- name: TokenResponse
  property_count: 4
  slug: agentcard-token-response
- name: Transaction
  property_count: 18
  slug: agentcard-transaction
- name: User
  property_count: 10
  slug: agentcard-user
- name: WalletSpendLimit
  property_count: 9
  slug: agentcard-wallet-spend-limit
- name: WalletTransfer
  property_count: 15
  slug: agentcard-wallet-transfer
jsonld:
- class_count: 34
  name: Agentcard Context
  property_count: 112
  slug: agentcard-context
layout: provider
mcp_servers:
- description: Virtual Visa cards for AI agents with MCP-native spending controls and per-task budget limits.
  name: Agentcard
  slug: agentcard
modified: '2026-07-17'
name: Agentcard
nav: Providers
network: true
overview: 'Agentcard publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Identity verification API, Member cards API, Purchase API, and 8 more. Tagged areas include Company, Payments, Virtual Cards, Card Issuing, and AI Agents.


  The Agentcard catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Agentcard''s developer surface includes documentation, API reference, getting-started guide, quickstart, support, engineering blog, pricing, and 49 more developer resources.'
plans:
- name: Agentcard Plans Pricing
  plan_count: 6
  slug: agentcard-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Agentcard API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 7
  slug: agentcard-rules
score:
  band: exemplar
  composite: 67.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 19.5
      score: 27.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.96
  coverage:
    artifact_dirs: 44
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.7
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 79.4
    developer_ergonomics: 90.7
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentcard/agentcard-2026-07-25T181800.png
security:
- kind: authentication
  name: Agentcard Authentication
  slug: agentcard-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Agentcard Domain Security
  slug: agentcard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Agentcard Vulnerability Disclosure
  slug: agentcard-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: connect-and-consent-a-user
  slug: agentcard-connect-user
- name: fund-a-user-s-wallet
  slug: agentcard-fund-wallet
- name: agent-card
  slug: agentcard-published-skill
- name: verify-a-user-s-identity-kyc
  slug: agentcard-verify-identity
slug: agentcard
tags:
- Company
- Payments
- Virtual Cards
- Card Issuing
- AI Agents
- Agentic Commerce
- MCP
- Fintech
- Wallets
- Visa
- A2A
website: https://www.agentcard.sh
---
