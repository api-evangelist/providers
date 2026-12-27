---
access_model:
  confidence: low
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
    event_surface_described: verified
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
  score: 23.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Code payments gRPC/Protobuf API — account, currency, messaging, and transaction (intent/swap) services that power the Code wallet and SDK.
  name: Code Protobuf API
  slug: code-protobuf-api
artifact_total: 5
asyncapis:
- description: ''
  name: Code Webhooks
  slug: code-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://getcode.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://code-payments.github.io/code-sdk/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://code-payments.github.io/code-sdk/docs/guide/introduction.html
- group: docs
  title: ''
  type: APIReference
  url: https://code-payments.github.io/code-sdk/docs/reference/app.html
- group: start
  title: ''
  type: GettingStarted
  url: https://code-payments.github.io/code-sdk/docs/guide/quick-start.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/code-payments
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/T8Tpj8DBFp
- group: build
  href: https://artifacts.apis.io/code/packages/code-packages.yml
  title: ''
  type: Packages
  url: packages/code-packages.yml
- group: build
  href: https://artifacts.apis.io/code/packages/code-packages.yml
  title: ''
  type: SDKs
  url: packages/code-packages.yml
- group: design
  href: https://artifacts.apis.io/code/components/code-components.yml
  title: ''
  type: Components
  url: components/code-components.yml
- group: auth
  href: https://artifacts.apis.io/code/authentication/code-authentication.yml
  title: ''
  type: Authentication
  url: authentication/code-authentication.yml
- group: design
  href: https://artifacts.apis.io/code/conventions/code-conventions.yml
  title: ''
  type: Conventions
  url: conventions/code-conventions.yml
- group: design
  href: https://artifacts.apis.io/code/conventions/code-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/code-conventions.yml
- group: design
  href: https://artifacts.apis.io/code/asyncapi/code-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/code-webhooks.yml
- group: design
  href: https://artifacts.apis.io/code/errors/code-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/code-problem-types.yml
- group: design
  href: https://artifacts.apis.io/code/conformance/code-conformance.yml
  title: ''
  type: Conformance
  url: conformance/code-conformance.yml
- group: design
  href: https://artifacts.apis.io/code/data-model/code-data-model.yml
  title: ''
  type: DataModel
  url: data-model/code-data-model.yml
- group: design
  href: https://artifacts.apis.io/code/lifecycle/code-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/code-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/code/changelog/code-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/code-changelog.yml
- group: agent
  href: https://artifacts.apis.io/code/mcp/code-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/code-mcp.yml
- group: agent
  href: https://artifacts.apis.io/code/llms/code-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/code-llms.txt
- group: agent
  href: https://artifacts.apis.io/code/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/code/security/code-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/code-domain-security.yml
created: '2026-07-17'
description: 'Code is an open, self-custodial payments protocol and mobile wallet built on the Solana blockchain. Its SDK lets any web developer embed a "Pay with Code" button and accept permissionless micropayments — as little as 5 cents per transaction plus a flat 1-cent blockchain fee — with no sign-up required and just a few lines of code. The API is defined as gRPC/Protobuf services (code-protobuf-api): clients sign transaction intents with a self-custodial Ed25519 keypair, payments are created as idempotent payment intents, and completion is confirmed server-side or via JWT-signed webhooks. The entire stack — SDKs (JavaScript, Go, Python, PHP), the Code VM, and the on-chain Solana programs — is open source under the code-payments GitHub org. Code was seeded by Union Square Ventures.'
image: https://avatars.githubusercontent.com/u/151064663?v=4
layout: provider
modified: '2026-07-18'
name: Code
nav: Providers
network: true
overview: 'Code is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Micropayments, Wallets, and Solana.


  The Code catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Code''s developer surface includes documentation, API reference, getting-started guide, support, authentication, changelog, and 17 more developer resources.'
random_paper: 11
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    base: 33.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.39
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 32.4
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/code/code-2026-07-25T205901.png
security:
- kind: authentication
  name: Code Authentication
  slug: code-authentication
  summary_line: self-custodial-keypair/jwt · 2 schemes
- kind: domain-security
  name: Code Domain Security
  slug: code-domain-security
  summary_line: DMARC
skill_count: 1
skills:
- name: Request and verify a Code payment
  slug: code-request-and-verify-payment
  url: https://artifacts.apis.io/code/skills/code-request-and-verify-payment.md
slug: code
tags:
- Company
- Payments
- Micropayments
- Wallets
- Solana
- Blockchain
- Cryptocurrency
- gRPC
- Self-Custodial
website: https://getcode.com
---
