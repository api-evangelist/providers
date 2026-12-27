---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public Model Context Protocol server (Streamable HTTP, no sign-in) for reading Open Academy lessons and courses. A live anonymous tools/list returned 7 tools (get_started, course_authoring_guide, list
  name: Open Academy Public MCP Server
  slug: open-academy-public-mcp
- description: Signed-in study MCP server (Streamable HTTP) that keeps learner progress; protected by OAuth with the study scope, authorization server https://app.openacademy.dev (anonymous tools/list returns 401 wi
  name: Open Academy Study MCP Server
  slug: open-academy-study-mcp
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/openacademy-dev/plans/openacademy-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openacademy-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/openacademy-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/openacademy-dev/cli/openacademy-dev-cli.yml
  title: ''
  type: CLI
  url: cli/openacademy-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/openacademy-dev/conventions/openacademy-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openacademy-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/openacademy-dev/authentication/openacademy-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openacademy-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openacademy-dev/scopes/openacademy-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/openacademy-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/openacademy-dev/lifecycle/openacademy-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openacademy-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openacademy-dev/conformance/openacademy-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openacademy-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openacademy-dev/llms/openacademy-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openacademy-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/openacademy-dev/mcp/openacademy-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openacademy-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openacademy-dev/well-known/openacademy-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openacademy-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/openacademy-dev/hosts/openacademy-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openacademy-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/openacademy-dev/integrations/openacademy-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/openacademy-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openacademy-dev/vendors/openacademy-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openacademy-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/openacademy-dev/security/openacademy-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openacademy-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openacademy.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://openacademy.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://openacademy.dev/docs/first-course.md
- group: agent
  title: ''
  type: LLMsTxt
  url: https://openacademy.dev/llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openacademy.dev/privacy-policy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Jonathanvwersch/open-academy
created: '2026-12-24'
description: Open Academy is a free, open-source learning engine delivered as a Model Context Protocol (MCP) server. Connected to an AI chat app such as ChatGPT, Claude, Gemini, Cursor or Claude Code, it checks what a learner already knows, builds a skill map, teaches topics step by step through lessons, worked examples and quizzes, and schedules spaced-repetition reviews. A public MCP endpoint serves lessons without sign-in, a signed-in study endpoint keeps progress, and authors can build and publish Markdown course packs.
image: https://openacademy.dev/og.png
json_schemas:
- name: Openacademy Dev Mcp Tools List
  property_count: 0
  slug: openacademy-dev-mcp-tools-list
layout: provider
mcp_servers:
- description: Remote MCP server at app.openacademy.dev over streamable HTTP; 14 tools listed.
  name: Open Academy MCP Servers
  slug: open-academy
modified: '2026-12-24'
name: Open Academy
nav: Providers
network: true
overview: 'Open Academy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Learning, MCP, and AI Tutoring.


  Open Academy''s developer surface includes CLI, authentication, documentation, getting-started guide, and 17 more developer resources.'
plans:
- name: Open Academy Plans Pricing
  plan_count: 1
  slug: openacademy-dev-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Open Academy Rate Limits
  slug: openacademy-dev-rate-limits
scopes:
- name: Open Academy Scopes
  scope_count: 1
  slug: openacademy-dev-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 18.4
      score: 27.6
      weight: 0.15
    base: 27.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.7
  coverage:
    artifact_dirs: 19
    catalog_earned: 50.4
    catalog_earned_first_party: 8.0
    catalog_gap: 64.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 4.8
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Open Academy Authentication
  slug: openacademy-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Open Academy Domain Security
  slug: openacademy-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: tutor
  slug: openacademy-dev-tutor
  url: https://artifacts.apis.io/openacademy-dev/skills/openacademy-dev-tutor.md
slug: openacademy-dev
tags:
- Company
- Education
- Learning
- MCP
- AI Tutoring
- Spaced Repetition
- Open Source
website: https://openacademy.dev/
---
