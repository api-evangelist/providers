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
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: derived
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
  score: 21.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Dework runs a public GraphQL API (Apollo Server) at api.dework.xyz/graphql that powers the Dework web app, plus a NestJS health endpoint at api.dework.xyz/health. The endpoint is live but undocumented
  name: Dework GraphQL API
  slug: dework-graphql-api
- description: Dework's public REST API is documented on Paragraph's developer docs. The OpenAPI specification is available at https://docs.paragraph.com/openapi.json but is hosted on Paragraph's domain, not Dework'
  name: Dework REST API
  slug: dework-rest-api
- description: Dework API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: Dework API
  slug: dework-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/dework/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dework/rules/dework-rules.yml
  title: ''
  type: Spectral
  url: rules/dework-rules.yml
- group: design
  href: https://artifacts.apis.io/dework/json-ld/dework-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dework-context.jsonld
- group: design
  href: https://artifacts.apis.io/dework/vocabulary/dework-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dework-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dework/data-model/dework-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dework-data-model.yml
- group: build
  href: https://artifacts.apis.io/dework/cli/dework-cli.yml
  title: ''
  type: CLI
  url: cli/dework-cli.yml
- group: design
  href: https://artifacts.apis.io/dework/conventions/dework-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dework-conventions.yml
- group: design
  href: https://artifacts.apis.io/dework/conventions/dework-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dework-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dework/authentication/dework-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dework-authentication.yml
- group: design
  href: https://artifacts.apis.io/dework/conformance/dework-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dework-conformance.yml
- group: other
  href: https://artifacts.apis.io/dework/hosts/dework-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dework-hosts.yml
- group: other
  href: https://artifacts.apis.io/dework/vendors/dework-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dework-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paragraph.com/llms-full.txt
- group: company
  title: ''
  type: Website
  url: https://dework.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://dework.gitbook.io/product-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://dework.gitbook.io/product-docs/guides-for-orgs/getting-started-on-dework
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deworkxyz
- group: start
  title: ''
  type: SignUp
  url: https://app.dework.xyz/auth
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/rPEsPzShd7
- group: company
  title: ''
  type: Blog
  url: https://mirror.xyz/0x761996F7258A19B6aCcF6f22e9Ca8CdAA92D75A6
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/deworkxyz
- group: auth
  href: https://artifacts.apis.io/dework/security/dework-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dework-domain-security.yml
coverage:
  checked: '2026-12-12'
  detail: OpenAPI spec is hosted on docs.paragraph.com and describes Paragraph’s API, not Dework’s, so Dework has no owned machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.paragraph.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Dework is a Web3-native task-management and bounty platform for DAOs and decentralized teams. Organizations create bounties, projects, and task boards; contributors build an on-chain reputation profile, claim or apply to tasks, and get paid in the DAO's own token or stablecoins from supported wallets (Gnosis/Safe, MetaMask, Phantom, WalletConnect). Dework offers token- and Discord-role gating, two-way Discord and GitHub sync, Notion and Coordinape integrations, batch payments, reputation staking, roadmaps, and leaderboards. It aggregates bounties and grants from hundreds of DAOs. The app is backed by an Apollo GraphQL API at api.dework.xyz; product documentation lives on GitBook. Backed by Paradigm.
image: https://app.dework.xyz/logo.png
json_schemas:
- name: GetV1AgentsResponse
  property_count: 7
  slug: dework-get-v1-agents-response
- name: GetV1AgentsStringResponse
  property_count: 7
  slug: dework-get-v1-agents-string-response
- name: GetV1ContentResponse
  property_count: 14
  slug: dework-get-v1-content-response
- name: GetV1MeResponse
  property_count: 21
  slug: dework-get-v1-me-response
- name: GetV1PostsTagStringResponse
  property_count: 2
  slug: dework-get-v1-posts-tag-string-response
- name: PutV1AgentsStringResponse
  property_count: 7
  slug: dework-put-v1-agents-string-response
jsonld:
- class_count: 36
  name: Dework Context
  property_count: 70
  slug: dework-context
layout: provider
modified: '2026-07-18'
name: Dework
nav: Providers
network: true
overview: 'Dework is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crypto Tools, Web3, DAO, and Task Management.


  The Dework catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dework''s developer surface includes CLI, authentication, API reference, documentation, getting-started guide, signup flow, support, and 15 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Dework API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 1
  slug: dework-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 31.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.0
  coverage:
    artifact_dirs: 27
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 59.8
    discoverability: 69.6
    operational_transparency: 4.8
  previous_composite: 31.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dework/dework-2026-07-25T211828.png
security:
- kind: authentication
  name: Dework Authentication
  slug: dework-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dework Domain Security
  slug: dework-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: dework-chat-interaction
  slug: dework-chat-interaction
  url: https://artifacts.apis.io/dework/skills/dework-chat-interaction.md
- name: dework-launch-agent-run
  slug: dework-launch-agent-run
  url: https://artifacts.apis.io/dework/skills/dework-launch-agent-run.md
- name: dework-posts-create-and-retrieve
  slug: dework-posts-create-and-retrieve
  url: https://artifacts.apis.io/dework/skills/dework-posts-create-and-retrieve.md
- name: dework-schedule-approve-string
  slug: dework-schedule-approve-string
  url: https://artifacts.apis.io/dework/skills/dework-schedule-approve-string.md
slug: dework
tags:
- Company
- Crypto Tools
- Web3
- DAO
- Task Management
- Bounties
- Project Management
- Decentralized Work
website: https://dework.xyz
---
