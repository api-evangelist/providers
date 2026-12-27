---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sherloqdata.io/
- group: commercial
  href: https://artifacts.apis.io/sherloq/plans/sherloq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sherloq-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sherloq/hosts/sherloq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sherloq-hosts.yml
- group: build
  href: https://artifacts.apis.io/sherloq/integrations/sherloq-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sherloq-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sherloq/vendors/sherloq-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sherloq-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://sherloqdata.io/
- group: auth
  href: https://artifacts.apis.io/sherloq/security/sherloq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sherloq-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://sherloqdata.io/blog.html
- group: commercial
  title: ''
  type: Pricing
  url: https://sherloqdata.io/pricing.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sherloqdata
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sherloqdata
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sherloqdata
coverage:
  checked: '2026-12-23'
  detail: Sherloq sells an AI SQL plugin for JetBrains IDEs and Chrome with no public API, OpenAPI, MCP server or SDK; its linked docs host docs.sherloqdata.io does not resolve in DNS and its GitHub org sherloqdata has no public repositories.
  evidence:
  - status: 200
    url: https://sherloqdata.io/
  - status: 200
    url: https://sherloqdata.io/pricing.html
  - status: 0
    url: https://docs.sherloqdata.io/introduction
  - status: 200
    url: https://api.github.com/orgs/sherloqdata/repos
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sherloq (YC W23), based in Tel Aviv, builds an AI data agent for SQL that runs as a plugin directly inside the user's SQL editor. It lets analysts and data teams save, version, organize and share queries in a team SQL repository with folder permissions, and feeds that repository to an AI SQL chat that generates context-aware SQL, fixes syntax, extracts logic and filters, and finds tables and fields. Sherloq ships a JetBrains IDE plugin and a Chrome extension plus free web tools (SQL syntax validator, formatter, ERD visualizer); it publishes no public developer API.
image: https://sherloqdata.io/assets/img/q5CVxrjgb4XazKMK7YnRiKvbWA.png
layout: provider
modified: '2026-12-23'
name: Sherloq
nav: Providers
network: true
overview: 'Sherloq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SQL, Artificial Intelligence, Data Analytics, and Developer Tools.


  Sherloq''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Sherloq Plans Pricing
  plan_count: 3
  slug: sherloq-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sherloq Domain Security
  slug: sherloq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sherloq
tags:
- Company
- SQL
- Artificial Intelligence
- Data Analytics
- Developer Tools
- Query Management
- IDE Plugins
website: https://sherloqdata.io/
---
