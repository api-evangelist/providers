---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    cli: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for Radiant by Artificial Societies. Assistants signed in with a Radiant account can read projects, Societies, surveys, analysed responses, comments, focus groups,
  name: Radiant MCP Server
  slug: radiant-mcp-server
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/artificial-societies/rate-limits/artificial-societies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/artificial-societies-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/artificial-societies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/artificial-societies/conventions/artificial-societies-conventions.yml
  title: ''
  type: Conventions
  url: conventions/artificial-societies-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.societies.ai/
- group: auth
  href: https://artifacts.apis.io/artificial-societies/security/artificial-societies-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/artificial-societies-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/artificial-societies/authentication/artificial-societies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/artificial-societies-authentication.yml
- group: auth
  href: https://artifacts.apis.io/artificial-societies/scopes/artificial-societies-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/artificial-societies-scopes.yml
- group: design
  href: https://artifacts.apis.io/artificial-societies/lifecycle/artificial-societies-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/artificial-societies-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/artificial-societies/mcp/artificial-societies-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/artificial-societies-mcp.yml
- group: agent
  href: https://artifacts.apis.io/artificial-societies/well-known/artificial-societies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/artificial-societies-well-known.yml
- group: other
  href: https://artifacts.apis.io/artificial-societies/hosts/artificial-societies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artificial-societies-hosts.yml
- group: build
  href: https://artifacts.apis.io/artificial-societies/integrations/artificial-societies-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/artificial-societies-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/artificial-societies/vendors/artificial-societies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/artificial-societies-vendors.yml
- group: build
  href: https://artifacts.apis.io/artificial-societies/packages/artificial-societies-packages.yml
  title: ''
  type: SDKs
  url: packages/artificial-societies-packages.yml
- group: build
  href: https://artifacts.apis.io/artificial-societies/packages/artificial-societies-packages.yml
  title: ''
  type: Packages
  url: packages/artificial-societies-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.societies.ai/
- group: auth
  href: https://artifacts.apis.io/artificial-societies/security/artificial-societies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artificial-societies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://societies.ai
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/artificial-societies/radiant-claude-plugin#readme
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/artificial-societies
- group: start
  title: ''
  type: Login
  url: https://radiant.societies.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://societies.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://societies.ai/terms-of-service
created: '2026-12-09'
description: Artificial Societies (Artificial Societies Ltd, London; parent Societies, Inc.) builds Radiant, an AI audience-simulation platform that runs surveys, focus groups and one-to-one interviews with synthetic AI personas modelled on real market segments, so teams can test messages, products, policies and high-stakes decisions before they reach real people. Radiant is exposed to AI assistants through a remote, OAuth-protected MCP server and an open-source plugin for Claude, ChatGPT and Codex.
image: https://societies.ai/opengraph-image.jpg
layout: provider
mcp_servers:
- description: 'Remote MCP server for Radiant by Artificial Societies: read projects, surveys, focus groups and persona interviews in a Radiant organisation and, with the higher permission level, draft and run AI-per'
  name: Radiant
  slug: radiant
modified: '2026-12-09'
name: Artificial Societies
nav: Providers
network: true
overview: 'Artificial Societies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Market Research, Synthetic Personas, and Simulation.


  Artificial Societies'' developer surface includes authentication, documentation, and 21 more developer resources.'
plans:
- name: Artificial Societies Plans Pricing
  plan_count: 0
  slug: artificial-societies-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Artificial Societies Rate Limits
  slug: artificial-societies-rate-limits
scopes:
- name: Artificial Societies Scopes
  scope_count: 4
  slug: artificial-societies-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 26.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.79
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 68.3
    operational_transparency: 38.1
  previous_composite: 28.8
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Artificial Societies Authentication
  slug: artificial-societies-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Artificial Societies Domain Security
  slug: artificial-societies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Artificial Societies Trust Center
  slug: artificial-societies-trust-center
  summary_line: SOC 2 Type I
skill_count: 3
skills:
- name: brief
  slug: artificial-societies-radiant-brief
  url: https://artifacts.apis.io/artificial-societies/skills/artificial-societies-radiant-brief.md
- name: interview
  slug: artificial-societies-radiant-interview
  url: https://artifacts.apis.io/artificial-societies/skills/artificial-societies-radiant-interview.md
- name: readout
  slug: artificial-societies-radiant-readout
  url: https://artifacts.apis.io/artificial-societies/skills/artificial-societies-radiant-readout.md
slug: artificial-societies
tags:
- Company
- Artificial Intelligence
- Market Research
- Synthetic Personas
- Simulation
- Surveys
- MCP
website: https://societies.ai
---
