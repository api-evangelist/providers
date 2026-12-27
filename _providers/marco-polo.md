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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted, remote Model Context Protocol server that connects governed enterprise data sources into a sandboxed agent workspace. OAuth 2.0 (WorkOS AuthKit) protected; requires a bearer token.
  name: MarcoPolo MCP Server
  slug: marcopolo-mcp-server
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://marcopolo.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.marcopolo.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.marcopolo.dev/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marcopolo.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.marcopolo.dev/resources
- group: agent
  href: https://artifacts.apis.io/marco-polo/mcp/marco-polo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/marco-polo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/marco-polo/llms/marco-polo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marco-polo-llms.txt
- group: agent
  href: https://artifacts.apis.io/marco-polo/well-known/marco-polo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marco-polo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/marco-polo/authentication/marco-polo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marco-polo-authentication.yml
- group: build
  href: https://artifacts.apis.io/marco-polo/cli/marco-polo-cli.yml
  title: ''
  type: CLI
  url: cli/marco-polo-cli.yml
- group: design
  href: https://artifacts.apis.io/marco-polo/conventions/marco-polo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marco-polo-conventions.yml
- group: design
  href: https://artifacts.apis.io/marco-polo/conformance/marco-polo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marco-polo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/marco-polo/security/marco-polo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marco-polo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/marco-polo/security/marco-polo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/marco-polo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/marco-polo/security/marco-polo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/marco-polo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marco-polo/security/marco-polo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/marco-polo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marco-polo/security/marco-polo-trust-center.yml
  title: ''
  type: Compliance
  url: security/marco-polo-trust-center.yml
- group: other
  href: https://artifacts.apis.io/marco-polo/compliance/marco-polo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/marco-polo-compliance.yml
created: '2026-07-17'
description: MarcoPolo is an MCP-first enterprise AI data platform operated by Immersa - "Scale AI across the enterprise. Without the leaks." It exposes a hosted, remote Model Context Protocol (MCP) server that lets any AI assistant (Claude, ChatGPT, Cursor, Codex, or a custom agent) connect governed enterprise data sources - PostgreSQL, Snowflake, BigQuery, S3, OneDrive, Salesforce, Jira and local DuckDB - into a sandboxed workspace, run queries, and cache results, with centralized credential management, attribute-based access controls, token cost visibility, and SOC 2 Type II governance. Originally added to the API Evangelist network as a venture-portfolio lead and enriched from its public site, docs, and live MCP probes.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marco-polo.png
layout: provider
mcp_servers:
- description: 'MarcoPolo is an MCP-first enterprise AI data platform. Its product surface IS a hosted, remote MCP server that lets any MCP client (Claude, ChatGPT, Cursor, Codex, or a custom agent) connect governed '
  name: MarcoPolo MCP Server
  slug: marcopolo-mcp-server
modified: '2026-07-20'
name: Marco Polo
nav: Providers
network: true
overview: 'Marco Polo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Enterprise AI, Data Governance, and AI Agents.


  Marco Polo''s developer surface includes documentation, getting-started guide, pricing, engineering blog, authentication, CLI, and 12 more developer resources.'
random_paper: 17
scopes:
- name: Marco Polo Scopes
  scope_count: 4
  slug: marco-polo-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    base: 24.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.87
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 71.7
    operational_transparency: 9.5
  previous_composite: 27.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marco-polo/marco-polo-2026-07-25T230151.png
security:
- kind: authentication
  name: Marco Polo Authentication
  slug: marco-polo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Marco Polo Domain Security
  slug: marco-polo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Marco Polo Vulnerability Disclosure
  slug: marco-polo-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Marco Polo Trust Center
  slug: marco-polo-trust-center
  summary_line: SOC 2 Type II
slug: marco-polo
tags:
- Company
- MCP
- Enterprise AI
- Data Governance
- AI Agents
- Data Integration
- Security
- OAuth
- Authentication
website: https://marcopolo.dev
---
