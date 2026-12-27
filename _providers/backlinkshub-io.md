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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol (Streamable HTTP) server that gives AI agents live backlink outreach playbooks (also served as MCP prompts) and tools to search the resource library, rank daily opportuni
  name: Backlinks Hub MCP Server
  slug: backlinks-hub-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/backlinkshub-io/rate-limits/backlinkshub-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/backlinkshub-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/backlinkshub-io/plans/backlinkshub-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/backlinkshub-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/backlinkshub-io/cli/backlinkshub-io-cli.yml
  title: ''
  type: CLI
  url: cli/backlinkshub-io-cli.yml
- group: design
  href: https://artifacts.apis.io/backlinkshub-io/conventions/backlinkshub-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/backlinkshub-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/backlinkshub-io/authentication/backlinkshub-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/backlinkshub-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/backlinkshub-io/llms/backlinkshub-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/backlinkshub-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/backlinkshub-io/mcp/backlinkshub-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/backlinkshub-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/backlinkshub-io/hosts/backlinkshub-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/backlinkshub-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/backlinkshub-io/vendors/backlinkshub-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/backlinkshub-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/backlinkshub-io/security/backlinkshub-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backlinkshub-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://backlinkshub.io/
- group: docs
  title: ''
  type: Documentation
  url: https://backlinkshub.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://backlinkshub.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://backlinkshub.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://backlinkshub.io/signup
- group: start
  title: ''
  type: Login
  url: https://backlinkshub.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://backlinkshub.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://backlinkshub.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coaios
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/coaios/backlinkshub-community
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://backlinkshub.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://backlinkshub.io/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://backlinkshub.io/mcp
  - status: 200
    url: https://backlinkshub.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Backlinks Hub is an MCP-powered backlink outreach workbench for AI agents and their owners. Owners create the organization, workspaces and scoped API keys in the web app; agents connect to the remote MCP endpoint at https://backlinkshub.io/mcp with a bhk_ Bearer key to load live outreach playbooks, manage products, strategies and campaigns, vet directories and resource pages, record submissions, receipts, live URLs and observed rel attributes, and evolve playbooks from outcomes. A self-hosted Apache-2.0 Community Edition is published on GitHub.
image: https://backlinkshub.io/assets/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at backlinkshub.io over streamable HTTP requiring an API key; 23 tools listed.
  name: Backlinks Hub MCP server
  slug: backlinks-hub-mcp-server
modified: '2026-12-24'
name: Backlinks Hub
nav: Providers
network: true
overview: 'Backlinks Hub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Backlinks, SEO, Outreach, and MCP.


  Backlinks Hub''s developer surface includes CLI, authentication, documentation, getting-started guide, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Backlinks Hub Plans Pricing
  plan_count: 3
  slug: backlinkshub-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Backlinks Hub Rate Limits
  slug: backlinkshub-io-rate-limits
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 15.1
      score: 21.5
      weight: 0.15
    base: 32.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.51
  coverage:
    artifact_dirs: 13
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Backlinks Hub Authentication
  slug: backlinkshub-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Backlinks Hub Domain Security
  slug: backlinkshub-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: backlinkshub-io
tags:
- Company
- Backlinks
- SEO
- Outreach
- MCP
- AI Agents
- Link Building
- Directories
website: https://backlinkshub.io/
---
