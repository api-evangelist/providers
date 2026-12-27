---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: BetSolutions Agentic Access
  operation_count: 6
  slug: betsolutions-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 7
apis:
- description: Player information and data retrieval endpoints including player profile details, rake data by date range, and game list retrieval with product metadata.
  name: BetSolutions Player API
  slug: player-api
- description: Slot game integration and campaign management including freespin campaign creation, deactivation, configuration retrieval, and player assignment for promotional campaigns.
  name: BetSolutions Slots API
  slug: slots-api
- description: Multiplayer table game integration supporting Backgammon, Bura, Okey, Domino, and Seka. Includes tournament management with types and statuses, and achievement systems for player engagement.
  name: BetSolutions Table Games API
  slug: table-games-api
- description: Provably fair game integration for Zeppelin, High Low, Dice, Mines, and Plinko. Provides jackpot history, multiplier history, and freebet creation for provably fair game mechanics.
  name: BetSolutions Provably Fair Games API
  slug: provably-fair-api
- description: Third-party sportsbook integration starting with BCBetting, providing bet retrieval, bonus management, and player-specific bonus operations.
  name: BetSolutions Third-Party Integration API
  slug: third-party-api
- baseURL: https://api.betsolutions.com/v1
  baseurl_source: spec
  description: Player information and game data retrieval
  name: BetSolutions Player API
  slug: betsolutions-player-api
- baseURL: https://api.betsolutions.com/v1
  baseurl_source: spec
  description: BetSolutions-managed wallet operations for transfer mode integration
  name: BetSolutions Transfer Wallet API
  slug: betsolutions-transfer-wallet-api
artifact_total: 94
collections:
- collection_type: open
  name: BetSolutions Wallet Player API
  slug: open-betsolutions-player-api
- collection_type: open
  name: BetSolutions Wallet Player Transfer Wallet API
  slug: open-betsolutions-transfer-wallet-api
common:
- group: commercial
  href: https://artifacts.apis.io/betsolutions/plans/betsolutions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/betsolutions-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/betsolutions/rate-limits/betsolutions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/betsolutions-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/betsolutions/finops/betsolutions-finops.yml
  title: ''
  type: FinOps
  url: finops/betsolutions-finops.yml
- group: agent
  href: https://artifacts.apis.io/betsolutions/agentic-access/betsolutions-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/betsolutions-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/betsolutions/security/betsolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betsolutions-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/betsolutions/authentication/betsolutions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/betsolutions-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/betsolutions-llc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/betsolutions-games
- group: docs
  title: ''
  type: Documentation
  url: https://docs.betsolutions.com/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.betsolutions.com/
- group: company
  title: ''
  type: Website
  url: https://betsolutions.com
- group: build
  title: .NET SDK (NuGet)
  type: SDKs
  url: https://www.nuget.org/packages/BetSolutions
- group: build
  title: PHP SDK (Composer)
  type: SDKs
  url: https://packagist.org/packages/betsolutions/casino-api
- group: design
  href: https://artifacts.apis.io/betsolutions/rules/betsolutions-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/betsolutions-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/betsolutions/vocabulary/betsolutions-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/betsolutions-vocabulary.yaml
created: '2025-02-24'
description: BetSolutions provides a casino and gaming platform API offering a two-way HTTP API with JSON data format for implementing requests and responses for slots, single and multiplayer games, and other casino platform services. The platform supports transfer and seamless wallet integration modes, slot campaigns with freespins, table games, provably fair games, poker, and third-party sportsbook integrations. Authentication uses SHA-256 hash-based signing with merchant secret keys.
examples:
- key_count: 6
  name: BetSolutions Authenticateplayer Example
  slug: betsolutions-authenticateplayer-example
- key_count: 6
  name: BetSolutions Depositfunds Example
  slug: betsolutions-depositfunds-example
- key_count: 6
  name: BetSolutions Getbalance Example
  slug: betsolutions-getbalance-example
- key_count: 6
  name: BetSolutions Getgamelist Example
  slug: betsolutions-getgamelist-example
- key_count: 6
  name: BetSolutions Getplayerinfo Example
  slug: betsolutions-getplayerinfo-example
- key_count: 6
  name: BetSolutions Withdrawfunds Example
  slug: betsolutions-withdrawfunds-example
- key_count: 3
  name: Wallet Api Auth Response Example
  slug: wallet-api-auth-response-example
- key_count: 3
  name: Wallet Api Balance Request Example
  slug: wallet-api-balance-request-example
- key_count: 4
  name: Wallet Api Balance Response Example
  slug: wallet-api-balance-response-example
- key_count: 6
  name: Wallet Api Deposit Request Example
  slug: wallet-api-deposit-request-example
- key_count: 3
  name: Wallet Api Error Response Example
  slug: wallet-api-error-response-example
- key_count: 7
  name: Wallet Api Game Example
  slug: wallet-api-game-example
- key_count: 2
  name: Wallet Api Game List Request Example
  slug: wallet-api-game-list-request-example
- key_count: 2
  name: Wallet Api Game List Response Example
  slug: wallet-api-game-list-response-example
- key_count: 3
  name: Wallet Api Player Info Request Example
  slug: wallet-api-player-info-request-example
- key_count: 8
  name: Wallet Api Player Info Response Example
  slug: wallet-api-player-info-response-example
- key_count: 4
  name: Wallet Api Wallet Transaction Response Example
  slug: wallet-api-wallet-transaction-response-example
- key_count: 6
  name: Wallet Api Withdraw Request Example
  slug: wallet-api-withdraw-request-example
features:
- description: BetSolutions-managed wallet with deposit, withdraw, and balance operations for casino operators.
  name: Transfer Wallet Mode
- description: Operator-side wallet integration where BetSolutions calls the operator's server for bet, win, and balance operations.
  name: Seamless Wallet Mode
- description: Secure request signing using SHA-256 hash algorithm with merchant secret keys and pipe-separated parameter concatenation.
  name: SHA-256 Authentication
- description: Slot game integration with freespin campaign management, player assignment, and campaign configuration.
  name: Slot Games
- description: Multiplayer table games including Backgammon, Bura, Okey, Domino, and Seka with tournament support.
  name: Table Games
- description: Cryptographically verifiable games including Zeppelin, High Low, Dice, Mines, and Plinko.
  name: Provably Fair Games
- description: Poker integration with jackpot tracking and daily financial reporting.
  name: Poker
- description: Integration with BCBetting sportsbook platform for bet and bonus management.
  name: Third-Party Sportsbook
- description: Official SDK packages available for .NET (NuGet), PHP (Composer), and Java (JAR) platforms.
  name: SDK Packages
- description: API supports 11 languages for international casino operator deployments.
  name: Multi-Language Support
- description: ISO 4217 currency codes for international payment processing.
  name: Multi-Currency Support
finops:
- has_sources: true
  method: generated
  name: BetSolutions Finops
  primary_unit: GGR
  service_category: iGaming Platform / Casino APIs
  slug: betsolutions-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/betsolutions.png
integrations:
- description: Third-party sportsbook integration providing sports betting functionality for casino operators.
  name: BCBetting
- description: .NET SDK available via NuGet for easy integration in .NET casino platform backends.
  name: NuGet Package Manager
- description: PHP SDK available via Composer for PHP-based casino platform implementations.
  name: Composer Package Manager
- description: Java SDK available as a JAR package for Java-based casino platform implementations.
  name: Java JAR
json_schemas:
- name: AuthResponse
  property_count: 3
  slug: betsolutions-authresponse
- name: BalanceRequest
  property_count: 3
  slug: betsolutions-balancerequest
- name: BalanceResponse
  property_count: 4
  slug: betsolutions-balanceresponse
- name: DepositRequest
  property_count: 6
  slug: betsolutions-depositrequest
- name: ErrorResponse
  property_count: 3
  slug: betsolutions-errorresponse
- name: Game
  property_count: 7
  slug: betsolutions-game
- name: GameListRequest
  property_count: 2
  slug: betsolutions-gamelistrequest
- name: GameListResponse
  property_count: 2
  slug: betsolutions-gamelistresponse
- name: PlayerInfoRequest
  property_count: 3
  slug: betsolutions-playerinforequest
- name: PlayerInfoResponse
  property_count: 8
  slug: betsolutions-playerinforesponse
- name: WalletTransactionResponse
  property_count: 4
  slug: betsolutions-wallettransactionresponse
- name: WithdrawRequest
  property_count: 6
  slug: betsolutions-withdrawrequest
- name: AuthResponse
  property_count: 3
  slug: wallet-api-auth-response
- name: BalanceRequest
  property_count: 3
  slug: wallet-api-balance-request
- name: BalanceResponse
  property_count: 4
  slug: wallet-api-balance-response
- name: DepositRequest
  property_count: 6
  slug: wallet-api-deposit-request
- name: ErrorResponse
  property_count: 3
  slug: wallet-api-error-response
- name: GameListRequest
  property_count: 2
  slug: wallet-api-game-list-request
- name: GameListResponse
  property_count: 2
  slug: wallet-api-game-list-response
- name: Game
  property_count: 7
  slug: wallet-api-game
- name: PlayerInfoRequest
  property_count: 3
  slug: wallet-api-player-info-request
- name: PlayerInfoResponse
  property_count: 8
  slug: wallet-api-player-info-response
- name: WalletTransactionResponse
  property_count: 4
  slug: wallet-api-wallet-transaction-response
- name: WithdrawRequest
  property_count: 6
  slug: wallet-api-withdraw-request
json_structures:
- name: BetSolutions Structure
  property_count: 0
  slug: betsolutions-structure
- name: Wallet Api Auth Response Structure
  property_count: 3
  slug: wallet-api-auth-response-structure
- name: Wallet Api Balance Request Structure
  property_count: 3
  slug: wallet-api-balance-request-structure
- name: Wallet Api Balance Response Structure
  property_count: 4
  slug: wallet-api-balance-response-structure
- name: Wallet Api Deposit Request Structure
  property_count: 6
  slug: wallet-api-deposit-request-structure
- name: Wallet Api Error Response Structure
  property_count: 3
  slug: wallet-api-error-response-structure
- name: Wallet Api Game List Request Structure
  property_count: 2
  slug: wallet-api-game-list-request-structure
- name: Wallet Api Game List Response Structure
  property_count: 2
  slug: wallet-api-game-list-response-structure
- name: Wallet Api Game Structure
  property_count: 7
  slug: wallet-api-game-structure
- name: Wallet Api Player Info Request Structure
  property_count: 3
  slug: wallet-api-player-info-request-structure
- name: Wallet Api Player Info Response Structure
  property_count: 8
  slug: wallet-api-player-info-response-structure
- name: Wallet Api Wallet Transaction Response Structure
  property_count: 4
  slug: wallet-api-wallet-transaction-response-structure
- name: Wallet Api Withdraw Request Structure
  property_count: 6
  slug: wallet-api-withdraw-request-structure
jsonld:
- class_count: 14
  name: Betsolutions Wallet Api Context
  property_count: 23
  slug: betsolutions-wallet-api-context
layout: provider
modified: '2026-05-19'
name: BetSolutions
nav: Providers
network: true
overview: 'BetSolutions is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Player API, Transfer Wallet API, and 5 more. Tagged areas include Betting, Casinos, Gaming, Gambling, and Slots.


  The BetSolutions catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  BetSolutions'' developer surface includes authentication, documentation, and 13 more developer resources.'
plans:
- name: BetSolutions Plans Pricing
  plan_count: 1
  slug: betsolutions-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: BetSolutions Rate Limits
  slug: betsolutions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BetSolutions — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: betsolutions-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: BetSolutions API Rules
  rule_count: 33
  severity_counts:
    error: 15
    hint: 0
    info: 3
    warn: 15
  slug: betsolutions-spectral-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.82
  coverage:
    artifact_dirs: 18
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 27.3
    contract_quality: 25.9
    developer_ergonomics: 27.9
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 23.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/betsolutions/betsolutions-2026-06-20T173201.png
security:
- kind: authentication
  name: BetSolutions Authentication
  slug: betsolutions-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: BetSolutions Domain Security
  slug: betsolutions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: betsolutions
tags:
- Betting
- Casinos
- Gaming
- Gambling
- Slots
- Sports Betting
use_cases:
- description: Online casino operators integrate BetSolutions APIs to offer slots, table games, and card games to players.
  name: Casino Platform Integration
- description: Casino operators choose transfer or seamless wallet mode to manage player funds and game transactions.
  name: Wallet Integration
- description: Marketing teams create and manage freespin slot campaigns to acquire and retain players.
  name: Freespin Campaigns
- description: Operators run tournaments for multiplayer table games with configurable types and prize structures.
  name: Tournament Management
- description: Platforms offering cryptographically verifiable game results using BetSolutions' provably fair API.
  name: Provably Fair Gaming
- description: Operators add sports betting capabilities through the BCBetting third-party integration.
  name: Sportsbook Integration
website: https://betsolutions.com
---
