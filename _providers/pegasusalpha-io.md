---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
    cli: na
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
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Read-only remote MCP server over HTTP that lets an AI assistant query Pegasus Alpha''s research core: the current thesis for a ticker, deciding questions, live cited claims with evidence tier and as-of'
  name: Pegasus Alpha MCP Connector
  slug: pegasus-alpha-mcp-connector
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/pegasusalpha-io/rate-limits/pegasusalpha-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pegasusalpha-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pegasusalpha-io/conventions/pegasusalpha-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pegasusalpha-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pegasusalpha-io/authentication/pegasusalpha-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pegasusalpha-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pegasusalpha-io/scopes/pegasusalpha-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pegasusalpha-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/pegasusalpha-io/llms/pegasusalpha-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pegasusalpha-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/pegasusalpha-io/mcp/pegasusalpha-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pegasusalpha-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/pegasusalpha-io/hosts/pegasusalpha-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pegasusalpha-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pegasusalpha-io/integrations/pegasusalpha-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pegasusalpha-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pegasusalpha-io/vendors/pegasusalpha-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pegasusalpha-io-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dman3629
- group: auth
  href: https://artifacts.apis.io/pegasusalpha-io/security/pegasusalpha-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pegasusalpha-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pegasusalpha.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pegasusalpha.io/agents
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pegasusalpha.io/how-it-works
- group: start
  title: ''
  type: Login
  url: https://www.pegasusalpha.io/signin
created: '2026-12-25'
description: 'Pegasus Alpha is an AI equity research engine for research firms covering US stocks: one ticker in, a full living report out, with every key claim cited to its source and tagged by evidence tier, mapped through a learned graph of knock-on chains (The Web), physical-world sensors and an informed-people graph. Firms'' own agents read the same research core through a read-only remote MCP connector and an Excel add-in, authenticated with a per-firm key. It gives no ratings, price targets or investment advice.'
image: https://www.pegasusalpha.io/opengraph-image?072ccd4d5b1281e0
layout: provider
mcp_servers:
- description: Remote MCP server at pegasus-mcp.vercel.app over streamable HTTP requiring OAuth; 11 tools listed.
  name: Pegasus Alpha research connector
  slug: pegasus-alpha-research-connector
modified: '2026-12-25'
name: Pegasus Alpha
nav: Providers
network: true
overview: 'Pegasus Alpha is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Equity Research, Financial Data, Artificial Intelligence, and MCP.


  Pegasus Alpha''s developer surface includes authentication, documentation, getting-started guide, and 12 more developer resources.'
plans:
- name: Pegasus Alpha Plans Pricing
  plan_count: 0
  slug: pegasusalpha-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Pegasus Alpha Rate Limits
  slug: pegasusalpha-io-rate-limits
scopes:
- name: Pegasus Alpha Scopes
  scope_count: 1
  slug: pegasusalpha-io-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 19.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.35
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pegasus Alpha Authentication
  slug: pegasusalpha-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pegasus Alpha Domain Security
  slug: pegasusalpha-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pegasusalpha-io
tags:
- Company
- Equity Research
- Financial Data
- Artificial Intelligence
- MCP
- Investment Research
- Stocks
website: https://pegasusalpha.io/
---
