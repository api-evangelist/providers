---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/rly-network/security/rly-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rly-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rly.network
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.rallyprotocol.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rallyprotocol.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rallyprotocol.com/react-native-expo/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rally-dfs
- group: company
  title: ''
  type: Blog
  url: https://blog.rallyprotocol.com
- group: start
  title: ''
  type: SignUp
  url: https://app.rallyprotocol.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rly.network/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rly.network/privacy-policy/
- group: build
  href: https://artifacts.apis.io/rly-network/packages/rly-network-packages.yml
  title: ''
  type: Packages
  url: packages/rly-network-packages.yml
- group: build
  href: https://artifacts.apis.io/rly-network/packages/rly-network-packages.yml
  title: ''
  type: SDKs
  url: packages/rly-network-packages.yml
- group: auth
  href: https://artifacts.apis.io/rly-network/authentication/rly-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rly-network-authentication.yml
- group: agent
  href: https://artifacts.apis.io/rly-network/llms/rly-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rly-network-llms.txt
- group: agent
  href: https://artifacts.apis.io/rly-network/well-known/rly-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rly-network-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/rly-network/terms/rly-network-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rly-network-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rly-network/privacy/rly-network-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rly-network-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rly-network/eligibility/rly-network-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rly-network-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rly-network/ai-preferences/rly-network-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rly-network-ai-preferences.yml
created: '2026-07-17'
description: RLY Network (Rally Protocol) is a permissionless, open-source web3 toolkit that lets mobile and game developers add blockchain features to consumer apps without requiring users to understand crypto. Its core products are natively embedded, self-custodial wallets — keys are generated and encrypted in the device secure enclave with cloud backup, no signups or third-party logins — and gasless transactions, where minting, claiming, and transferring tokens or NFTs are relayed through a GSN gas-station paymaster so end users never pay gas. RLY ships first-party SDKs for React Native/Expo, Flutter, and Unity rather than a hosted REST API; developers get a project API key from the RallyProtocol dashboard and build on Base. The RLY Network Association is backed by a16z, Coinbase Ventures, and Battery Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rly-network.png
layout: provider
modified: '2026-07-21'
name: RLY Network
nav: Providers
network: true
overview: 'RLY Network is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Blockchain, Wallets, and Mobile SDK.


  RLY Network''s developer surface includes documentation, getting-started guide, engineering blog, signup flow, authentication, and 14 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 24.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.64
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 23.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rly-network/rly-network-2026-09-02T153944.png
security:
- kind: authentication
  name: RLY Network Authentication
  slug: rly-network-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RLY Network Domain Security
  slug: rly-network-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rly-network
tags:
- Company
- Web3
- Blockchain
- Wallets
- Mobile SDK
- Gasless Transactions
- Cryptocurrency
- Developer Tools
website: https://rly.network
---
