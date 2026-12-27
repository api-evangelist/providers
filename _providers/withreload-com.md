---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server (Streamable HTTP, OAuth sign-in) that lets a coding agent start AI-user simulations against a URL, wait for and read findings, ask questions about recorded sessions, run whole
  name: Firedrill MCP Server
  slug: firedrill-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/withreload-com/plans/withreload-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/withreload-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/withreload-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/withreload-com/cli/withreload-com-cli.yml
  title: ''
  type: CLI
  url: cli/withreload-com-cli.yml
- group: design
  href: https://artifacts.apis.io/withreload-com/conventions/withreload-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/withreload-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/withreload-com/authentication/withreload-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/withreload-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/withreload-com/conformance/withreload-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/withreload-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/withreload-com/llms/withreload-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withreload-com-llms.txt
- group: other
  href: https://artifacts.apis.io/withreload-com/a2a/withreload-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/withreload-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/withreload-com/mcp/withreload-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/withreload-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/withreload-com/well-known/withreload-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/withreload-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/withreload-com/hosts/withreload-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/withreload-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/withreload-com/integrations/withreload-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/withreload-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/withreload-com/vendors/withreload-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/withreload-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/withreload-com/packages/withreload-com-packages.yml
  title: ''
  type: SDKs
  url: packages/withreload-com-packages.yml
- group: build
  href: https://artifacts.apis.io/withreload-com/packages/withreload-com-packages.yml
  title: ''
  type: Packages
  url: packages/withreload-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/withreload-com/security/withreload-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withreload-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withreload.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.firedrill.run/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.firedrill.run/quickstart
- group: company
  title: ''
  type: Blog
  url: https://blog.firedrill.run/
- group: company
  title: ''
  type: Newsroom
  url: https://firedrill.run/media
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firedrill.run/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firedrill.run/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://firedrill.run/pricing
- group: operate
  title: ''
  type: Support
  url: https://firedrill.run/contact
- group: start
  title: ''
  type: SignUp
  url: https://firedrill.run/auth.md
- group: start
  title: ''
  type: Login
  url: https://app.firedrill.run/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/firedrill-tools
- group: other
  title: ''
  type: Subprocessors
  url: https://firedrill.run/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://firedrill.run/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://firedrill.run/privacy
created: '2026-12-24'
description: 'Reload (Reload Tech Inc.) builds Firedrill, a service that tests web apps with AI users in real browsers: give it a URL and a task, and simulated users with different habits and abilities try the flow, record session replays, and report where they got stuck with steps to reproduce. It runs against localhost through a tunnel, pull request previews and production on a schedule, and is driven from a web app, the @firedrill-run/cli command line tool, or a hosted remote MCP server that coding agents connect to over OAuth. Reload previously offered a shared-memory workspace for AI agents at reload.chat, which now redirects to Firedrill. Backed by Anthemis.'
image: https://firedrill.run/assets/firedrill-flow-838e24e659.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.firedrill.run over streamable HTTP requiring OAuth; 19 tools listed.
  name: Reload MCP Server
  slug: firedrill
modified: '2026-12-24'
name: Reload
nav: Providers
network: true
overview: 'Reload is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Testing, Browser Automation, and MCP.


  Reload''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 24 more developer resources.'
plans:
- name: Reload Plans Pricing
  plan_count: 5
  slug: withreload-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Reload Rate Limits
  slug: withreload-com-rate-limits
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 35.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.75
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 76.7
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Reload Authentication
  slug: withreload-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Reload Domain Security
  slug: withreload-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: firedrill
  slug: withreload-com-firedrill
  url: https://artifacts.apis.io/withreload-com/skills/withreload-com-firedrill.md
slug: withreload-com
tags:
- Company
- AI Agents
- Testing
- Browser Automation
- MCP
- Developer Tools
- Quality Assurance
- CLI
website: https://www.withreload.com/
---
