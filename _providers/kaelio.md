---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    cli: full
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ktx is Kaelio's open-source (Apache 2.0) context layer for data agents. It connects to warehouses and context sources (BigQuery, Snowflake, Postgres, dbt, Looker, Metabase) and exposes governed contex
  name: ktx Context Layer (CLI and MCP server)
  slug: ktx
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/kaelio/plans/kaelio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaelio-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/kaelio/cli/kaelio-cli.yml
  title: ''
  type: CLI
  url: cli/kaelio-cli.yml
- group: operate
  href: https://artifacts.apis.io/kaelio/changelog/kaelio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kaelio-changelog.yml
- group: design
  href: https://artifacts.apis.io/kaelio/conventions/kaelio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kaelio-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kaelio/authentication/kaelio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kaelio-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kaelio.com/
- group: design
  href: https://artifacts.apis.io/kaelio/lifecycle/kaelio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kaelio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kaelio/conformance/kaelio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kaelio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kaelio/llms/kaelio-www-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaelio-www-llms.txt
- group: agent
  href: https://artifacts.apis.io/kaelio/llms/kaelio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaelio-llms.txt
- group: agent
  href: https://artifacts.apis.io/kaelio/well-known/kaelio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaelio-well-known.yml
- group: other
  href: https://artifacts.apis.io/kaelio/hosts/kaelio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaelio-hosts.yml
- group: build
  href: https://artifacts.apis.io/kaelio/integrations/kaelio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kaelio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kaelio/vendors/kaelio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaelio-vendors.yml
- group: build
  href: https://artifacts.apis.io/kaelio/packages/kaelio-packages.yml
  title: ''
  type: SDKs
  url: packages/kaelio-packages.yml
- group: build
  href: https://artifacts.apis.io/kaelio/packages/kaelio-packages.yml
  title: ''
  type: Packages
  url: packages/kaelio-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.kaelio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kaelio.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kaelio.com/ktx/docs/getting-started/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://www.kaelio.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.kaelio.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kaelio.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kaelio
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Kaelio/ktx
- group: auth
  title: ''
  type: Security
  url: https://compliance.kaelio.com/overview
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kaelio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kaelio.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.kaelio.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kaelio-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/KaelioAI
- group: auth
  href: https://artifacts.apis.io/kaelio/security/kaelio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaelio-domain-security.yml
created: '2026-12-17'
description: Kaelio, Inc. (Y Combinator-backed) builds context infrastructure for reliable AI data agents. Its open-source ktx (Apache 2.0) is a context layer that teaches agents how to query a data warehouse accurately by learning metric definitions, joinable columns and business knowledge and writing them as reviewable YAML and Markdown in git. Kaelio also offers ktx Cloud, a hosted version, and managed Data Agents that give business users governed answers, digests and alerts grounded in that context layer.
image: https://www.kaelio.com/icon.svg
layout: provider
mcp_servers:
- description: ''
  name: Kaelio MCP Server
  slug: ktx-mcp
modified: '2026-12-17'
name: Kaelio
nav: Providers
network: true
overview: 'Kaelio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Data Agents, Context Layer, and Semantic Layer.


  Kaelio''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, signup flow, engineering blog, and 24 more developer resources.'
plans:
- name: Kaelio Plans Pricing
  plan_count: 3
  slug: kaelio-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Kaelio Rate Limits
  slug: kaelio-rate-limits
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 15.1
      score: 27.3
      weight: 0.15
    base: 36.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.5
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.3
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 63.3
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Kaelio Authentication
  slug: kaelio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Kaelio Domain Security
  slug: kaelio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kaelio
tags:
- Company
- AI Agents
- Data Agents
- Context Layer
- Semantic Layer
- Data Warehouse
- Open Source
- Analytics
website: https://www.kaelio.com/
---
