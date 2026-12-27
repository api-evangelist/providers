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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'CodeMind''s own homepage documents two ways in, both authenticated with a Bearer API key (CODEMIND_API_KEY). The first is a REST API with no MCP client required: POST https://api.codemindhq.dev/builds '
  name: CodeMind API
  slug: codemind-api
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/codemindhq-dev/integrations/codemindhq-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/codemindhq-dev-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/codemindhq-dev/plans/codemindhq-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codemindhq-dev-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/codemindhq-dev/cli/codemindhq-dev-cli.yml
  title: ''
  type: CLI
  url: cli/codemindhq-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/codemindhq-dev/conventions/codemindhq-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codemindhq-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/codemindhq-dev/authentication/codemindhq-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codemindhq-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/codemindhq-dev/llms/codemindhq-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codemindhq-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/codemindhq-dev/hosts/codemindhq-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codemindhq-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/codemindhq-dev/vendors/codemindhq-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codemindhq-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/codemindhq-dev/packages/codemindhq-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/codemindhq-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/codemindhq-dev/packages/codemindhq-dev-packages.yml
  title: ''
  type: Packages
  url: packages/codemindhq-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/codemindhq-dev/security/codemindhq-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codemindhq-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codemindhq.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://codemindhq.dev/#pricing
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://codemindhq.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://codemindhq.dev/.well-known/skills/index.json
created: '2026-11-04'
description: 'CodeMind (codemindhq.dev) is an AI coding service that plugs into Claude Code, Cursor, Cline and Windsurf as a remote Model Context Protocol (MCP) server at https://api.codemindhq.dev/mcp, authenticated with a Bearer API key. Given a feature description or GitHub issue, it plans a component breakdown, generates each piece, runs it through an independent oracle/QA verification ladder and opens a GitHub pull request only once verification passes. Pricing is charged per resolved issue: a free Sandbox tier (100 issues/month), Growth at $0.10/issue with volume discounts, Flat Monthly at $39/month for 500 issues, and Scale & Enterprise from $500/month. Its own site names a direct API (/builds) alongside MCP.'
layout: provider
mcp_servers:
- description: ''
  name: CodeMind MCP Server
  slug: mcp
modified: '2026-11-04'
name: CodeMind
nav: Providers
network: true
overview: 'CodeMind is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Coding, Code Generation, MCP, and Developer Tools.


  CodeMind''s developer surface includes CLI, authentication, pricing, and 12 more developer resources.'
plans:
- name: CodeMind Plans Pricing
  plan_count: 4
  slug: codemindhq-dev-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: CodeMind Rate Limits
  slug: codemindhq-dev-rate-limits
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 21.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.57
  coverage:
    artifact_dirs: 13
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CodeMind Authentication
  slug: codemindhq-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CodeMind Domain Security
  slug: codemindhq-dev-domain-security
  summary_line: TLSv1.3
slug: codemindhq-dev
tags:
- Company
- AI Coding
- Code Generation
- MCP
- Developer Tools
- GitHub
- Pull Requests
- Code Verification
website: https://codemindhq.dev/
---
