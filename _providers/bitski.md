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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Bitski Agentic Access
  operation_count: 35
  slug: bitski-agentic-access
  summary_line: 35 operations · 14 acting
api_count: 2
apis:
- baseURL: https://api.bitski.com
  baseurl_source: declared
  description: The activity API from Bitski — 1 operation(s) for activity.
  name: Bitski Activity API
  slug: bitski-activity-api
- baseURL: https://api.bitski.com
  baseurl_source: declared
  description: The Commerce API from Bitski — 10 operation(s) for commerce.
  name: Bitski Commerce API
  slug: bitski-commerce-api
- baseURL: https://api.bitski.com
  baseurl_source: declared
  description: The Droplinks API from Bitski — 3 operation(s) for droplinks.
  name: Bitski Droplinks API
  slug: bitski-droplinks-api
- baseURL: https://api.bitski.com
  baseurl_source: declared
  description: The Minting API from Bitski — 8 operation(s) for minting.
  name: Bitski Minting API
  slug: bitski-minting-api
- baseURL: https://api.bitski.com
  baseurl_source: declared
  description: The Token Gating API from Bitski — 3 operation(s) for token gating.
  name: Bitski Token Gating API
  slug: bitski-token-gating-api
artifact_total: 19
asyncapis:
- description: ''
  name: Bitski Activity Webhooks
  slug: bitski-activity-webhooks
collections:
- collection_type: open
  name: NFT Service APIs activity API
  slug: open-bitski-activity-api
- collection_type: open
  name: NFT Service APIs activity Commerce API
  slug: open-bitski-commerce-api
- collection_type: open
  name: NFT Service APIs activity Droplinks API
  slug: open-bitski-droplinks-api
- collection_type: open
  name: NFT Service APIs activity Minting API
  slug: open-bitski-minting-api
- collection_type: open
  name: NFT Service APIs activity Token Gating API
  slug: open-bitski-token-gating-api
common:
- group: other
  href: https://artifacts.apis.io/bitski/overlays/bitski-nft-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bitski-nft-service-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://bitski.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bitski.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bitski.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bitski.com/wallet-as-a-service/nft-apis/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bitski.com/wallet-as-a-service/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.bitski.com/integrations/faq
- group: company
  title: ''
  type: Blog
  url: https://blog.bitski.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BitskiCo
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bitski.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bitski.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitski.com/privacy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/bitski
- group: build
  href: https://artifacts.apis.io/bitski/packages/bitski-packages.yml
  title: ''
  type: Packages
  url: packages/bitski-packages.yml
- group: build
  href: https://artifacts.apis.io/bitski/packages/bitski-packages.yml
  title: ''
  type: SDKs
  url: packages/bitski-packages.yml
- group: design
  href: https://artifacts.apis.io/bitski/components/bitski-components.yml
  title: ''
  type: Components
  url: components/bitski-components.yml
- group: auth
  href: https://artifacts.apis.io/bitski/authentication/bitski-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitski-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bitski/scopes/bitski-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bitski-scopes.yml
- group: design
  href: https://artifacts.apis.io/bitski/conventions/bitski-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitski-conventions.yml
- group: design
  href: https://artifacts.apis.io/bitski/errors/bitski-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitski-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitski/lifecycle/bitski-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitski-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bitski/changelog/bitski-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bitski-changelog.yml
- group: design
  href: https://artifacts.apis.io/bitski/data-model/bitski-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitski-data-model.yml
- group: design
  href: https://artifacts.apis.io/bitski/conformance/bitski-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitski-conformance.yml
- group: design
  href: https://artifacts.apis.io/bitski/asyncapi/bitski-activity-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bitski-activity-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bitski/mcp/bitski-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bitski-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bitski/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bitski/well-known/bitski-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitski-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bitski/agentic-access/bitski-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitski-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bitski/security/bitski-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitski-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bitski/llms/bitski-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitski-llms.txt
created: '2026-07-17'
description: Bitski is a Web3 wallet-as-a-service (WaaS) and NFT infrastructure provider that lets developers embed secure, hardware-backed crypto wallets and onboarding into web and mobile applications without users installing an extension. Its platform spans OAuth2/OIDC authentication, wallet creation (account-abstraction, hardware-backed, on-chain multi-sig, and seed-phrase import), and a suite of NFT Service APIs for minting, commerce (credit card, ACH, and crypto checkout), token gating, droplinks, auctions, and wallet experience data (balances, activity, portfolio, floor prices). Bitski publishes REST OpenAPI specs served from api.bitski.com, JavaScript/React and iOS SDKs, activity webhooks, and node infrastructure for EVM chains. Backed by a16z and Kindred Ventures.
image: https://cdn.bitskistatic.com/images/favicons/favicon-2f714ec5ebed6f2ec47661e04dd1322b.png
layout: provider
modified: '2026-07-18'
name: Bitski
nav: Providers
network: true
overview: 'Bitski publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Activity API, Commerce API, Droplinks API, and 2 more. Tagged areas include Web3, Crypto Wallet, Wallet as a Service, NFT, and Blockchain.


  The Bitski catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bitski''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 24 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Bitski API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 6
  slug: bitski-rules
scopes:
- name: Bitski Scopes
  scope_count: 2
  slug: bitski-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.01
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bitski/bitski-2026-08-17T122909.png
security:
- kind: authentication
  name: Bitski Authentication
  slug: bitski-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: Bitski Domain Security
  slug: bitski-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Sell NFTs with Bitski Commerce
  slug: bitski-commerce-checkout
  url: https://artifacts.apis.io/bitski/skills/bitski-commerce-checkout.md
- name: Mint an NFT with Bitski
  slug: bitski-mint-nft
  url: https://artifacts.apis.io/bitski/skills/bitski-mint-nft.md
- name: Token-gate access with Bitski
  slug: bitski-token-gate
  url: https://artifacts.apis.io/bitski/skills/bitski-token-gate.md
slug: bitski
tags:
- Web3
- Crypto Wallet
- Wallet as a Service
- NFT
- Blockchain
- Authentication
- OAuth
- Payments
- Developer Tools
- Company
website: https://bitski.com/
---
