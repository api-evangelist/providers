---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: fenic is Typedef's open-source (Apache-2.0), PySpark-inspired DataFrame framework for AI and LLM workloads, consumed as a Python library (pip install fenic) rather than a hosted HTTP API. Its reposito
  name: fenic
  slug: fenic
- description: Hosted MCP server advertised in docs.fenic.ai/llms.txt ("Hosted documentation MCP") that lets agents search and read fenic's public Python API documentation (serverInfo fenic-docs; tools search_fenic_
  name: fenic Documentation MCP Server
  slug: fenic-docs-mcp
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/typedef/cli/typedef-cli.yml
  title: ''
  type: CLI
  url: cli/typedef-cli.yml
- group: operate
  href: https://artifacts.apis.io/typedef/changelog/typedef-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/typedef-changelog.yml
- group: design
  href: https://artifacts.apis.io/typedef/conventions/typedef-conventions.yml
  title: ''
  type: Conventions
  url: conventions/typedef-conventions.yml
- group: operate
  href: https://artifacts.apis.io/typedef/lifecycle/typedef-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/typedef-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/typedef/lifecycle/typedef-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/typedef-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/typedef/errors/typedef-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/typedef-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/typedef/llms/typedef-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/typedef-llms.txt
- group: agent
  href: https://artifacts.apis.io/typedef/mcp/typedef-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/typedef-mcp.yml
- group: other
  href: https://artifacts.apis.io/typedef/hosts/typedef-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/typedef-hosts.yml
- group: build
  href: https://artifacts.apis.io/typedef/integrations/typedef-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/typedef-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/typedef/vendors/typedef-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/typedef-vendors.yml
- group: build
  href: https://artifacts.apis.io/typedef/packages/typedef-packages.yml
  title: ''
  type: SDKs
  url: packages/typedef-packages.yml
- group: build
  href: https://artifacts.apis.io/typedef/packages/typedef-packages.yml
  title: ''
  type: Packages
  url: packages/typedef-packages.yml
- group: auth
  href: https://artifacts.apis.io/typedef/security/typedef-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/typedef-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.typedef.ai
- group: company
  title: ''
  type: About
  url: https://www.typedef.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.typedef.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fenic.ai/latest/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/typedef-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.typedef.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.typedef.ai/privacy
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/GdqF3J7huR
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/typedefai
- group: other
  title: ''
  type: X
  url: https://x.com/typedef_ai
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.typedef.ai
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: 'Typedef, Inc. (typedef.ai) builds a data context layer for AI on enterprise data: a semantic ontology compiled from code that covers definitions, pipelines, dashboards and systems across a data platform, so agents can run impact analysis, root-cause debugging and model refactoring, and every AI answer or change is checked before it ships. Typedef also maintains fenic, an open-source PySpark-inspired DataFrame framework for AI and LLM workloads. On October 30, 2026, Typedef announced that Factory had acquired it.'
image: https://www.typedef.ai/images/seo/typedef_og-image.png
layout: provider
mcp_servers:
- description: 'Hosted documentation MCP server advertised in docs.fenic.ai/llms.txt ("Hosted documentation MCP: https://mcp.fenic.ai"). It lets agents search and read the public Python API documentation of fenic, Ty'
  name: fenic Documentation MCP Server
  slug: fenic-documentation-mcp-server
modified: '2026-12-24'
name: Typedef
nav: Providers
network: true
overview: 'Typedef is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Engineering, Data Lineage, and Semantic Layer.


  Typedef''s developer surface includes CLI, changelog, engineering blog, documentation, and 20 more developer resources.'
plans:
- name: Typedef Plans Pricing
  plan_count: 0
  slug: typedef-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Typedef Rate Limits
  slug: typedef-rate-limits
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 28.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.91
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Typedef Domain Security
  slug: typedef-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: typedef
tags:
- Company
- Artificial Intelligence
- Data Engineering
- Data Lineage
- Semantic Layer
- Open Source
- Data Frames
website: https://www.typedef.ai
---
