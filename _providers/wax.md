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
api_count: 2
apis:
- description: Public Antelope/EOSIO Chain API for the WAX blockchain — query chain state (get_info, get_account, get_table_rows, get_currency_balance) and submit signed transactions (push_transaction/send_transacti
  name: WAX Chain API (Antelope RPC)
  slug: wax-chain-api-antelope-rpc
- description: Hyperion full-history API for the WAX chain — query historical actions, transactions, and state deltas at /v1/history/* and /v2/*.
  name: WAX Hyperion History API
  slug: wax-hyperion-history-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://wax.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.wax.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wax.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wax.io/build/dapp-development/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wax.io/learn/about-wax/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/worldwide-asset-exchange
- group: company
  title: ''
  type: Blog
  url: https://medium.com/wax-io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wax.io
- group: start
  title: ''
  type: SignUp
  url: https://all-access.wax.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wax.io/wcw-tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wax.io/privacy-policy/
- group: build
  href: https://artifacts.apis.io/wax/packages/wax-packages.yml
  title: ''
  type: Packages
  url: packages/wax-packages.yml
- group: build
  href: https://artifacts.apis.io/wax/packages/wax-packages.yml
  title: ''
  type: SDKs
  url: packages/wax-packages.yml
- group: auth
  href: https://artifacts.apis.io/wax/authentication/wax-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wax-authentication.yml
- group: design
  href: https://artifacts.apis.io/wax/conventions/wax-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wax-conventions.yml
- group: design
  href: https://artifacts.apis.io/wax/conformance/wax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wax-conformance.yml
- group: design
  href: https://artifacts.apis.io/wax/lifecycle/wax-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wax-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/wax/security/wax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wax-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wax/llms/wax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wax-llms.txt
- group: commercial
  href: https://artifacts.apis.io/wax/terms/wax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wax/privacy/wax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wax-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wax/eligibility/wax-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wax-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wax/ai-preferences/wax-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wax-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wax/data-license/wax-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wax-data-license.yml
created: '2026-07-17'
description: WAX (Worldwide Asset eXchange) is a purpose-built, carbon-neutral layer-1 blockchain and protocol token for NFTs, blockchain gaming, and e-commerce, built as an Antelope (EOSIO fork) chain. Developers build dApps against the public Antelope Chain API (/v1/chain/*) and the Hyperion History API, and integrate the WAX Cloud Wallet through the official @waxio JavaScript SDKs (waxjs, sdk-react-native). Read RPC endpoints are unauthenticated; state changes are authorized by client-side secp256k1 transaction signatures rather than API keys or OAuth. WAX also operates microservices such as WAX Cloud Wallet, the WAX RNG oracle, and vIRL. Backed by Pantera Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wax.png
layout: provider
modified: '2026-07-21'
name: WAX
nav: Providers
network: true
overview: 'WAX is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, NFT, and Web3.


  WAX''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, authentication, and 18 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 19.5
      score: 15.8
      weight: 0.15
    base: 26.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.08
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 26.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wax/wax-2026-09-02T170503.png
security:
- kind: authentication
  name: WAX Authentication
  slug: wax-authentication
  summary_line: none/signature · 3 schemes
- kind: domain-security
  name: WAX Domain Security
  slug: wax-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: wax
tags:
- Company
- Cryptocurrency
- Blockchain
- NFT
- Web3
- Gaming
- Antelope
- Wallets
website: https://wax.io/
---
