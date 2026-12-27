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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Steep provides an analytics API documented at https://help.steep.app/api/reference. The docs describe endpoints for data ingestion, querying, and dashboard management.
  name: Steep API
  slug: steep-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/steep-app/vendors/steep-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/steep-app-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.steep.app/setup-and-manage/modules
- group: agent
  href: https://artifacts.apis.io/steep-app/llms/steep-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/steep-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/steep-app/mcp/steep-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/steep-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/steep-app/well-known/steep-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/steep-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/steep-app/hosts/steep-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/steep-app-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.steep.app/
- group: auth
  title: ''
  type: Security
  url: https://steep.app/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.steep.app/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://steep.app/changelog
- group: auth
  href: https://artifacts.apis.io/steep-app/security/steep-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/steep-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/steep-app/security/steep-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steep-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://steep.app/
- group: docs
  title: ''
  type: Documentation
  url: https://help.steep.app/
- group: docs
  title: ''
  type: APIReference
  url: https://help.steep.app/api
- group: operate
  title: ''
  type: Support
  url: https://steep.app/support
- group: company
  title: ''
  type: Blog
  url: https://steep.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://steep.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://steep.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://steep.app/dpa
created: '2026-11-26'
description: Steep Analytics provides an AI‑powered analytics platform that enables businesses to ingest, explore, and visualize data with zero‑code dashboards and automated insights. The service offers a semantic data layer, real‑time querying, and integrations for data sources, helping teams accelerate decision‑making while reducing operational chaos. Based in Stockholm, Sweden, Steep focuses on delivering scalable analytics for enterprises and developers.
image: https://steep.app/images/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at help.steep.app.
  name: Steep Analytics MCP Server
  slug: steep-app-mcp-yml
modified: '2026-11-26'
name: Steep Analytics
nav: Providers
network: true
overview: 'Steep Analytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Analytics, Data Platform, Software-as-a-Service, Stockholm, and Enterprise.


  Steep Analytics'' developer surface includes getting-started guide, changelog, documentation, API reference, support, engineering blog, pricing, and 13 more developer resources.'
random_paper: 31
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 26.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 76.7
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Steep Analytics Domain Security
  slug: steep-app-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Steep Analytics Vulnerability Disclosure
  slug: steep-app-vulnerability-disclosure
  summary_line: no policy recorded
slug: steep-app
tags:
- AI Analytics
- Data Platform
- Software-as-a-Service
- Stockholm
- Enterprise
website: https://steep.app/
---
