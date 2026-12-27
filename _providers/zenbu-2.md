---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
    mcp_server: platform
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/zenbu-2/security/zenbu-2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenbu-2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryzenbu.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tryzenbu.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://zenbulabs.mintlify.app/introduction
- group: start
  title: ''
  type: Quickstart
  url: https://zenbulabs.mintlify.app/quickstart
- group: build
  title: ''
  type: SourceCode
  url: https://zenbujs.dev
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zenbu-labs
- group: operate
  title: ''
  type: Changelog
  url: https://zenbulabs.mintlify.app/changelog/overview
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/t3jzHHfc6z
- group: agent
  href: https://artifacts.apis.io/zenbu-2/llms/zenbu-2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenbu-2-llms.txt
- group: build
  href: https://artifacts.apis.io/zenbu-2/packages/zenbu-2-packages.yml
  title: ''
  type: Packages
  url: packages/zenbu-2-packages.yml
- group: build
  href: https://artifacts.apis.io/zenbu-2/packages/zenbu-2-packages.yml
  title: ''
  type: SDKs
  url: packages/zenbu-2-packages.yml
- group: build
  href: https://artifacts.apis.io/zenbu-2/cli/zenbu-2-cli.yml
  title: ''
  type: CLI
  url: cli/zenbu-2-cli.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenbu-labs/terminal-browser
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenbu-labs/codex-acp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenbu-labs/testingterm
created: '2026-07-17'
description: Zenbu is a Y Combinator (Spring 2026) developer-tools startup building a fully hackable desktop interface for managing AI coding agents. The macOS app is a customizable client for the "Pi" coding agent, letting developers run multiple agents in parallel across Git worktrees, review changes, and extend the app at runtime through plugins. Zenbu is built on Zenbu.js, the company's open-source TypeScript framework for building extensible ("hackable") applications, which handles plugin loading, cross-process state sync, RPC, and hot reloading. The framework and its scaffolding tooling are published to npm under the zenbu-labs organization. Zenbu does not currently expose a hosted HTTP/REST developer API; its developer surface is the client-side Zenbu.js framework, its plugin model, and its command-line scaffolders. Founded by Rob Pruzan (ex-Vercel Next.js core, co-author of React Scan).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zenbu-2.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.mintlify.app over HTTP; 3 tools listed.
  name: Zenbu 2 MCP Server
  slug: zenbu-2
modified: '2026-07-21'
name: Zenbu 2
nav: Providers
network: true
overview: 'Zenbu 2 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, AI Coding Agents, Framework, and SDK.


  Zenbu 2''s developer surface includes documentation, quickstart, changelog, support, CLI, and 11 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 16.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.1
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 14.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zenbu-2/zenbu-2-2026-09-02T171607.png
security:
- kind: domain-security
  name: Zenbu 2 Domain Security
  slug: zenbu-2-domain-security
  summary_line: TLSv1.3
slug: zenbu-2
tags:
- Company
- Developer Tools
- AI Coding Agents
- Framework
- SDK
- Open Source
- Desktop Application
- Y Combinator
website: https://tryzenbu.dev/
---
