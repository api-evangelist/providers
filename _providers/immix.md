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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 5
  name: IMMIX Agentic Access
  operation_count: 87
  slug: immix-agentic-access
  summary_line: 87 operations · 51 acting · 5 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: Deposit and withdrawal addresses declared on an account and verified by a second user.
  name: IMMIX Account addresses API
  slug: immix-account-addresses-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: 'What each account holds at its venue, as the venue last stated it: the latest reading per account and asset, published by the platform''s account connectors — never the platform''s own books.'
  name: IMMIX Account balances API
  slug: immix-account-balances-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: 'Venue accounts discovered through a credential: classified into a portfolio, approved, frozen, retired.'
  name: IMMIX Accounts API
  slug: immix-accounts-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: 'The organisation''s algo instances: created with a config document, started and stopped, re-configured while they run, halted all at once; the documents'' history, the orders an instance placed, and the'
  name: IMMIX Algos API
  slug: immix-algos-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: 'Per-asset limits: ticket size, approval threshold, reconciliation tolerance.'
  name: IMMIX Asset policies API
  slug: immix-asset-policies-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: The assets API from IMMIX — 2 operation(s) for assets.
  name: IMMIX Assets API
  slug: immix-assets-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: Per-chain transfer limits.
  name: IMMIX Chain policies API
  slug: immix-chain-policies-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: 'Venue API keys: created as proposals, approved under maker-checker, rotated and revoked. The key material is taken once and never served.'
  name: IMMIX Credentials API
  slug: immix-credentials-api
- baseURL: https://immix.xyz
  baseurl_source: declared
  description: The Enquiry API from IMMIX — 1 operation(s) for enquiry.
  name: IMMIX Enquiry API
  slug: immix-enquiry-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: Fills, joined to their order by `orderId`.
  name: IMMIX Executions API
  slug: immix-executions-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: The instruments API from IMMIX — 2 operation(s) for instruments.
  name: IMMIX Instruments API
  slug: immix-instruments-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: The outcome of a write that answered `202`.
  name: IMMIX Operations API
  slug: immix-operations-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: Submit, read and cancel orders.
  name: IMMIX Orders API
  slug: immix-orders-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: How the organisation groups its accounts.
  name: IMMIX Portfolios API
  slug: immix-portfolios-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: Per-instrument and organisation-wide order limits, and the trading halt.
  name: IMMIX Trading policies API
  slug: immix-trading-policies-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: Members of the organisation, and your own row.
  name: IMMIX Users API
  slug: immix-users-api
- baseURL: https://api.immix.xyz/v1
  baseurl_source: declared
  description: The venues API from IMMIX — 2 operation(s) for venues.
  name: IMMIX Venues API
  slug: immix-venues-api
artifact_total: 71
common:
- group: other
  href: https://artifacts.apis.io/immix/capabilities/immix-capability-edges.yml
  title: IMMIX Business Capability Map
  type: CapabilityMap
  url: capabilities/immix-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/immix/agentic-access/immix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/immix-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/immix/rules/immix-rules.yml
  title: ''
  type: Spectral
  url: rules/immix-rules.yml
- group: design
  href: https://artifacts.apis.io/immix/json-ld/immix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/immix-context.jsonld
- group: design
  href: https://artifacts.apis.io/immix/vocabulary/immix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/immix-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/immix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/immix/data-model/immix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/immix-data-model.yml
- group: operate
  href: https://artifacts.apis.io/immix/changelog/immix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/immix-changelog.yml
- group: design
  href: https://artifacts.apis.io/immix/conventions/immix-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/immix-conventions.yml
- group: design
  href: https://artifacts.apis.io/immix/conventions/immix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/immix-conventions.yml
- group: auth
  href: https://artifacts.apis.io/immix/security/immix-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/immix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/immix/authentication/immix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/immix-authentication.yml
- group: design
  href: https://artifacts.apis.io/immix/lifecycle/immix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/immix-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/immix/errors/immix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/immix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/immix/conformance/immix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/immix-conformance.yml
- group: other
  href: https://artifacts.apis.io/immix/overlays/immix-enquiry-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/immix-enquiry-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/immix/llms/immix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/immix-llms.txt
- group: auth
  href: https://artifacts.apis.io/immix/well-known/immix-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/immix-security.txt
- group: auth
  href: https://artifacts.apis.io/immix/well-known/immix-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/immix-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/immix/well-known/immix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/immix-well-known.yml
- group: other
  href: https://artifacts.apis.io/immix/hosts/immix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/immix-hosts.yml
- group: other
  href: https://artifacts.apis.io/immix/vendors/immix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/immix-vendors.yml
- group: build
  href: https://artifacts.apis.io/immix/packages/immix-packages.yml
  title: ''
  type: SDKs
  url: packages/immix-packages.yml
- group: build
  href: https://artifacts.apis.io/immix/packages/immix-packages.yml
  title: ''
  type: Packages
  url: packages/immix-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://immix.xyz/press/immix-raises-3-5-million
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.immix.xyz/trading/changelog/overview
- group: auth
  href: https://artifacts.apis.io/immix/security/immix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/immix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/immix/security/immix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://immix.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.immix.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.immix.xyz/trading/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.immix.xyz/trading/api-reference/rest-api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.immix.xyz/trading/docs/quickstart.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coinstrats
created: '2026-10-29'
description: IMMIX is an AI-native trading firm that makes markets in non-USD stablecoin FX, providing direct executable liquidity for payment firms, stablecoin issuers, venues and platforms. Leveraging deep‑learning models, IMMIX forecasts market states across thousands of instruments, pricing and trading them as principal. The platform offers a REST API and WebSocket market‑data streams, enabling clients to integrate stablecoin FX liquidity into their services with high throughput and low latency. IMMIX aims to decentralize stablecoin liquidity beyond the dollar, reducing conversion costs and improving market efficiency.
image: https://immix.xyz/og/immix.png
json_schemas:
- name: Accepted
  property_count: 1
  slug: immix-accepted
- name: AccountAddressRow
  property_count: 13
  slug: immix-account-address-row
- name: DeclareAccountAddressBodyChain
  property_count: 0
  slug: immix-account-addresses-declare-account-address-body-chain
- name: ListAccountAddressesResponse
  property_count: 7
  slug: immix-account-addresses-list-account-addresses-response
- name: ListAccountBalancesResponse
  property_count: 7
  slug: immix-account-balances-list-account-balances-response
- name: AccountRow
  property_count: 17
  slug: immix-account-row
- name: ClassifyAccountBodyLocation
  property_count: 0
  slug: immix-accounts-classify-account-body-location
- name: ClassifyAccountBodyOwnership
  property_count: 0
  slug: immix-accounts-classify-account-body-ownership
- name: ClassifyAccountBodyPurpose
  property_count: 0
  slug: immix-accounts-classify-account-body-purpose
- name: FreezeAccountBodyReason
  property_count: 0
  slug: immix-accounts-freeze-account-body-reason
- name: ListAccountsResponse
  property_count: 7
  slug: immix-accounts-list-accounts-response
- name: AlgoConfigRow
  property_count: 16
  slug: immix-algo-config-row
- name: AlgoInstanceRow
  property_count: 18
  slug: immix-algo-instance-row
- name: HaltAlgosResponse
  property_count: 8
  slug: immix-algos-halt-algos-response
- name: ListInstanceConfigsAlgosResponse
  property_count: 6
  slug: immix-algos-list-instance-configs-algos-response
- name: ListInstanceOrdersAlgosResponse
  property_count: 6
  slug: immix-algos-list-instance-orders-algos-response
- name: ListVersionsAlgosResponse
  property_count: 6
  slug: immix-algos-list-versions-algos-response
- name: ListAssetPoliciesResponse
  property_count: 7
  slug: immix-asset-policies-list-asset-policies-response
- name: AssetPolicyRow
  property_count: 13
  slug: immix-asset-policy-row
- name: ListChainPoliciesResponse
  property_count: 7
  slug: immix-chain-policies-list-chain-policies-response
- name: ChainPolicyRow
  property_count: 15
  slug: immix-chain-policy-row
- name: CredentialRow
  property_count: 34
  slug: immix-credential-row
- name: AssetPage
  property_count: 5
  slug: immix-data-asset-page
- name: Asset
  property_count: 4
  slug: immix-data-asset
- name: Instrument
  property_count: 34
  slug: immix-data-instrument
- name: VenuePage
  property_count: 5
  slug: immix-data-venue-page
- name: Venue
  property_count: 4
  slug: immix-data-venue
- name: GetExecutionsResponse
  property_count: 20
  slug: immix-executions-get-executions-response
- name: ListExecutionsResponse
  property_count: 7
  slug: immix-executions-list-executions-response
- name: LeadSubmission
  property_count: 4
  slug: immix-lead-submission
- name: Me
  property_count: 11
  slug: immix-me
- name: OperationRecord
  property_count: 7
  slug: immix-operation-record
- name: CancelOrdersResponse
  property_count: 40
  slug: immix-orders-cancel-orders-response
- name: GetOrdersResponse
  property_count: 40
  slug: immix-orders-get-orders-response
- name: SubmitOrdersResponse
  property_count: 40
  slug: immix-orders-submit-orders-response
- name: PortfolioRow
  property_count: 7
  slug: immix-portfolio-row
- name: ListPortfoliosResponse
  property_count: 7
  slug: immix-portfolios-list-portfolios-response
- name: SubmitAssetPolicyBody
  property_count: 7
  slug: immix-submit-asset-policy-body
- name: SubmitChainPolicyBody
  property_count: 9
  slug: immix-submit-chain-policy-body
- name: TradingPolicyRow
  property_count: 18
  slug: immix-trading-policy-row
- name: UpsertPortfolioBody
  property_count: 3
  slug: immix-upsert-portfolio-body
- name: UpsertUserBody
  property_count: 7
  slug: immix-upsert-user-body
- name: UserRow
  property_count: 16
  slug: immix-user-row
- name: GetMyOrgsUsersResponse
  property_count: 6
  slug: immix-users-get-my-orgs-users-response
- name: ListUsersResponse
  property_count: 7
  slug: immix-users-list-users-response
- name: ReinviteUserBodyPreset
  property_count: 0
  slug: immix-users-reinvite-user-body-preset
jsonld:
- class_count: 120
  name: Immix Context
  property_count: 117
  slug: immix-context
layout: provider
modified: '2026-10-29'
name: IMMIX
nav: Providers
network: true
overview: 'IMMIX publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account addresses API, Account balances API, Accounts API, and 14 more. Tagged areas include Company, Fintech, Stablecoins, Foreign Exchange, and Artificial Intelligence.


  The IMMIX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IMMIX''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, and 29 more developer resources.'
random_paper: 28
rate_limits:
- limit_count: 0
  name: IMMIX Rate Limits
  slug: immix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: IMMIX API Rules
  rule_count: 20
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 4
  slug: immix-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.71
  coverage:
    artifact_dirs: 34
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 36.5
    discoverability: 85.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/immix/immix-2026-11-03T133712.png
security:
- kind: authentication
  name: IMMIX Authentication
  slug: immix-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: IMMIX Domain Security
  slug: immix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IMMIX Vulnerability Disclosure
  slug: immix-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: create-user
  slug: immix-create-user
  url: https://artifacts.apis.io/immix/skills/immix-create-user.md
slug: immix
tags:
- Company
- Fintech
- Stablecoins
- Foreign Exchange
- Artificial Intelligence
website: https://immix.xyz/
---
