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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server (Streamable HTTP) that lets Claude, Claude Code, Codex, Cursor, Windsurf, Grok and other MCP clients draft, edit and run Menso AI user tests on a live website, poll their stat
  name: Menso MCP Server
  slug: menso-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/menso-io/mcp/menso-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/menso-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/menso-io/mcp/menso-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/menso-io-mcp.yml
- group: operate
  href: https://artifacts.apis.io/menso-io/rate-limits/menso-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/menso-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/menso-io/plans/menso-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/menso-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/menso-io/cli/menso-io-cli.yml
  title: ''
  type: CLI
  url: cli/menso-io-cli.yml
- group: design
  href: https://artifacts.apis.io/menso-io/conventions/menso-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/menso-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/menso-io/conventions/menso-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/menso-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/menso-io/authentication/menso-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/menso-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/menso-io/llms/menso-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/menso-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/menso-io/well-known/menso-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/menso-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/menso-io/hosts/menso-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/menso-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/menso-io/integrations/menso-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/menso-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/menso-io/packages/menso-io-packages.yml
  title: ''
  type: SDKs
  url: packages/menso-io-packages.yml
- group: build
  href: https://artifacts.apis.io/menso-io/packages/menso-io-packages.yml
  title: ''
  type: Packages
  url: packages/menso-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/menso-io/security/menso-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/menso-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://menso.io/
- group: docs
  title: ''
  type: Documentation
  url: https://menso.io/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://menso.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.menso.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://menso.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://menso.io/terms
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/menso-io/menso
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/menso-usertest/
- group: other
  title: ''
  type: X
  url: https://x.com/MENSO_Liu
- group: start
  title: ''
  type: GettingStarted
  url: https://menso.io/how-it-works
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://menso.io/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://menso.io/terms
created: '2026-12-25'
description: Menso is an AI usability testing tool operated by SEMO Intelligent International Limited. An AI user with a persona runs one real task (sign-up, onboarding or a purchase decision) on a live website in a cloud browser, and Menso returns a replay of every step with the AI user's think-aloud, friction points with fix prompts, and a TRACES score from 0 to 100. Developers and coding agents reach it through a hosted remote MCP server at api.menso.io/mcp (Menso sign-in via OAuth or a bearer API key) and an open-source MIT command line in the menso-io/menso GitHub repository.
image: https://menso.io/menso-share-20261124.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.menso.io over streamable HTTP requiring OAuth; 10 tools listed.
  name: Menso MCP Server
  slug: io-menso-menso
modified: '2026-12-25'
name: Menso
nav: Providers
network: true
overview: 'Menso is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Usability Testing, User Testing, and UX.


  Menso''s developer surface includes CLI, authentication, documentation, pricing, getting-started guide, and 22 more developer resources.'
plans:
- name: Menso Plans Pricing
  plan_count: 4
  slug: menso-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 6
  name: Menso Rate Limits
  slug: menso-io-rate-limits
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 15.1
      score: 22.1
      weight: 0.15
    base: 33.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.98
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Menso Authentication
  slug: menso-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Menso Domain Security
  slug: menso-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: menso-io
tags:
- Company
- Artificial Intelligence
- Usability Testing
- User Testing
- UX
- MCP
- Agents
- Testing
- CLI
website: https://menso.io/
---
