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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API documented by JuliaHub for registering Julia packages into a registry on a JuliaHub instance from CI pipelines (check configuration status, check authorization, submit a registration, poll it
  name: JuliaHub Registrator API
  slug: juliahub-registrator-api
- description: 'REST API documented by JuliaHub for starting and monitoring registry synchronization cycles on a JuliaHub instance (start a sync for all due or named registries, read sync status for every registry), '
  name: JuliaHub Registry Sync API
  slug: juliahub-registry-sync-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/juliacomputing-com/rate-limits/juliacomputing-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/juliacomputing-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/juliacomputing-com/plans/juliacomputing-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/juliacomputing-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/juliacomputing-com/cli/juliacomputing-com-cli.yml
  title: ''
  type: CLI
  url: cli/juliacomputing-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/juliacomputing-com/changelog/juliacomputing-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/juliacomputing-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/juliacomputing-com/conventions/juliacomputing-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/juliacomputing-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/juliacomputing-com/authentication/juliacomputing-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/juliacomputing-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/juliacomputing-com/lifecycle/juliacomputing-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/juliacomputing-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/juliacomputing-com/errors/juliacomputing-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/juliacomputing-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/juliacomputing-com/conformance/juliacomputing-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/juliacomputing-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/juliacomputing-com/mcp/juliacomputing-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/juliacomputing-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/juliacomputing-com/hosts/juliacomputing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/juliacomputing-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/juliacomputing-com/integrations/juliacomputing-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/juliacomputing-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/juliacomputing-com/vendors/juliacomputing-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/juliacomputing-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/juliacomputing-com/packages/juliacomputing-com-packages.yml
  title: ''
  type: SDKs
  url: packages/juliacomputing-com-packages.yml
- group: build
  href: https://artifacts.apis.io/juliacomputing-com/packages/juliacomputing-com-packages.yml
  title: ''
  type: Packages
  url: packages/juliacomputing-com-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://juliacomputing.com/media/releases
- group: auth
  href: https://artifacts.apis.io/juliacomputing-com/security/juliacomputing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juliacomputing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://juliacomputing.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.juliahub.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.juliahub.com/juliahub-jl/stable/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://juliahub.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://juliahub.com/company/media
- group: operate
  title: ''
  type: PressReleases
  url: https://juliahub.com/company/media/press-releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JuliaComputing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://juliahub.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://juliacomputing.com/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/juliahub
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/JuliaHub_Inc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@JuliaHubInc
created: '2026-12-17'
description: Julia Computing, Inc. is the company founded by the creators of the Julia programming language, now operating under the JuliaHub brand (its own site is titled "JuliaHub - Julia Computing"). Its stated mission is to create and deliver products that make Julia easy to use, easy to deploy and easy to scale. Products include the JuliaHub cloud platform for running and scaling Julia workloads, JuliaSim for modeling and simulation, Pumas for pharmaceutical modeling, and JuliaSure, alongside training and services for pharma, banking and finance, energy, medicine and government. It operates out of Boston, London and Bangalore and is backed by General Catalyst.
image: https://juliacomputing.com/assets/new/img/common/juliacomputing_hd_logo.png
layout: provider
mcp_servers:
- description: JuliaHub (Julia Computing, Inc.) announced that its Dyad Studio VS Code extension (v1.0.0, Sep 25, 2025) ships a native Model Context Protocol server for AI/LLM agents such as Cursor and GitHub Copilo
  name: Dyad Studio MCP Server
  slug: dyad-studio-mcp-server
modified: '2026-12-17'
name: Julia Computing
nav: Providers
network: true
overview: 'Julia Computing is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Julia, Programming Language, Scientific Computing, and Modeling and Simulation.


  Julia Computing''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, YouTube channel, and 22 more developer resources.'
plans:
- name: Julia Computing Plans Pricing
  plan_count: 5
  slug: juliacomputing-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Julia Computing Rate Limits
  slug: juliacomputing-com-rate-limits
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 31.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.52
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.2
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 58.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Julia Computing Authentication
  slug: juliacomputing-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Julia Computing Domain Security
  slug: juliacomputing-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: juliacomputing-com
tags:
- Company
- Julia
- Programming Language
- Scientific Computing
- Modeling and Simulation
- Cloud Computing
- Pharmaceuticals
website: https://juliacomputing.com/
---
