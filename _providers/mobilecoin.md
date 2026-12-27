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
  - '{''url'': ''https://mobilecoin.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.sentz.com/ — a different registrable domain (mobilecoin.com -> sentz.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 8.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JSON-RPC 2.0 wallet backend for the MobileCoin network - manage accounts and addresses, build and submit transactions, read balances, and query the ledger and network status. Self-hosted; runs locally
  name: MobileCoin Full-Service Wallet API
  slug: mobilecoin-full-service-wallet-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://mobilecoin.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.sentz.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://mobilecoin.gitbook.io/full-service-api/
- group: docs
  title: ''
  type: APIReference
  url: https://mobilecoin.gitbook.io/full-service-api/api-endpoints/v2
- group: start
  title: ''
  type: GettingStarted
  url: https://mobilecoin.gitbook.io/full-service-api/usage/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mobilecoinofficial
- group: company
  title: ''
  type: Blog
  url: https://www.sentz.com/blog
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/sentzapp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sentz.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sentz.com/legal/privacy-policy
- group: agent
  href: https://artifacts.apis.io/mobilecoin/llms/mobilecoin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mobilecoin-llms.txt
- group: agent
  href: https://artifacts.apis.io/mobilecoin/well-known/mobilecoin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mobilecoin-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mobilecoin/well-known/mobilecoin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mobilecoin-security.txt
- group: build
  href: https://artifacts.apis.io/mobilecoin/packages/mobilecoin-packages.yml
  title: ''
  type: Packages
  url: packages/mobilecoin-packages.yml
- group: build
  href: https://artifacts.apis.io/mobilecoin/packages/mobilecoin-packages.yml
  title: ''
  type: SDKs
  url: packages/mobilecoin-packages.yml
- group: build
  href: https://artifacts.apis.io/mobilecoin/cli/mobilecoin-cli.yml
  title: ''
  type: CLI
  url: cli/mobilecoin-cli.yml
- group: auth
  href: https://artifacts.apis.io/mobilecoin/authentication/mobilecoin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mobilecoin-authentication.yml
- group: design
  href: https://artifacts.apis.io/mobilecoin/conventions/mobilecoin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mobilecoin-conventions.yml
- group: design
  href: https://artifacts.apis.io/mobilecoin/conformance/mobilecoin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mobilecoin-conformance.yml
- group: design
  href: https://artifacts.apis.io/mobilecoin/errors/mobilecoin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mobilecoin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mobilecoin/lifecycle/mobilecoin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mobilecoin-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://mobilecoin.gitbook.io/full-service-api/api-endpoints/v1
- group: operate
  href: https://artifacts.apis.io/mobilecoin/changelog/mobilecoin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mobilecoin-changelog.yml
- group: agent
  href: https://artifacts.apis.io/mobilecoin/mcp/mobilecoin-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mobilecoin-mcp.yml
- group: design
  href: https://artifacts.apis.io/mobilecoin/data-model/mobilecoin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mobilecoin-data-model.yml
- group: start
  href: https://artifacts.apis.io/mobilecoin/sandbox/mobilecoin-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mobilecoin-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/mobilecoin/security/mobilecoin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobilecoin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mobilecoin/security/mobilecoin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mobilecoin-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.sentz.com/developers/bug-bounties
- group: agent
  href: https://artifacts.apis.io/mobilecoin/skills/mobilecoin-create-account-and-receive.md
  title: ''
  type: AgentSkill
  url: skills/mobilecoin-create-account-and-receive.md
- group: agent
  href: https://artifacts.apis.io/mobilecoin/skills/mobilecoin-send-payment.md
  title: ''
  type: AgentSkill
  url: skills/mobilecoin-send-payment.md
created: '2026-07-17'
description: MobileCoin is a privacy-focused, mobile-first cryptocurrency and payments network whose consumer wallet has since been rebranded as Sentz (send, save, receive and earn in stablecoins, including the eUSD stablecoin). For developers and exchanges, MobileCoin publishes the open-source Full-Service Wallet API - a JSON-RPC 2.0 service (default 127.0.0.1:9090) that creates and manages accounts, assigns addresses, builds/submits transactions against the UTXO ledger, reads balances, and queries blocks and network status. It ships first-party Python, Swift (iOS), Android, and Flutter SDKs plus a Python CLI, with documentation on GitBook and open code across the mobilecoinofficial and mobilecoinfoundation GitHub organizations.
image: https://cdn.prod.website-files.com/652eb795295cf0f25eb7ab84/654e61ed4358885cde9b69ac_Opengraph.png
layout: provider
modified: '2026-07-20'
name: Mobilecoin
nav: Providers
network: true
overview: 'Mobilecoin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Payments, Blockchain, and Digital Wallet.


  Mobilecoin''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, CLI, authentication, and 24 more developer resources.'
random_paper: 17
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    base: 32.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.53
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 80.8
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 33.5
  provenance:
    conformance: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mobilecoin/mobilecoin-2026-08-07T183847.png
security:
- kind: authentication
  name: Mobilecoin Authentication
  slug: mobilecoin-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Mobilecoin Domain Security
  slug: mobilecoin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mobilecoin Vulnerability Disclosure
  slug: mobilecoin-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Create an account and receive MobileCoin
  slug: mobilecoin-create-account-and-receive
  url: https://artifacts.apis.io/mobilecoin/skills/mobilecoin-create-account-and-receive.md
- name: Send a MobileCoin payment
  slug: mobilecoin-send-payment
  url: https://artifacts.apis.io/mobilecoin/skills/mobilecoin-send-payment.md
slug: mobilecoin
tags:
- Company
- Cryptocurrency
- Payments
- Blockchain
- Digital Wallet
- Stablecoins
- Privacy
- JSON-RPC
website: https://mobilecoin.com/
---
