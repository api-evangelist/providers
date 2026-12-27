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
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Towns Protocol is an open, decentralized messaging protocol built on Base. Builders integrate via first-party TypeScript SDKs, a React SDK of hooks, and a bot/app framework. Under the hood the network
  name: Towns Protocol
  slug: towns-protocol
artifact_total: 6
asyncapis:
- description: ''
  name: Here Not There Labs Bot Events
  slug: here-not-there-labs-bot-events
common:
- group: auth
  href: https://artifacts.apis.io/here-not-there-labs/security/here-not-there-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/here-not-there-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.towns.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.towns.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://docs.towns.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.towns.com/build/react-sdk/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.towns.com/build/bots/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/towns-protocol
- group: start
  title: ''
  type: SignUp
  url: https://app.towns.com/developer
- group: agent
  href: https://artifacts.apis.io/here-not-there-labs/llms/here-not-there-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/here-not-there-labs-llms.txt
- group: build
  href: https://artifacts.apis.io/here-not-there-labs/packages/here-not-there-labs-packages.yml
  title: ''
  type: Packages
  url: packages/here-not-there-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/here-not-there-labs/packages/here-not-there-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/here-not-there-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/here-not-there-labs/cli/here-not-there-labs-cli.yml
  title: ''
  type: CLI
  url: cli/here-not-there-labs-cli.yml
- group: other
  href: https://artifacts.apis.io/here-not-there-labs/grpc/here-not-there-labs-protocol.proto
  title: ''
  type: Protobuf
  url: grpc/here-not-there-labs-protocol.proto
- group: design
  href: https://artifacts.apis.io/here-not-there-labs/asyncapi/here-not-there-labs-bot-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/here-not-there-labs-bot-events.yml
- group: design
  href: https://artifacts.apis.io/here-not-there-labs/conventions/here-not-there-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/here-not-there-labs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/here-not-there-labs/authentication/here-not-there-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/here-not-there-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/here-not-there-labs/conformance/here-not-there-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/here-not-there-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/here-not-there-labs/conformance/here-not-there-labs-conformance.yml
  title: ''
  type: Compliance
  url: conformance/here-not-there-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/here-not-there-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Here Not There Labs (Here Not There, Inc., operating as hntlabs.com) is the a16z-backed company behind Towns Protocol, an open, decentralized messaging protocol built on Base (an Ethereum L2) that powers ownable, programmable group chat spaces, memberships, direct messages, and decentralized finance. The protocol is delivered to builders as a set of first-party TypeScript packages under the @towns-protocol npm scope (client SDK, React SDK, bot framework, encryption, and generated protobuf bindings), a Connect/gRPC Stream RPC surface defined in public .proto files, a bot/app framework with a webhook-driven event model, and end-to-end message encryption. Spaces, memberships, roles, and entitlements are enforced by on-chain smart contracts, and a network of Stream Nodes run by node operators carries encrypted message streams. This profile was surfaced as an a16z portfolio lead and enriched from the company's public developer surface (docs.towns.com, app.towns.com, the towns-protocol
  GitHub organization, and npm).
image: https://towns.com/ogtowns.jpg
layout: provider
modified: '2026-07-19'
name: Here Not There Labs
nav: Providers
network: true
overview: 'Here Not There Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Messaging, Decentralized, Web3, and Blockchain.


  The Here Not There Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Here Not There Labs'' developer surface includes documentation, API reference, getting-started guide, signup flow, CLI, authentication, and 13 more developer resources.'
random_paper: 6
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 31.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.24
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 32.2
  provenance:
    conformance: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/here-not-there-labs/here-not-there-labs-2026-07-25T221025.png
security:
- kind: authentication
  name: Here Not There Labs Authentication
  slug: here-not-there-labs-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Here Not There Labs Domain Security
  slug: here-not-there-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: build-towns-bot
  slug: here-not-there-labs-build-towns-bot
  url: https://artifacts.apis.io/here-not-there-labs/skills/here-not-there-labs-build-towns-bot.md
- name: create-space-and-send-message
  slug: here-not-there-labs-create-space-and-send-message
  url: https://artifacts.apis.io/here-not-there-labs/skills/here-not-there-labs-create-space-and-send-message.md
slug: here-not-there-labs
tags:
- Company
- Messaging
- Decentralized
- Web3
- Blockchain
- Protocol
- Chat
- Bots
- Encryption
- SDK
website: https://www.towns.com
---
