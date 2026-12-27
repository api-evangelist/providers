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
    cli: na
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
    mcp_server: verified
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
  score: 28.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Wato exposes each team's reviewed memory and approved connector tools through a single remote MCP (Model Context Protocol) gateway over Streamable HTTP with OAuth. Any MCP-capable client (Claude Code,
  name: Wato MCP Gateway
  slug: wato-mcp-gateway
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://www.watolabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.watolabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.watolabs.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.watolabs.com/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.watolabs.com/docs/getting-started
- group: start
  title: ''
  type: Quickstart
  url: https://docs.watolabs.com/docs/quickstart-automation
- group: company
  title: ''
  type: Blog
  url: https://blog.watolabs.com
- group: start
  title: ''
  type: SignUp
  url: https://mesh.watolabs.com/onboarding
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.watolabs.com/docs/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.watolabs.com/tos
- group: agent
  href: https://artifacts.apis.io/wato/mcp/wato-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wato-mcp.yml
- group: auth
  href: https://artifacts.apis.io/wato/authentication/wato-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wato-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wato/scopes/wato-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wato-scopes.yml
- group: agent
  href: https://artifacts.apis.io/wato/well-known/wato-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wato-well-known.yml
- group: design
  href: https://artifacts.apis.io/wato/conventions/wato-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wato-conventions.yml
- group: design
  href: https://artifacts.apis.io/wato/lifecycle/wato-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wato-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wato/conformance/wato-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wato-conformance.yml
- group: design
  href: https://artifacts.apis.io/wato/components/wato-components.yml
  title: ''
  type: Components
  url: components/wato-components.yml
- group: auth
  href: https://artifacts.apis.io/wato/security/wato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wato-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wato/llms/wato-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wato-llms.txt
- group: agent
  href: https://artifacts.apis.io/wato/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/wato/plans/wato-plans.yml
  title: ''
  type: Plans
  url: plans/wato-plans.yml
- group: commercial
  href: https://artifacts.apis.io/wato/terms/wato-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wato-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wato/eligibility/wato-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wato-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wato/data-license/wato-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wato-data-license.yml
created: '2026-07-17'
description: Wato is the control point for AI agents at work — a governed, shared AI workspace that gives teams reviewed memory, approved MCP connectors and tools, versioned skills, cloud agent sessions, triggered automations, live artifacts and dashboards, and full tool-call tracing, all exposed to Claude Code, Codex, Cursor, and any MCP-compatible client through a single remote MCP gateway. Login, SSO, and directory sync are handled by WorkOS; agents only ever see a team's reviewed memory and approved tools, never raw credentials, and every MCP call is recorded as an auditable trace. Wato is a Y Combinator (Spring 2026) company based in San Francisco.
image: https://framerusercontent.com/images/oDm7nRGsCsNtN5bMfKuMpJdKzJg.png
layout: provider
mcp_servers:
- description: Remote MCP server at mesh.watolabs.com over HTTP; 28 tools listed.
  name: Wato MCP Server
  slug: wato
modified: '2026-07-21'
name: Wato
nav: Providers
network: true
overview: 'Wato is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Agent Governance, and Team Memory.


  Wato''s developer surface includes documentation, API reference, getting-started guide, quickstart, engineering blog, signup flow, pricing, and 18 more developer resources.'
plans:
- name: Wato Plans
  plan_count: 3
  slug: wato-plans
random_paper: 3
scopes:
- name: Wato Scopes
  scope_count: 4
  slug: wato-scopes
  summary_line: 4 scopes · authorizationCode/deviceCode
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 28.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.87
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 6.3
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.9
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wato/wato-2026-09-02T170454.png
security:
- kind: authentication
  name: Wato Authentication
  slug: wato-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Wato Domain Security
  slug: wato-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Author and publish a Wato skill
  slug: wato-author-and-publish-skill
  url: https://artifacts.apis.io/wato/skills/wato-author-and-publish-skill.md
- name: Turn a chat into a reusable automation
  slug: wato-build-automation-from-chat
  url: https://artifacts.apis.io/wato/skills/wato-build-automation-from-chat.md
- name: Discover and run approved connector tools
  slug: wato-discover-and-run-tools
  url: https://artifacts.apis.io/wato/skills/wato-discover-and-run-tools.md
- name: Publish a live dashboard artifact
  slug: wato-live-dashboard
  url: https://artifacts.apis.io/wato/skills/wato-live-dashboard.md
- name: Propose and merge reviewed team memory
  slug: wato-memory-review-workflow
  url: https://artifacts.apis.io/wato/skills/wato-memory-review-workflow.md
slug: wato
tags:
- Company
- MCP
- AI Agents
- Agent Governance
- Team Memory
- Connectors
- Agent Skills
- Automation
- Developer Tools
- Y Combinator
website: https://www.watolabs.com/
---
