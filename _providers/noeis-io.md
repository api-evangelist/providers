---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server for a person''s Noeis workspace. Agents search the person''s notes, reading, highlights and wiki (brief, recall, read), save articles and highlights, write notebook '
  name: Noeis MCP Server
  slug: noeis-mcp-server
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/noeis-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/noeis-io/cli/noeis-io-cli.yml
  title: ''
  type: CLI
  url: cli/noeis-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/noeis-io/changelog/noeis-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/noeis-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/noeis-io/conventions/noeis-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/noeis-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/noeis-io/conventions/noeis-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/noeis-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/noeis-io/authentication/noeis-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noeis-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/noeis-io/scopes/noeis-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/noeis-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/noeis-io/lifecycle/noeis-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/noeis-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/noeis-io/conformance/noeis-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noeis-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/noeis-io/llms/noeis-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noeis-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/noeis-io/mcp/noeis-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/noeis-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/noeis-io/well-known/noeis-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noeis-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/noeis-io/hosts/noeis-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/noeis-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/noeis-io/integrations/noeis-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/noeis-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/noeis-io/vendors/noeis-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/noeis-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/noeis-io/packages/noeis-io-packages.yml
  title: ''
  type: SDKs
  url: packages/noeis-io-packages.yml
- group: build
  href: https://artifacts.apis.io/noeis-io/packages/noeis-io-packages.yml
  title: ''
  type: Packages
  url: packages/noeis-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.noeis.io/
- group: auth
  href: https://artifacts.apis.io/noeis-io/security/noeis-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noeis-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.noeis.io/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://www.noeis.io/skill.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.noeis.io/changelog
- group: operate
  title: ''
  type: Support
  url: https://www.noeis.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.noeis.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.noeis.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.noeis.io/register
- group: operate
  title: ''
  type: Forum
  url: https://www.noeis.io/forum
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/atsokolas/note-taker-3
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.noeis.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.noeis.io/mcp
  - status: 200
    url: https://noeis.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'Noeis is a reading and knowledge workspace that imports Kindle highlights, Readwise exports, books and saved links, connects each new passage to what a person already knows, and grows a personal wiki in which every claim cites its source. It is built as one workspace a person shares with their AI agents: Claude, ChatGPT, Codex, Cursor and other MCP clients connect through a remote Streamable HTTP MCP server (OAuth 2.1 with dynamic client registration and per-connection human approval) or a local stdio server installed with the @noeis/noeis-cli package, and read the same library, save articles and highlights, write notes in ''pencil'' until the person inks them, take handed-off work and keep dated editions of findings. Noeis is developed independently by Athan Tsokolas.'
image: https://www.noeis.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.noeis.io requiring OAuth; 107 tools listed.
  name: Noeis MCP Server
  slug: io-github-atsokolas-noeis
modified: '2026-12-25'
name: Noeis
nav: Providers
network: true
overview: 'Noeis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Knowledge Management, Note Taking, Reading, and Personal Wiki.


  Noeis'' developer surface includes CLI, changelog, authentication, documentation, getting-started guide, support, signup flow, and 22 more developer resources.'
plans:
- name: Noeis Plans Pricing
  plan_count: 0
  slug: noeis-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Noeis Rate Limits
  slug: noeis-io-rate-limits
scopes:
- name: Noeis Scopes
  scope_count: 3
  slug: noeis-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 29.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.45
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Noeis Authentication
  slug: noeis-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Noeis Domain Security
  slug: noeis-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 7
skills:
- name: ask
  slug: noeis-io-ask
  url: https://artifacts.apis.io/noeis-io/skills/noeis-io-ask.md
- name: brief
  slug: noeis-io-brief
  url: https://artifacts.apis.io/noeis-io/skills/noeis-io-brief.md
- name: hand-off
  slug: noeis-io-hand-off
  url: https://artifacts.apis.io/noeis-io/skills/noeis-io-hand-off.md
- name: keep
  slug: noeis-io-keep
  url: https://artifacts.apis.io/noeis-io/skills/noeis-io-keep.md
- name: maintain-wiki
  slug: noeis-io-maintain-wiki
  url: https://artifacts.apis.io/noeis-io/skills/noeis-io-maintain-wiki.md
- name: note
  slug: noeis-io-note
  url: https://artifacts.apis.io/noeis-io/skills/noeis-io-note.md
- name: read-and-compare
  slug: noeis-io-read-and-compare
  url: https://artifacts.apis.io/noeis-io/skills/noeis-io-read-and-compare.md
slug: noeis-io
tags:
- Company
- Knowledge Management
- Note Taking
- Reading
- Personal Wiki
- MCP
- AI Agents
- Second Brain
website: https://www.noeis.io/
---
