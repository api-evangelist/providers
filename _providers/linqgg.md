---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: gRPC / Protocol Buffers API for integrating a game with LinQ Wallet services. Covers geo restriction checks by IP and coordinates, anonymous and wallet-linked user authentication, account balances, de
  name: LinQ Wallet Public API
  slug: linq-wallet-public-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.linq.gg/
- group: agent
  href: https://artifacts.apis.io/linqgg/mcp/linqgg-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/linqgg-mcp.yml
- group: auth
  href: https://artifacts.apis.io/linqgg/security/linqgg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linqgg-domain-security.yml
- group: other
  href: https://artifacts.apis.io/linqgg/grpc/linqgg-services.yml
  title: ''
  type: Protobuf
  url: grpc/linqgg-services.yml
- group: build
  href: https://artifacts.apis.io/linqgg/packages/linqgg-packages.yml
  title: ''
  type: Packages
  url: packages/linqgg-packages.yml
- group: build
  href: https://artifacts.apis.io/linqgg/packages/linqgg-packages.yml
  title: ''
  type: SDKs
  url: packages/linqgg-packages.yml
- group: auth
  href: https://artifacts.apis.io/linqgg/authentication/linqgg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linqgg-authentication.yml
- group: design
  href: https://artifacts.apis.io/linqgg/conventions/linqgg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linqgg-conventions.yml
- group: design
  href: https://artifacts.apis.io/linqgg/conventions/linqgg-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/linqgg-conventions.yml
- group: design
  href: https://artifacts.apis.io/linqgg/errors/linqgg-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/linqgg-error-codes.yml
- group: design
  href: https://artifacts.apis.io/linqgg/lifecycle/linqgg-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linqgg-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/linqgg/lifecycle/linqgg-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/linqgg-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/linqgg/conformance/linqgg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linqgg-conformance.yml
- group: auth
  href: https://artifacts.apis.io/linqgg/conformance/linqgg-conformance.yml
  title: ''
  type: Compliance
  url: conformance/linqgg-conformance.yml
- group: start
  href: https://artifacts.apis.io/linqgg/sandbox/linqgg-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/linqgg-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/linqgg/changelog/linqgg-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linqgg-changelog.yml
- group: design
  href: https://artifacts.apis.io/linqgg/components/linqgg-components.yml
  title: ''
  type: Components
  url: components/linqgg-components.yml
- group: design
  href: https://artifacts.apis.io/linqgg/data-model/linqgg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linqgg-data-model.yml
- group: agent
  href: https://artifacts.apis.io/linqgg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/linqgg/llms/linqgg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linqgg-llms.txt
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/linqgg/unity-sdk/blob/main/VISION.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.linq.gg/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.linq.gg/
- group: docs
  title: ''
  type: APIReference
  url: https://buf.build/linq/linq
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.linq.gg/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.linq.gg/contact
- group: company
  title: ''
  type: Blog
  url: https://linq.gg/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/linqgg
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linq.gg/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linq.gg/privacy-policy
- group: other
  href: https://artifacts.apis.io/linqgg/privacy/linqgg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linqgg-privacy-policy.yml
created: '2026-07-17'
description: LinQ is the wallet, payments and loyalty platform operated by Galactica Games, Inc. (dba Toffee) for game developers building loyalty programs, real-money gaming (RMG) and branded debit-card experiences. Games integrate a LinQ Wallet account for each player, then deposit, withdraw, transfer and reconcile funds against internal game currencies. The LinQ Wallet Public API is a gRPC / Protocol Buffers surface published on the Buf Schema Registry as buf.build/linq/linq, organised into Geo (IP and coordinate restriction checks), Auth (anonymous game sign-in and wallet-linked user sign-in), Money (accounts, balances, replenishment orders, transfers, Brazil Pix, operations history) and Sandbox (integration-test helpers) modules. Client libraries are generated from the registry for TypeScript, JavaScript and other targets, and a first-party Unity SDK handles PCI-compliant native card and Apple Pay checkout on device.
image: https://framerusercontent.com/images/IDaPLV2CTzzUnLl1BCRzzHVprF4.png
layout: provider
modified: '2026-07-19'
name: Linq.gg
nav: Providers
network: true
overview: 'Linq.gg is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Payments, Wallets, and Loyalty.


  Linq.gg''s developer surface includes authentication, sandbox, changelog, documentation, API reference, getting-started guide, support, and 24 more developer resources.'
random_paper: 2
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 19.5
      score: 33.2
      weight: 0.15
    base: 38.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.72
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 40.7
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linqgg/linqgg-2026-07-25T225259.png
security:
- kind: authentication
  name: Linq.gg Authentication
  slug: linqgg-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Linq.gg Domain Security
  slug: linqgg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: linqgg-onboard-player
  slug: linqgg-onboard-player
  url: https://artifacts.apis.io/linqgg/skills/linqgg-onboard-player.md
- name: linqgg-run-tournament-economy
  slug: linqgg-run-tournament-economy
  url: https://artifacts.apis.io/linqgg/skills/linqgg-run-tournament-economy.md
- name: linqgg-top-up-balance
  slug: linqgg-top-up-balance
  url: https://artifacts.apis.io/linqgg/skills/linqgg-top-up-balance.md
slug: linqgg
tags:
- Company
- Gaming
- Payments
- Wallets
- Loyalty
- Fintech
- Real Money Gaming
- gRPC
- Geolocation
- Authentication
website: https://www.linq.gg/
---
