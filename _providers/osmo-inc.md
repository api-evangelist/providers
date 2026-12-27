---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol endpoint for Osmo Studio, advertised by the OAuth protected-resource document on studio.osmo.inc. Clients authenticate against the Osmo authorization server with OAuth 2.
  name: Osmo Studio MCP Server
  slug: osmo-studio-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/osmo-inc/plans/osmo-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/osmo-inc-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/osmo-inc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/osmo-inc/cli/osmo-inc-cli.yml
  title: ''
  type: CLI
  url: cli/osmo-inc-cli.yml
- group: operate
  href: https://artifacts.apis.io/osmo-inc/changelog/osmo-inc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/osmo-inc-changelog.yml
- group: auth
  href: https://artifacts.apis.io/osmo-inc/authentication/osmo-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/osmo-inc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/osmo-inc/scopes/osmo-inc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/osmo-inc-scopes.yml
- group: agent
  href: https://artifacts.apis.io/osmo-inc/llms/osmo-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/osmo-inc-llms.txt
- group: agent
  href: https://artifacts.apis.io/osmo-inc/well-known/osmo-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/osmo-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/osmo-inc/hosts/osmo-inc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/osmo-inc-hosts.yml
- group: build
  href: https://artifacts.apis.io/osmo-inc/integrations/osmo-inc-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/osmo-inc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/osmo-inc/vendors/osmo-inc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/osmo-inc-vendors.yml
- group: build
  href: https://artifacts.apis.io/osmo-inc/packages/osmo-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/osmo-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/osmo-inc/packages/osmo-inc-packages.yml
  title: ''
  type: Packages
  url: packages/osmo-inc-packages.yml
- group: auth
  href: https://artifacts.apis.io/osmo-inc/security/osmo-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osmo-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osmo.inc/
- group: docs
  title: ''
  type: Documentation
  url: https://osmo.inc/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://osmo.inc/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://osmo.inc/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://osmo.inc/legal/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/osmo-media
- group: other
  title: ''
  type: Leadership
  url: https://osmo.inc/team/will-hoppin
- group: start
  title: ''
  type: Login
  url: https://studio.osmo.inc/
- group: operate
  title: ''
  type: Contact
  url: https://osmo.inc/contact
- group: company
  title: ''
  type: Twitter
  url: https://x.com/osmo_studio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/osmo-inc
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://osmo.inc/legal/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://studio.osmo.inc/mcp
  - status: 200
    url: https://osmo.inc/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: 'Osmo (Osmo Technologies Inc.) is a San Francisco storytelling studio that makes launch videos, product demos and brand films for tech companies, and the maker of Osmo Studio, an AI-native motion graphics editor that builds animations as editable code. Its developer surface is agent-first: the Osmo CLI (@osmo.inc/cli) and an Agent Skill let coding agents such as Claude Code, Codex and Cursor write scenes as TSX, run AI video and image models, share review links and render MP4; Osmo Studio exposes an OAuth-protected remote MCP endpoint; and Osmo publishes an open-source Film Set MCP server for cameras and lights plus the free Osmo DIT card-offload tool.'
image: https://osmo.inc/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at studio.osmo.inc requiring OAuth; 19 tools listed.
  name: Osmo MCP Server
  slug: osmo-inc-mcp-yml
modified: '2026-12-23'
name: Osmo
nav: Providers
network: true
overview: 'Osmo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Motion Graphics, Artificial Intelligence, Command Line Interface, and MCP.


  Osmo''s developer surface includes CLI, changelog, authentication, documentation, pricing, and 21 more developer resources.'
plans:
- name: Osmo Plans Pricing
  plan_count: 4
  slug: osmo-inc-plans-pricing
random_paper: 5
scopes:
- name: Osmo Scopes
  scope_count: 7
  slug: osmo-inc-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.66
      facet: regulatory
      mean: 15.1
      score: 26.2
      weight: 0.15
    base: 31.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.99
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 76.7
    operational_transparency: 19.0
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Osmo Authentication
  slug: osmo-inc-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Osmo Domain Security
  slug: osmo-inc-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: osmo
  slug: osmo-inc-osmo
  url: https://artifacts.apis.io/osmo-inc/skills/osmo-inc-osmo.md
slug: osmo-inc
tags:
- Video
- Motion Graphics
- Artificial Intelligence
- Command Line Interface
- MCP
- Agent Skills
- Video Production
- Creative Tools
website: https://osmo.inc/
---
