---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_card: flavored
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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP, OAuth 2.1 with dynamic client registration) that the DHNT site advertises for AI assistants. Its published server card lists the tools list_pages, read_page, cite, '
  name: DHNT Cloudbox MCP Server
  slug: cloudbox-mcp
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/dhnt-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/dhnt-io/cli/dhnt-io-cli.yml
  title: ''
  type: CLI
  url: cli/dhnt-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/dhnt-io/changelog/dhnt-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dhnt-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/dhnt-io/conventions/dhnt-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dhnt-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://ai.dhnt.io/AGENTS.md
- group: auth
  href: https://artifacts.apis.io/dhnt-io/authentication/dhnt-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dhnt-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dhnt-io/scopes/dhnt-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dhnt-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/dhnt-io/lifecycle/dhnt-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dhnt-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dhnt-io/conformance/dhnt-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dhnt-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dhnt-io/llms/dhnt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dhnt-io-llms.txt
- group: other
  href: https://artifacts.apis.io/dhnt-io/a2a/dhnt-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dhnt-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/dhnt-io/mcp/dhnt-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dhnt-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dhnt-io/well-known/dhnt-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dhnt-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/dhnt-io/hosts/dhnt-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dhnt-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/dhnt-io/integrations/dhnt-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dhnt-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dhnt-io/vendors/dhnt-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dhnt-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/dhnt-io/packages/dhnt-io-packages.yml
  title: ''
  type: SDKs
  url: packages/dhnt-io-packages.yml
- group: build
  href: https://artifacts.apis.io/dhnt-io/packages/dhnt-io-packages.yml
  title: ''
  type: Packages
  url: packages/dhnt-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/dhnt-io/security/dhnt-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dhnt-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dhnt-io/security/dhnt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dhnt-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dhnt.io/
- group: company
  title: ''
  type: About
  url: https://ai.dhnt.io/about
- group: docs
  title: ''
  type: Documentation
  url: https://ai.dhnt.io/kb
- group: start
  title: ''
  type: GettingStarted
  url: https://ai.dhnt.io/kb/start-here
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dhnt
- group: start
  title: ''
  type: Login
  url: https://ai.dhnt.io/cloud/login/google
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ai.dhnt.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai.dhnt.io/privacy
created: '2026-12-24'
description: DHNT Inc. is a Delaware corporation founded in 2026 by Qiang Li that builds dhnt, a self-hostable, agent-operable mesh for the computers you already own, and bashy, an agent platform that reaches services the same way on macOS, Windows and Linux. Its outpost/satellite hosts keep files and secrets on your own machines, and a remote MCP server at ai.dhnt.io/mcp (Streamable HTTP, OAuth 2.1 with dynamic client registration) connects AI assistants such as Claude, ChatGPT, Gemini, Cursor and Goose to it.
image: https://ai.dhnt.io/cloudbox/brand/dhnt-mark.svg
layout: provider
mcp_servers:
- description: Official remote MCP server ("dhnt-site", server card version 0.2.0) operated by DHNT Inc. at https://ai.dhnt.io/mcp over Streamable HTTP, protected by OAuth 2.1 with dynamic client registration. The c
  name: DHNT Cloudbox MCP Server
  slug: dhnt-site
modified: '2026-12-24'
name: DHNT Inc.
nav: Providers
network: true
overview: 'DHNT Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, MCP, Self-Hosting, and Developer Tools.


  DHNT Inc.''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, and 23 more developer resources.'
plans:
- name: DHNT Inc. Plans Pricing
  plan_count: 0
  slug: dhnt-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: DHNT Inc. Rate Limits
  slug: dhnt-io-rate-limits
scopes:
- name: DHNT Inc. Scopes
  scope_count: 3
  slug: dhnt-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    base: 31.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.7
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DHNT Inc. Authentication
  slug: dhnt-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DHNT Inc. Domain Security
  slug: dhnt-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: DHNT Inc. Vulnerability Disclosure
  slug: dhnt-io-vulnerability-disclosure
  summary_line: security.txt
skill_count: 2
skills:
- name: bashy-shapeware
  slug: dhnt-io-bashy-shapeware
  url: https://artifacts.apis.io/dhnt-io/skills/dhnt-io-bashy-shapeware.md
- name: dhnt-site
  slug: dhnt-io-dhnt-site
  url: https://artifacts.apis.io/dhnt-io/skills/dhnt-io-dhnt-site.md
slug: dhnt-io
tags:
- Company
- AI Agents
- MCP
- Self-Hosting
- Developer Tools
- Mesh Networking
- Agent Skills
website: https://dhnt.io/
---
