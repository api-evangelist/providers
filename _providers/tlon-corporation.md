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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: documented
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
  score: 4.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Urbit ship HTTP API (Eyre channels) that powers Tlon Messenger. Clients authenticate to a ship with its +code access code, then poke and subscribe over a channel to send/read messages, manage grou
  name: Urbit HTTP API (Tlon)
  slug: urbit-http-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/tlon-corporation/security/tlon-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tlon-corporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tlon.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.urbit.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.urbit.org
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/tloncorp/api-beta
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.urbit.org/get-on-urbit
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tloncorp
- group: company
  title: ''
  type: Blog
  url: https://tlon.io/posts
- group: operate
  title: ''
  type: ChangeLog
  url: https://tlon.io/changelog
- group: operate
  href: https://artifacts.apis.io/tlon-corporation/changelog/tlon-corporation-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tlon-corporation-changelog.yml
- group: operate
  title: ''
  type: Support
  url: https://tlon.io/posts/faq
- group: start
  title: ''
  type: SignUp
  url: https://tlon.network/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tlon.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tlon.io/privacy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/tloncorporation
- group: build
  href: https://artifacts.apis.io/tlon-corporation/packages/tlon-corporation-packages.yml
  title: ''
  type: Packages
  url: packages/tlon-corporation-packages.yml
- group: build
  href: https://artifacts.apis.io/tlon-corporation/packages/tlon-corporation-packages.yml
  title: ''
  type: SDKs
  url: packages/tlon-corporation-packages.yml
- group: agent
  href: https://artifacts.apis.io/tlon-corporation/mcp/tlon-corporation-mcp.yml
  title: Tlon MCP Server
  type: MCPServer
  url: mcp/tlon-corporation-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tlon-corporation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tlon-corporation/llms/tlon-corporation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tlon-corporation-llms.txt
- group: design
  href: https://artifacts.apis.io/tlon-corporation/conventions/tlon-corporation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tlon-corporation-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/tlon-corporation/terms/tlon-corporation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tlon-corporation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tlon-corporation/privacy/tlon-corporation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tlon-corporation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tlon-corporation/eligibility/tlon-corporation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tlon-corporation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tlon-corporation/ai-preferences/tlon-corporation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tlon-corporation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tlon-corporation/data-license/tlon-corporation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tlon-corporation-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tloncorp/mcp
created: '2026-07-17'
description: Tlon Corporation builds Tlon Messenger, a self-owned, self-hosted social messaging app that runs on the user's own Urbit ship, and Tlon Hosting, which runs managed ships under tlon.network. Every account ships with Tlonbot, an OpenClaw-powered AI agent. Developers integrate through the Urbit ship HTTP API (Eyre channels) using the @tloncorp/api and @urbit/http-api TypeScript clients, and through the first-party Tlon MCP Server that exposes messaging, groups, channels, and profile tools to agents. Backed by a16z.
image: https://tlon.io/apple-touch-icon.png
layout: provider
mcp_servers:
- description: First-party open-source MCP server (tloncorp/tlon-mcp-server) exposing ~30 tools for Tlon Messenger over a running Urbit ship; stdio or http transport.
  name: Tlon MCP Server
  slug: tlon-mcp
modified: '2026-07-21'
name: Tlon
nav: Providers
network: true
overview: 'Tlon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Messaging, Social, Urbit, and Self-Hosting.


  Tlon''s developer surface includes documentation, API reference, getting-started guide, engineering blog, changelog, support, signup flow, and 20 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 26.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 52.9
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 25.9
  provenance:
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tlon-corporation/tlon-corporation-2026-09-02T163831.png
security:
- kind: domain-security
  name: Tlon Domain Security
  slug: tlon-corporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Message and manage groups on Tlon Messenger
  slug: tlon-corporation-messaging
  url: https://artifacts.apis.io/tlon-corporation/skills/tlon-corporation-messaging.md
slug: tlon-corporation
tags:
- Company
- Messaging
- Social
- Urbit
- Self-Hosting
- Decentralization
- Agents
- MCP
- Chat
- Hosting
website: https://tlon.io
---
