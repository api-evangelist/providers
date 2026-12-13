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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: API reference for LaraPlugins.io, providing endpoints for plugin data and health scores.
  name: LaraPlugins API
  slug: laraplugins-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/laraplugins-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/laraplugins-io/mcp/laraplugins-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/laraplugins-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/laraplugins-io/hosts/laraplugins-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/laraplugins-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/laraplugins-io/vendors/laraplugins-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/laraplugins-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/laraplugins-io/packages/laraplugins-io-packages.yml
  title: ''
  type: SDKs
  url: packages/laraplugins-io-packages.yml
- group: build
  href: https://artifacts.apis.io/laraplugins-io/packages/laraplugins-io-packages.yml
  title: ''
  type: Packages
  url: packages/laraplugins-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://laraplugins.io/security/advisories
- group: start
  title: ''
  type: Login
  url: https://laraplugins.io/artisan_panel/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LaraPlugins
- group: auth
  href: https://artifacts.apis.io/laraplugins-io/security/laraplugins-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laraplugins-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://laraplugins.io/
- group: docs
  title: ''
  type: Documentation
  url: https://laraplugins.io/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://laraplugins.io/api-docs
- group: company
  title: ''
  type: Blog
  url: https://laraplugins.io/blog
- group: agent
  title: ''
  type: LLMS
  url: https://laraplugins.io/llms.txt
- group: docs
  title: ''
  type: OpenAPI
  url: https://laraplugins.io/open
coverage:
  checked: '2026-11-15'
  detail: Developer reference pages return Cloudflare captcha HTML, preventing access to machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://laraplugins.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: LaraPlugins.io is an unofficial community‑driven directory that scores Laravel packages on health, compatibility, and vendor reputation. It provides AI‑native MCP access for agents, lists healthy plugins, offers advisories, and supplies open data via API endpoints. The platform is ad‑free, independent, and aims to help developers choose trustworthy Laravel plugins quickly.
image: https://laraplugins.io/og/home
layout: provider
mcp_servers:
- description: Remote MCP server at laraplugins.io.
  name: LaraPlugins.io MCP Server
  slug: laraplugins-io-mcp-yml
modified: '2026-11-14'
name: LaraPlugins.io
nav: Providers
network: true
overview: 'LaraPlugins.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Laravel, Packages, Directory, Health Score, and Open Data.


  LaraPlugins.io''s developer surface includes documentation, API reference, engineering blog, and 13 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 13.3
      score: 5.9
      weight: 0.15
    base: 16.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.25
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 60.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/laraplugins-io/laraplugins-io-2026-12-08T223935.png
security:
- kind: domain-security
  name: LaraPlugins.io Domain Security
  slug: laraplugins-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: laraplugins-io
tags:
- Laravel
- Packages
- Directory
- Health Score
- Open Data
website: https://laraplugins.io/
---
