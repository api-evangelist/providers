---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Open-source (MIT) Model Context Protocol server exposing 27 tools over the Gramps Web REST API (gramps-web-api) of a self-hosted Gramps genealogy tree: CRUD for people, families, events, places, sourc'
  name: Gramps MCP Server
  slug: gramps-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/ghcr-io/integrations/ghcr-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ghcr-io-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/ghcr-io/conventions/ghcr-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ghcr-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ghcr-io/authentication/ghcr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ghcr-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/ghcr-io/lifecycle/ghcr-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ghcr-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ghcr-io/conformance/ghcr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ghcr-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ghcr-io/mcp/ghcr-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ghcr-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/ghcr-io/hosts/ghcr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ghcr-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ghcr-io/vendors/ghcr-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ghcr-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ghcr-io/packages/ghcr-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ghcr-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ghcr-io/packages/ghcr-io-packages.yml
  title: ''
  type: Packages
  url: packages/ghcr-io-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://github.com/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2Ffeatures%2Factions&source=header
- group: auth
  title: ''
  type: Security
  url: https://github.com/security/advanced-security/code-security
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/github/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://github.com/pricing
- group: auth
  href: https://artifacts.apis.io/ghcr-io/security/ghcr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ghcr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ghcr.io/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/oliverhruby/gramps-mcp#readme
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oliverhruby
- group: operate
  title: ''
  type: Support
  url: https://github.com/oliverhruby/gramps-mcp/issues
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/oliverhruby/gramps-mcp/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/oliverhruby/gramps-mcp/blob/main/LICENSE
created: '2026-12-25'
description: Gramps MCP Server is an open-source (MIT) Model Context Protocol server by Oliver Hrubý that exposes the Gramps Web REST API (gramps-web-api) to AI agents such as Claude, Cursor and opencode. It lets an assistant read and operate a self-hosted Gramps genealogy family tree — people, families, events, places, sources, citations, notes, media, repositories and tags — plus genealogy compute such as merge, timelines, relations, living status and DNA, along with import/export. It is published on PyPI as gramps-mcp-full, as a container image at ghcr.io/oliverhruby/gramps-mcp, and in the official MCP Registry as io.github.oliverhruby/gramps-mcp (title "Gramps MCP MCP Server"). The slug ghcr-io comes from the GitHub Container Registry host of that image, not from a company of that name.
image: https://avatars.githubusercontent.com/u/6117436?v=4
layout: provider
mcp_servers:
- description: MCP server; 27 tools listed.
  name: Gramps MCP Server
  slug: gramps-mcp-server
modified: '2026-12-25'
name: Gramps MCP Server
nav: Providers
network: true
overview: 'Gramps MCP Server is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Genealogy, Gramps, and Family History.


  Gramps MCP Server''s developer surface includes authentication, signup flow, pricing, documentation, support, release notes, and 15 more developer resources.'
plans:
- name: Gramps MCP Server Plans Pricing
  plan_count: 0
  slug: ghcr-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Gramps MCP Server Rate Limits
  slug: ghcr-io-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 22.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.79
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 56.7
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Gramps MCP Server Authentication
  slug: ghcr-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Gramps MCP Server Domain Security
  slug: ghcr-io-domain-security
  summary_line: TLSv1.3
slug: ghcr-io
tags:
- Company
- MCP
- Genealogy
- Gramps
- Family History
- Open Source
website: https://ghcr.io/
---
