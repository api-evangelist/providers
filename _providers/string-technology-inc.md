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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for String's fiat-for-Web3-gaming platform — quotes and transactions (fiat on/off ramp, NFT purchase, cross-chain), plus management of API keys, contracts, platforms (games), members, organiz
  name: String API
  slug: string-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://string.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.string.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.string.xyz
- group: docs
  title: ''
  type: APIReference
  url: https://docs.string.xyz/reference/get_apikeys
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.string.xyz/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/String-xyz
- group: start
  title: ''
  type: SignUp
  url: https://sandbox.string.xyz/login
- group: start
  href: https://artifacts.apis.io/string-technology-inc/sandbox/string-technology-inc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/string-technology-inc-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/string-technology-inc/llms/string-technology-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/string-technology-inc-llms.txt
- group: build
  href: https://artifacts.apis.io/string-technology-inc/packages/string-technology-inc-packages.yml
  title: ''
  type: Packages
  url: packages/string-technology-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/string-technology-inc/packages/string-technology-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/string-technology-inc-packages.yml
- group: design
  href: https://artifacts.apis.io/string-technology-inc/components/string-technology-inc-components.yml
  title: ''
  type: Components
  url: components/string-technology-inc-components.yml
- group: auth
  href: https://artifacts.apis.io/string-technology-inc/authentication/string-technology-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/string-technology-inc-authentication.yml
- group: design
  href: https://artifacts.apis.io/string-technology-inc/errors/string-technology-inc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/string-technology-inc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/string-technology-inc/conventions/string-technology-inc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/string-technology-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/string-technology-inc/conformance/string-technology-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/string-technology-inc-conformance.yml
- group: design
  href: https://artifacts.apis.io/string-technology-inc/lifecycle/string-technology-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/string-technology-inc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/string-technology-inc/data-model/string-technology-inc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/string-technology-inc-data-model.yml
- group: agent
  href: https://artifacts.apis.io/string-technology-inc/mcp/string-technology-inc-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/string-technology-inc-mcp.yml
- group: auth
  href: https://artifacts.apis.io/string-technology-inc/security/string-technology-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/string-technology-inc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/string-technology-inc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: String (string.xyz) is a fiat interoperability platform for Web3 gaming, operated by String Technology Inc and backed by 500 Global. String lets game developers accept credit-card and bank payments natively inside their games, acting as the merchant of record and counterparty for fiat on/off ramps, NFT purchases, and cross-chain payments. A player pays fiat on traditional rails and String delivers the digital asset on-chain — either by interacting with the game's smart contract to mint/send an NFT or by sending a token from its treasury to the player's wallet. String ships three integration surfaces — String Checkout (drop-in payment app), a Unity SDK, and String Direct (custom web SDK) — all wrapping a REST API at string-api.xyz that covers API keys, contracts, platforms (games), members, organizations, users (players), saved cards, wallet-signature login, quotes, and transactions. Not to be confused with String (usestring.ai), a separate company that offers a web access API
  for AI agents.
image: https://avatars.githubusercontent.com/u/104804397?v=4
layout: provider
modified: '2026-07-21'
name: String Technology
nav: Providers
network: true
overview: 'String Technology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Web3, Gaming, and Fiat On-Ramp.


  String Technology''s developer surface includes documentation, API reference, getting-started guide, signup flow, sandbox, authentication, and 15 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    base: 19.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 49.4
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 18.0
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/string-technology-inc/string-technology-inc-2026-09-02T161015.png
security:
- kind: authentication
  name: String Technology Authentication
  slug: string-technology-inc-authentication
  summary_line: apiKey/walletSignature/session · 4 schemes
- kind: domain-security
  name: String Technology Domain Security
  slug: string-technology-inc-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: Quote and execute a String transaction
  slug: string-technology-inc-quote-and-transact
  url: https://artifacts.apis.io/string-technology-inc/skills/string-technology-inc-quote-and-transact.md
slug: string-technology-inc
tags:
- Company
- Payments
- Web3
- Gaming
- Fiat On-Ramp
- Cryptocurrency
- NFT
- Merchant of Record
- Developer Tools
website: https://string.xyz
---
