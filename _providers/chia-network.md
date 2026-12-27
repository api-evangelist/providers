---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local JSON-over-HTTPS RPC surface exposed by the chia-blockchain reference node. Each service (full_node, wallet, farmer, harvester, datalayer, crawler, timelord, solver) listens on its own port and i
  name: Chia RPC API
  slug: chia-rpc-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.chia.net/feed/
- group: start
  href: https://artifacts.apis.io/chia-network/sandbox/chia-network-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chia-network-sandbox.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Chia-Network/chia-blockchain/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Chia-Network/chia-blockchain/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Chia-Network/chia-blockchain/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Chia-Network/chia-blockchain/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Chia-Network/chia-blockchain/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/Chia-Network/chia-blockchain/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://chia.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.chia.net/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chia.net/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chia.net/rpc/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chia.net/chia-blockchain/introduction/
- group: company
  title: ''
  type: Blog
  url: https://www.chia.net/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Chia-Network
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Chia-Network/chia-blockchain
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chia.net/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chia.net/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chia.net/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Chia-Network/chia-blockchain/blob/main/CHANGELOG.md
- group: build
  href: https://artifacts.apis.io/chia-network/packages/chia-network-packages.yml
  title: ''
  type: Packages
  url: packages/chia-network-packages.yml
- group: build
  href: https://artifacts.apis.io/chia-network/packages/chia-network-packages.yml
  title: ''
  type: SDKs
  url: packages/chia-network-packages.yml
- group: build
  href: https://artifacts.apis.io/chia-network/cli/chia-network-cli.yml
  title: ''
  type: CLI
  url: cli/chia-network-cli.yml
- group: auth
  href: https://artifacts.apis.io/chia-network/authentication/chia-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chia-network-authentication.yml
- group: design
  href: https://artifacts.apis.io/chia-network/conventions/chia-network-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chia-network-conventions.yml
- group: design
  href: https://artifacts.apis.io/chia-network/lifecycle/chia-network-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chia-network-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chia-network/conformance/chia-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chia-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chia-network/well-known/chia-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chia-network-well-known.yml
- group: auth
  href: https://artifacts.apis.io/chia-network/security/chia-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chia-network-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/chia-network/llms/chia-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chia-network-llms.txt
- group: commercial
  href: https://artifacts.apis.io/chia-network/terms/chia-network-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chia-network-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/chia-network/data-license/chia-network-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chia-network-data-license.yml
- group: other
  href: https://artifacts.apis.io/chia-network/privacy/chia-network-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chia-network-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chia-network/eligibility/chia-network-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chia-network-eligibility.yml
created: '2026-07-17'
description: Chia Network is the company behind an open-source, decentralized blockchain that uses a Proof of Space and Time consensus model, letting participants "farm" with unused disk space instead of energy-intensive mining. Its reference implementation, chia-blockchain, runs a full node, farmer, harvester, timelord, and wallet, and exposes a set of local, TLS-certificate-secured JSON RPC services (full node, wallet, farmer, harvester, DataLayer, crawler, timelord, solver, and a WebSocket daemon) alongside the `chia` command-line interface and the Chialisp smart-contract language. Chia also builds tooling for tokenized carbon and climate applications (Climate Action Data Trust). The developer surface centers on the RPC APIs, official Python and Rust packages, and an extensive GitHub organization rather than a public hosted API.
image: https://www.chia.net/wp-content/uploads/2022/09/chia-logo.svg
layout: provider
modified: '2026-10-06'
name: Chia Network
nav: Providers
network: true
overview: 'Chia Network is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Blockchain, Cryptocurrency, and Decentralized.


  Chia Network''s developer surface includes sandbox, documentation, API reference, getting-started guide, engineering blog, changelog, CLI, and 27 more developer resources.'
random_paper: 28
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: base
      contribution: 6.54
      facet: open_source
      score: 98.8
      weight: 0.1
    base: 33.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.8
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 74.4
    discoverability: 64.3
    operational_transparency: 42.9
  open_source:
    applies: true
    score: 98.8
  previous_composite: 41.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chia-network/chia-network-2026-07-25T205208.png
security:
- kind: authentication
  name: Chia Network Authentication
  slug: chia-network-authentication
  summary_line: mutualTLS · 1 scheme
- kind: domain-security
  name: Chia Network Domain Security
  slug: chia-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chia-network
tags:
- Company
- Frontier Tech
- Blockchain
- Cryptocurrency
- Decentralized
- Web3
- Developer Tools
- Open Source
website: https://chia.net/
---
