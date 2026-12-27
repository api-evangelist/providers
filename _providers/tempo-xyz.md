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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 3
  name: Tempo Agentic Access
  operation_count: 185
  slug: tempo-xyz-agentic-access
  summary_line: 185 operations · 73 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: A readable feed of what an account did onchain.
  name: Tempo Activities API
  slug: tempo-xyz-activities-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Credentials for accessing the Tempo API.
  name: Tempo API Keys API
  slug: tempo-xyz-api-keys-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Tempo ID apps whose users sign in for a project.
  name: Tempo Apps API
  slug: tempo-xyz-apps-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Authenticate into the Tempo Platform.
  name: Tempo Authentication API
  slug: tempo-xyz-authentication-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: How much of each token an account holds.
  name: Tempo Balances API
  slug: tempo-xyz-balances-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Organization billing backed by Stripe.
  name: Tempo Billing API
  slug: tempo-xyz-billing-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: The ordered batches of transactions making up the chain.
  name: Tempo Blocks API
  slug: tempo-xyz-blocks-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Exchange data in CoinGecko's GeckoTerminal format.
  name: Tempo Coin Gecko API
  slug: tempo-xyz-coingecko-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Reusable route addresses and deposits detected at those addresses.
  name: Tempo Deposit Addresses API
  slug: tempo-xyz-deposit-addresses-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Vaults that earn yield from assets deposited on Tempo.
  name: Tempo Earn API
  slug: tempo-xyz-earn-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: 'Tempo''s built-in stablecoin exchange: pairs, swaps, orders, prices.'
  name: Tempo Exchange API
  slug: tempo-xyz-exchange-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Test token routes for Tempo testnet accounts.
  name: Tempo Faucet API
  slug: tempo-xyz-faucet-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Pools that convert stablecoins to pay fees.
  name: Tempo Fee AMM API
  slug: tempo-xyz-fee-amm-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Run read-only SQL queries against Tempo's indexed data.
  name: Tempo Indexer API
  slug: tempo-xyz-indexer-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Pending organization invitations.
  name: Tempo Invitations API
  slug: tempo-xyz-invitations-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Reusable organization invite links.
  name: Tempo Invite Links API
  slug: tempo-xyz-invite-links-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: 'A hosted Model Context Protocol server: the data domain and Tempo docs exposed as tools.'
  name: Tempo MCP API
  slug: tempo-xyz-mcp-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Organization team membership.
  name: Tempo Members API
  slug: tempo-xyz-members-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Submit completed MPP credentials to Tempo. Validate checks a credential without settling it; Broadcast validates, screens, and submits it. Both require `mpp:write`.
  name: Tempo MPP API
  slug: tempo-xyz-mpp-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Teams that own application workspaces and members.
  name: Tempo Organizations API
  slug: tempo-xyz-organizations-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Allow and block lists that control who can send or receive a token.
  name: Tempo Policies API
  slug: tempo-xyz-policies-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Application workspaces within an organization.
  name: Tempo Projects API
  slug: tempo-xyz-projects-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Named markets, sponsor lists, and caller-signed access changes.
  name: Tempo Prop AMMs API
  slug: tempo-xyz-propamms-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Transfers routed between supported chains.
  name: Tempo Route Transfers API
  slug: tempo-xyz-route-transfers-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Project requests for Routes transfer access.
  name: Tempo Routes Access Requests API
  slug: tempo-xyz-routes-access-requests-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Supported routes between chains and tokens, and how to create each.
  name: Tempo Routes API
  slug: tempo-xyz-routes-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Direct access to the chain over Ethereum JSON-RPC. Not part of the stable API contract; best-effort support only. No compatibility, latency, availability, or data-freshness guarantees. Breaking change
  name: Tempo RPC API
  slug: tempo-xyz-rpc-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: TIP-20 token details, supply, and holders.
  name: Tempo Tokens API
  slug: tempo-xyz-tokens-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Transactions submitted to Tempo, and their receipts.
  name: Tempo Transactions API
  slug: tempo-xyz-transactions-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Token movements from executing transactions.
  name: Tempo Transfers API
  slug: tempo-xyz-transfers-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Request and sponsorship usage for organizations.
  name: Tempo Usage API
  slug: tempo-xyz-usage-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Users on the Tempo Platform.
  name: Tempo Users API
  slug: tempo-xyz-users-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Organization requests to add tokens to the curated verified list.
  name: Tempo Verified Token Requests API
  slug: tempo-xyz-verified-token-requests-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: A curated, trusted list of TIP-20 tokens.
  name: Tempo Verified Tokens API
  slug: tempo-xyz-verified-tokens-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Organization webhook subscriptions.
  name: Tempo Webhooks API
  slug: tempo-xyz-webhooks-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: 'Tempo x402 facilitator: verify and settle x402 payments on Base into one deposit address, each paid out once on Tempo to the seller named in `extra.tempoSettlement`, for the same amount. `GET /v1/x402'
  name: Tempo X402 API
  slug: tempo-xyz-x402-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Zones Tempo has delegated to the organization.
  name: Tempo Zone Delegations API
  slug: tempo-xyz-zone-delegations-api
- baseURL: https://api.tempo.xyz
  baseurl_source: declared
  description: Private chain operations anchored to Tempo.
  name: Tempo Zones API
  slug: tempo-xyz-zones-api
artifact_total: 56
asyncapis:
- description: ''
  name: Tempo Xyz Webhooks
  slug: tempo-xyz-webhooks
common:
- group: other
  href: https://artifacts.apis.io/tempo-xyz/capabilities/tempo-xyz-capability-edges.yml
  title: Tempo Business Capability Map
  type: CapabilityMap
  url: capabilities/tempo-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tempo-xyz/agentic-access/tempo-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tempo-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tempo-xyz/rules/tempo-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/tempo-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/tempo-xyz/json-ld/tempo-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tempo-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/tempo-xyz/vocabulary/tempo-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tempo-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tempo-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tempo-xyz/asyncapi/tempo-xyz-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tempo-xyz-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tempo-xyz/data-model/tempo-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tempo-xyz-data-model.yml
- group: build
  href: https://artifacts.apis.io/tempo-xyz/cli/tempo-xyz-cli.yml
  title: ''
  type: CLI
  url: cli/tempo-xyz-cli.yml
- group: operate
  href: https://artifacts.apis.io/tempo-xyz/changelog/tempo-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tempo-xyz-changelog.yml
- group: design
  href: https://artifacts.apis.io/tempo-xyz/conventions/tempo-xyz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tempo-xyz-conventions.yml
- group: design
  href: https://artifacts.apis.io/tempo-xyz/conventions/tempo-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tempo-xyz-conventions.yml
- group: start
  href: https://artifacts.apis.io/tempo-xyz/sandbox/tempo-xyz-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tempo-xyz-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/tempoxyz/.github/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/tempo-xyz/authentication/tempo-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tempo-xyz-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://tempo.com/developers/docs/api/versioning-policy
- group: design
  href: https://artifacts.apis.io/tempo-xyz/lifecycle/tempo-xyz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tempo-xyz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tempo-xyz/errors/tempo-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tempo-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tempo-xyz/conformance/tempo-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tempo-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tempo-xyz/llms/tempo-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tempo-xyz-llms.txt
- group: auth
  href: https://artifacts.apis.io/tempo-xyz/well-known/tempo-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tempo-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/tempo-xyz/well-known/tempo-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tempo-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/tempo-xyz/hosts/tempo-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tempo-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/tempo-xyz/vendors/tempo-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tempo-xyz-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://tempo.com/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tempo.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tempoxyz
- group: docs
  title: ''
  type: Documentation
  url: https://tempo.com/developers/docs/api
- group: operate
  title: ''
  type: ChangeLog
  url: https://tempo.com/developers/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://tempo.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://tempo.com/developers/docs/routes/api-setup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.tempo.xyz/v1/blocks?chainId=testnet
- group: docs
  title: ''
  type: APIReference
  url: https://tempo.com/routes.md
- group: auth
  href: https://artifacts.apis.io/tempo-xyz/security/tempo-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tempo-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tempo-xyz/security/tempo-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tempo-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tempo.com
created: '2026-12-14'
description: Tempo is a purpose‑built blockchain platform enabling stablecoin financial products, global payments, and institutional settlement. It offers developers APIs to build stablecoin accounts, cross‑border payments, and AI‑agentic payment protocols, supporting over 95 currencies and billions in transaction volume.
image: https://tempo.com/og/2026-q4/og_2026-q4_core_home_logo-f5_v03.png
json_schemas:
- name: CreatedRoutesTransfer
  property_count: 30
  slug: tempo-xyz-created-routes-transfer
- name: EarnVaultDetail
  property_count: 18
  slug: tempo-xyz-earn-vault-detail
- name: EarnVaultEarnings
  property_count: 0
  slug: tempo-xyz-earn-vault-earnings
- name: EarnVaultFeeAccrualList
  property_count: 1
  slug: tempo-xyz-earn-vault-fee-accrual-list
- name: EarnVaultPosition
  property_count: 17
  slug: tempo-xyz-earn-vault-position
- name: RoutesTransfer
  property_count: 29
  slug: tempo-xyz-routes-transfer
jsonld:
- class_count: 120
  name: Tempo Xyz Context
  property_count: 99
  slug: tempo-xyz-context
layout: provider
modified: '2026-12-14'
name: Tempo
nav: Providers
network: true
overview: 'Tempo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Activities API, API Keys API, Apps API, and 35 more. Tagged areas include Payments, Stablecoins, Cross-Border Payments, Institutional Settlement, and Blockchain.


  The Tempo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tempo''s developer surface includes CLI, changelog, sandbox, authentication, documentation, engineering blog, getting-started guide, and 29 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Tempo API Rules
  rule_count: 61
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 17
  slug: tempo-xyz-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.88
      facet: regulatory
      mean: 19.5
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 49.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.79
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 69.2
    discoverability: 83.9
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 5.3
      total: 38
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Tempo Authentication
  slug: tempo-xyz-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tempo Domain Security
  slug: tempo-xyz-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Tempo Vulnerability Disclosure
  slug: tempo-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: tempo-xyz-create-and-list-webhooks
  slug: tempo-xyz-create-and-list-webhooks
  url: https://artifacts.apis.io/tempo-xyz/skills/tempo-xyz-create-and-list-webhooks.md
- name: tempo-xyz-create-deposit-address
  slug: tempo-xyz-create-deposit-address
  url: https://artifacts.apis.io/tempo-xyz/skills/tempo-xyz-create-deposit-address.md
- name: tempo-xyz-earn-register-and-check-eligibility
  slug: tempo-xyz-earn-register-and-check-eligibility
  url: https://artifacts.apis.io/tempo-xyz/skills/tempo-xyz-earn-register-and-check-eligibility.md
- name: tempo-xyz-quote-create-get-transfer
  slug: tempo-xyz-quote-create-get-transfer
  url: https://artifacts.apis.io/tempo-xyz/skills/tempo-xyz-quote-create-get-transfer.md
- name: tempo-xyz-request-higher-spend-limit
  slug: tempo-xyz-request-higher-spend-limit
  url: https://artifacts.apis.io/tempo-xyz/skills/tempo-xyz-request-higher-spend-limit.md
slug: tempo-xyz
tags:
- Payments
- Stablecoins
- Cross-Border Payments
- Institutional Settlement
- Blockchain
- Developer Platform
website: https://tempo.com
---
