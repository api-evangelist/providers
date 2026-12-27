---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A read-only Model Context Protocol server over a CompanyGraph model: list and describe types and their schemas, the relations they declare, the vocabulary''s rules and checks, and query entities, refer'
  name: CompanyGraph MCP Server
  slug: companygraph-mcp-server
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/companygraph-io/plans/companygraph-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/companygraph-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/companygraph-io/cli/companygraph-io-cli.yml
  title: ''
  type: CLI
  url: cli/companygraph-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/companygraph-io/changelog/companygraph-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/companygraph-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/companygraph-io/conventions/companygraph-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/companygraph-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/companygraph-io/lifecycle/companygraph-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/companygraph-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/companygraph-io/errors/companygraph-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/companygraph-io-error-codes.yml
- group: build
  href: https://artifacts.apis.io/companygraph-io/mcp/companygraph-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/companygraph-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/companygraph-io/mcp/companygraph-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/companygraph-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/companygraph-io/hosts/companygraph-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/companygraph-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/companygraph-io/integrations/companygraph-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/companygraph-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/companygraph-io/vendors/companygraph-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/companygraph-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/companygraph-io/packages/companygraph-io-packages.yml
  title: ''
  type: SDKs
  url: packages/companygraph-io-packages.yml
- group: build
  href: https://artifacts.apis.io/companygraph-io/packages/companygraph-io-packages.yml
  title: ''
  type: Packages
  url: packages/companygraph-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/companygraph-io/security/companygraph-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/companygraph-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://companygraph.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/companygraph
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://companygraph.io/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://companygraph.io/billing/
- group: docs
  title: ''
  type: Documentation
  url: https://companygraph.io/cli/
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/companygraph/mcp-server/blob/HEAD/docs/INTERFACE.md
- group: start
  title: ''
  type: GettingStarted
  url: https://companygraph.io/cli/
- group: operate
  title: ''
  type: Support
  url: https://github.com/companygraph/meta-model/issues
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/companygraph/meta-model/releases
created: '2026-12-24'
description: 'CompanyGraph is an open-source (Apache 2.0) meta-model for operating a company: a vocabulary of types, schemas and conventions that turns a folder of Markdown files into a checkable graph that people and AI agents can both rely on. It ships a CLI (@companygraph/meta-model) to make, check and upgrade a company model, an Obsidian plugin, and a read-only MCP server (@companygraph/mcp-server) that serves a model''s types, schemas, rules, entities and references to agents; its own model is served anonymously at mcp.companygraph.io. Maintained by Robert Blust in Switzerland.'
image: https://companygraph.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.companygraph.io; 14 tools listed.
  name: CompanyGraph MCP server
  slug: companygraph-mcp-server
modified: '2026-12-24'
name: CompanyGraph
nav: Providers
network: true
overview: 'CompanyGraph is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Knowledge Graph, Metamodel, MCP, and Open Source.


  CompanyGraph''s developer surface includes CLI, changelog, pricing, documentation, API reference, getting-started guide, support, and 16 more developer resources.'
plans:
- name: CompanyGraph Plans Pricing
  plan_count: 1
  slug: companygraph-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: CompanyGraph Rate Limits
  slug: companygraph-io-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 25.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.48
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 68.3
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CompanyGraph Domain Security
  slug: companygraph-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: companygraph-io
tags:
- Company
- Knowledge Graph
- Metamodel
- MCP
- Open Source
- Enterprise Architecture
- AI Agents
- Markdown
website: https://companygraph.io/
---
