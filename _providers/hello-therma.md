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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: First-party remote Model Context Protocol server exposing read-only GlacierGrid facility monitoring data — HVAC, refrigeration, energy and savings, sensor readings, issues, notifications, device conne
  name: GlacierGrid MCP Server
  slug: glaciergrid-mcp-server
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/hello-therma/hosts/hello-therma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hello-therma-hosts.yml
- group: other
  href: https://artifacts.apis.io/hello-therma/vendors/hello-therma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hello-therma-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.glaciergrid.com/company/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.glaciergrid.com/company/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.glaciergrid.com/company/newsroom
- group: company
  title: ''
  type: BlogRSS
  url: https://www.glaciergrid.com/company/newsroom/rss.xml
- group: auth
  href: https://artifacts.apis.io/hello-therma/security/hello-therma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hello-therma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.glaciergrid.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.glaciergrid.com/connector
- group: operate
  title: ''
  type: Support
  url: https://www.glaciergrid.com/helpcenter
- group: company
  title: ''
  type: Blog
  url: https://www.glaciergrid.com/resources/research-and-impact
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.glaciergrid.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.glaciergrid.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.glaciergrid.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/glaciergrid
- group: operate
  title: ''
  type: StatusPage
  url: https://www.glaciergrid.com/status-page
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.glaciergrid.com/resources/product-features
- group: agent
  href: https://artifacts.apis.io/hello-therma/mcp/hello-therma-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hello-therma-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hello-therma/well-known/hello-therma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hello-therma-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hello-therma/scopes/hello-therma-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hello-therma-scopes.yml
- group: operate
  href: https://artifacts.apis.io/hello-therma/rate-limits/hello-therma-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hello-therma-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hello-therma/errors/hello-therma-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hello-therma-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hello-therma/conventions/hello-therma-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hello-therma-conventions.yml
- group: design
  href: https://artifacts.apis.io/hello-therma/conformance/hello-therma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hello-therma-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hello-therma/conformance/hello-therma-conformance.yml
  title: ''
  type: Compliance
  url: conformance/hello-therma-conformance.yml
- group: design
  href: https://artifacts.apis.io/hello-therma/lifecycle/hello-therma-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hello-therma-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/hello-therma/changelog/hello-therma-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hello-therma-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/hello-therma/plans/hello-therma-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hello-therma-plans-pricing.yml
coverage:
  checked: '2026-10-20'
  detail: GlacierGrid (formerly Hello Therma) ships no REST/GraphQL contract; its only machine surface, the remote MCP server at mcp.glaciergrid.com/mcp, answers 401 with RFC 9728 metadata so tools/list needs a customer OAuth login.
  evidence:
  - status: 401
    url: https://mcp.glaciergrid.com/mcp
  - status: 200
    url: https://mcp.glaciergrid.com/.well-known/oauth-protected-resource
  - status: 200
    url: https://www.glaciergrid.com/connector
  reason: customer-only-docs
  state: gated
created: '2026-08-22'
description: Hello Therma is the original brand of Therma, Inc., the San Francisco cold-chain and cooling intelligence company founded in 2014 by Manik Suri, which rebranded as GlacierGrid in February 2024 and now operates as GlacierGrid, Inc. out of Richmond, Virginia. The platform pairs LoRaWAN temperature and humidity sensors, cellular monitoring hubs and BAS integrations with a cloud dashboard that gives multi-unit retail, restaurant, convenience-store, education and fitness operators remote refrigeration and HVAC monitoring, automated temperature logging for HACCP-style food-safety reporting, equipment-failure prediction and energy optimization across 50 to 500 locations. GlacierGrid publishes no REST, GraphQL or SOAP API and no developer portal; its single machine-callable surface is a first-party remote Model Context Protocol server at mcp.glaciergrid.com, marketed as the GlacierGrid Connector for Claude, which exposes read-only facility, sensor, alert and energy data to an agent
  under OAuth with account-scoped permissions.
image: https://www.glaciergrid.com/hubfs/Glacier%20Grid%20Primary%20Teal-2.png
layout: provider
mcp_servers:
- description: GlacierGrid (formerly Therma / Hello Therma) operates a first-party remote MCP server that exposes read-only facility monitoring data — HVAC, refrigeration, energy and savings, sensor readings, issues
  name: GlacierGrid MCP Server
  slug: glaciergrid-mcp-server
modified: '2026-10-06'
name: Hello Therma
nav: Providers
network: true
overview: 'Hello Therma is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Energy, Sustainability, and Cold Chain.


  Hello Therma''s developer surface includes engineering blog, documentation, support, signup flow, changelog, and 23 more developer resources.'
plans:
- name: Hello Therma Plans Pricing
  plan_count: 0
  slug: hello-therma-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Hello Therma Rate Limits
  slug: hello-therma-rate-limits
scopes:
- name: Hello Therma Scopes
  scope_count: 2
  slug: hello-therma-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 13.2
      score: 29.4
      weight: 0.15
    base: 24.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.2
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 78.3
    operational_transparency: 52.4
  previous_composite: 27.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hello-therma/hello-therma-2026-09-02T145719.png
security:
- kind: authentication
  name: Hello Therma Authentication
  slug: hello-therma-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hello Therma Domain Security
  slug: hello-therma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hello-therma
tags:
- Company
- IoT
- Energy
- Sustainability
- Cold Chain
- Temperature Monitoring
- Refrigeration
- HVAC
- Building Automation
- Food Safety
- Facilities Management
- Restaurant
- Retail
- MCP
- Agents
website: https://www.glaciergrid.com/
---
