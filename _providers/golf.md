---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Golf Gateway is an enterprise security gateway for MCP servers, configured by YAML, that enforces RBAC, PII scrubbing, rate limiting and audit logging and connects to the Golf Control Plane. The docs '
  name: Golf Gateway and Control Plane
  slug: golf-gateway-and-control-plane
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/golf/rate-limits/golf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/golf-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/golf/cli/golf-cli.yml
  title: ''
  type: CLI
  url: cli/golf-cli.yml
- group: operate
  href: https://artifacts.apis.io/golf/changelog/golf-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/golf-changelog.yml
- group: design
  href: https://artifacts.apis.io/golf/conventions/golf-conventions.yml
  title: ''
  type: Conventions
  url: conventions/golf-conventions.yml
- group: auth
  href: https://artifacts.apis.io/golf/authentication/golf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/golf-authentication.yml
- group: operate
  href: https://artifacts.apis.io/golf/lifecycle/golf-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/golf-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/golf/lifecycle/golf-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/golf-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/golf/conformance/golf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/golf-conformance.yml
- group: agent
  href: https://artifacts.apis.io/golf/llms/golf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/golf-llms.txt
- group: other
  href: https://artifacts.apis.io/golf/a2a/golf-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/golf-a2a.yml
- group: agent
  href: https://artifacts.apis.io/golf/mcp/golf-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/golf-mcp.yml
- group: agent
  href: https://artifacts.apis.io/golf/well-known/golf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/golf-well-known.yml
- group: other
  href: https://artifacts.apis.io/golf/hosts/golf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/golf-hosts.yml
- group: build
  href: https://artifacts.apis.io/golf/integrations/golf-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/golf-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/golf/vendors/golf-vendors.yml
  title: ''
  type: Vendors
  url: vendors/golf-vendors.yml
- group: build
  href: https://artifacts.apis.io/golf/packages/golf-packages.yml
  title: ''
  type: SDKs
  url: packages/golf-packages.yml
- group: build
  href: https://artifacts.apis.io/golf/packages/golf-packages.yml
  title: ''
  type: Packages
  url: packages/golf-packages.yml
- group: auth
  href: https://artifacts.apis.io/golf/security/golf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/golf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.golf.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.golf.dev/gateway/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.golf.dev/gateway/overview/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.golf.dev/gateway/reference/yaml-schema
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.golf.dev/gateway/support/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/golf-mcp
- group: auth
  title: ''
  type: Security
  url: https://www.golf.dev/for-security
- group: start
  title: ''
  type: Login
  url: https://app.golf.dev/
created: '2026-12-16'
description: 'Golf (golf.dev) is a Y Combinator-backed San Francisco company building agentic AI security and governance for enterprises. It gives security, IT and platform teams visibility into shadow AI and control over AI agents and Model Context Protocol (MCP) connections: it discovers the MCP links that tools such as Cursor, Claude Code and Copilot open into production systems, enforces policy through the Golf Gateway (an enterprise security gateway for MCP servers configured by YAML) and the Golf Control Plane, and produces audit trails and evidence exports for compliance. Golf also publishes the open-source GolfMCP framework for building production MCP servers on GitHub.'
image: https://cdn.prod.website-files.com/69a03b7b58968e58f476f61e/69a7048d47593ba8d6bae085_webclip-golf.png
layout: provider
mcp_servers:
- description: Hosted, unauthenticated MCP server for the Golf documentation site (docs.golf.dev), served by the docs platform. It provides search and retrieval over the public Golf Gateway and GolfMCP framework doc
  name: Golf Documentation MCP Server
  slug: golf-documentation-mcp-server
modified: '2026-12-16'
name: Golf
nav: Providers
network: true
overview: 'Golf is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, MCP, and Security.


  Golf''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, and 20 more developer resources.'
plans:
- name: Golf Plans Pricing
  plan_count: 0
  slug: golf-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Golf Rate Limits
  slug: golf-rate-limits
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 31.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.83
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.9
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Golf Authentication
  slug: golf-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Golf Domain Security
  slug: golf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: golf
tags:
- Company
- Artificial Intelligence
- AI Agents
- MCP
- Security
- Governance
- Gateways
- Developer Tools
website: https://www.golf.dev/
---
