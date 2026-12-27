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
    mcp_server: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Oleander REST API for ingesting lineage events and querying data across compute engines.
  name: Oleander API
  slug: oleander-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/oleander-dev/plans/oleander-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oleander-dev-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/oleander-dev/cli/oleander-dev-cli.yml
  title: ''
  type: CLI
  url: cli/oleander-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/oleander-dev/authentication/oleander-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oleander-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/oleander-dev/llms/oleander-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oleander-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/oleander-dev/a2a/oleander-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/oleander-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/oleander-dev/well-known/oleander-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oleander-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/oleander-dev/hosts/oleander-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oleander-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/oleander-dev/vendors/oleander-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oleander-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/oleander-dev/packages/oleander-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/oleander-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/oleander-dev/packages/oleander-dev-packages.yml
  title: ''
  type: Packages
  url: packages/oleander-dev-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OleanderHQ
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.oleander.dev/
- group: auth
  href: https://artifacts.apis.io/oleander-dev/security/oleander-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oleander-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oleander.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oleander.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oleander.dev/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oleander.dev/quickstart
- group: company
  title: ''
  type: Blog
  url: https://oleander.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://oleander.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oleander.dev/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oleander.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://oleander.dev/account
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found despite public API documentation.
  evidence:
  - status: 200
    url: https://docs.oleander.dev/api-reference/introduction
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Oleander provides a multi‑engine data warehouse platform enabling AI agents and developers to query, transform, and manage data across multiple compute engines such as DuckDB, Polars, Spark, and Bloom. It offers server‑less compute, intelligent routing, and secure MCP access, supporting Iceberg tables, external catalogs, and built‑in governance for agents. The platform includes a rich set of tools, plugins for Claude and Codex, and observability features, targeting agents, builders, and data teams.
image: https://oleander.dev/opengraph-image
layout: provider
modified: '2026-11-19'
name: Oleander
nav: Providers
network: true
overview: 'Oleander is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Warehouse, AI Agents, Multi-Engine, Serverless Compute, and Open Source.


  Oleander''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Oleander Plans Pricing
  plan_count: 4
  slug: oleander-dev-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 32.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.6
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Oleander Authentication
  slug: oleander-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Oleander Domain Security
  slug: oleander-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oleander-dev
tags:
- Data Warehouse
- AI Agents
- Multi-Engine
- Serverless Compute
- Open Source
website: https://oleander.dev/
---
