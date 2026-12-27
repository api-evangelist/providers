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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Subtrace CLI traces a backend process's HTTP traffic and publishes it to the Subtrace dashboard. The open-source CLI talks to the Subtrace backend at https://subtrace.dev/api/<Method> using Protoc
  name: Subtrace CLI and Tunnel Protocol
  slug: subtrace-cli
- description: Remote Model Context Protocol server, hosted with the Subtrace documentation, that lets an agent search and read the Subtrace docs and submit page feedback. No authentication is required.
  name: Subtrace Docs MCP
  slug: subtrace-docs-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/subtrace/plans/subtrace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/subtrace-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/subtrace/cli/subtrace-cli.yml
  title: ''
  type: CLI
  url: cli/subtrace-cli.yml
- group: operate
  href: https://artifacts.apis.io/subtrace/changelog/subtrace-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/subtrace-changelog.yml
- group: design
  href: https://artifacts.apis.io/subtrace/conventions/subtrace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/subtrace-conventions.yml
- group: auth
  href: https://artifacts.apis.io/subtrace/authentication/subtrace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/subtrace-authentication.yml
- group: design
  href: https://artifacts.apis.io/subtrace/lifecycle/subtrace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/subtrace-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/subtrace/llms/subtrace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/subtrace-llms.txt
- group: other
  href: https://artifacts.apis.io/subtrace/a2a/subtrace-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/subtrace-a2a.yml
- group: agent
  href: https://artifacts.apis.io/subtrace/well-known/subtrace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/subtrace-well-known.yml
- group: other
  href: https://artifacts.apis.io/subtrace/hosts/subtrace-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/subtrace-hosts.yml
- group: build
  href: https://artifacts.apis.io/subtrace/integrations/subtrace-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/subtrace-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/subtrace/vendors/subtrace-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/subtrace-vendors.yml
- group: build
  href: https://artifacts.apis.io/subtrace/packages/subtrace-packages.yml
  title: ''
  type: SDKs
  url: packages/subtrace-packages.yml
- group: build
  href: https://artifacts.apis.io/subtrace/packages/subtrace-packages.yml
  title: ''
  type: Packages
  url: packages/subtrace-packages.yml
- group: auth
  href: https://artifacts.apis.io/subtrace/security/subtrace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/subtrace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://subtrace.dev
- group: docs
  title: ''
  type: Documentation
  url: https://subtrace.dev/docs/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://subtrace.dev/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://subtrace.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://subtrace.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/subtrace
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/subtrace/subtrace
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/subtrace/subtrace/releases
- group: commercial
  title: ''
  type: TermsOfService
  url: https://subtrace.dev/terms
- group: start
  title: ''
  type: SignUp
  url: https://subtrace.dev/login
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/SRjgsGdeAT
- group: company
  title: ''
  type: Twitter
  url: https://x.com/subtrace_dev
- group: other
  title: ''
  type: CaseStudies
  url: https://subtrace.dev/customers/trieve
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://subtrace.dev/terms
- group: operate
  title: ''
  type: IncidentNotification
  url: https://subtrace.dev/terms
created: '2026-12-23'
description: 'Subtrace, Inc. (Y Combinator) builds Subtrace, an open-source (BSD-3-Clause) network inspector for backends: wrapping a process with `subtrace run` captures every inbound and outbound HTTP request with no code changes and streams it to a hosted dashboard built on ClickHouse, with request replay, per-request latency breakdowns and HAR export. It runs on Docker, Kubernetes, ECS, EKS, Cloudflare Workers, Vercel, Fly.io and more, and is priced in Free, Team, Scale and Enterprise tiers. Subtrace publishes a CLI and Protocol Buffer message definitions but no public REST API.'
layout: provider
mcp_servers:
- description: Remote MCP server at subtrace.dev; 3 tools listed.
  name: Subtrace Docs MCP
  slug: subtrace-docs-mcp
modified: '2026-12-24'
name: Subtrace
nav: Providers
network: true
overview: 'Subtrace is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Observability, Network Monitoring, Debugging, and Developer Tools.


  Subtrace''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Subtrace Plans Pricing
  plan_count: 4
  slug: subtrace-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 38.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.16
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 55.8
    discoverability: 71.7
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Subtrace Authentication
  slug: subtrace-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Subtrace Domain Security
  slug: subtrace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: subtrace
tags:
- Company
- Observability
- Network Monitoring
- Debugging
- Developer Tools
- Open Source
- CLI
- HTTP
website: https://subtrace.dev
---
