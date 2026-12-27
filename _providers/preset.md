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
    agent_skills: verified
    agentic_access: derived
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Preset Agentic Access
  operation_count: 21
  slug: preset-agentic-access
  summary_line: 21 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.app.preset.io/v1
  baseurl_source: declared
  description: The Authentication API from Preset — 1 operation(s) for authentication.
  name: Preset Authentication API
  slug: preset-authentication-api
- baseURL: https://api.app.preset.io/v1
  baseurl_source: declared
  description: The Charts API from Preset — 3 operation(s) for charts.
  name: Preset Charts API
  slug: preset-charts-api
- baseURL: https://api.app.preset.io/v1
  baseurl_source: declared
  description: The Dashboards API from Preset — 2 operation(s) for dashboards.
  name: Preset Dashboards API
  slug: preset-dashboards-api
- baseURL: https://api.app.preset.io/v1
  baseurl_source: declared
  description: The Databases API from Preset — 2 operation(s) for databases.
  name: Preset Databases API
  slug: preset-databases-api
- baseURL: https://api.app.preset.io/v1
  baseurl_source: declared
  description: The Datasets API from Preset — 2 operation(s) for datasets.
  name: Preset Datasets API
  slug: preset-datasets-api
- baseURL: https://api.app.preset.io/v1
  baseurl_source: declared
  description: The SQL Lab API from Preset — 1 operation(s) for sql lab.
  name: Preset SQL Lab API
  slug: preset-sql-lab-api
- baseURL: https://api.app.preset.io/v1
  baseurl_source: declared
  description: The Teams API from Preset — 1 operation(s) for teams.
  name: Preset Teams API
  slug: preset-teams-api
- baseURL: https://api.app.preset.io/v1
  baseurl_source: declared
  description: The Workspaces API from Preset — 2 operation(s) for workspaces.
  name: Preset Workspaces API
  slug: preset-workspaces-api
artifact_total: 24
collections:
- collection_type: open
  name: Preset Authentication API
  slug: open-preset-authentication-api
- collection_type: open
  name: Preset Authentication Charts API
  slug: open-preset-charts-api
- collection_type: open
  name: Preset Authentication Dashboards API
  slug: open-preset-dashboards-api
- collection_type: open
  name: Preset Authentication Databases API
  slug: open-preset-databases-api
- collection_type: open
  name: Preset Authentication Datasets API
  slug: open-preset-datasets-api
- collection_type: open
  name: Preset Authentication SQL Lab API
  slug: open-preset-sql-lab-api
- collection_type: open
  name: Preset Authentication Teams API
  slug: open-preset-teams-api
- collection_type: open
  name: Preset Authentication Workspaces API
  slug: open-preset-workspaces-api
- collection_type: open
  name: Preset API
  slug: open-preset
common:
- group: company
  title: ''
  type: Blog
  url: https://preset.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://preset.io/rss.xml
- group: other
  href: https://artifacts.apis.io/preset/capabilities/preset-capability-edges.yml
  title: Preset Business Capability Map
  type: CapabilityMap
  url: capabilities/preset-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/preset/agentic-access/preset-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/preset-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/preset/security/preset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preset-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/preset/authentication/preset-authentication.yml
  title: ''
  type: Authentication
  url: authentication/preset-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/preset-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/preset-data
- group: company
  title: ''
  type: Website
  url: https://www.preset.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.preset.io
- group: commercial
  href: https://artifacts.apis.io/preset/plans/preset-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/preset-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/preset/rate-limits/preset-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/preset-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/preset/finops/preset-finops.yml
  title: ''
  type: FinOps
  url: finops/preset-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/preset-io/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/preset-io/agor
created: '2026-06-20'
description: Preset is a managed cloud BI and analytics platform powered by Apache Superset. Its REST API combines a Preset Manager surface (authentication, teams, workspaces, users, guest tokens) at https://api.app.preset.io with a per-workspace proxy to the underlying Superset REST API for charts, dashboards, datasets, databases, and SQL Lab.
finops:
- has_sources: true
  method: generated
  name: Preset Finops
  primary_unit: ''
  service_category: Analytics and Business Intelligence
  slug: preset-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/preset.png
layout: provider
modified: '2026-10-06'
name: Preset
nav: Providers
network: true
overview: 'Preset publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Charts API, Dashboards API, and 5 more. Tagged areas include Business Intelligence, Analytics, Superset, Dashboards, and Data Visualization.


  The Preset catalog on APIs.io includes 1 Spectral governance ruleset.


  Preset''s developer surface includes engineering blog, authentication, documentation, and 12 more developer resources.'
plans:
- name: Preset Plans Pricing
  plan_count: 3
  slug: preset-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Preset Rate Limits
  slug: preset-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Preset API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 5
  slug: preset-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.01
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 49.3
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/preset/preset-2026-06-20T192138.png
security:
- kind: authentication
  name: Preset Authentication
  slug: preset-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Preset Domain Security
  slug: preset-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: preset
tags:
- Business Intelligence
- Analytics
- Superset
- Dashboards
- Data Visualization
website: https://www.preset.io
---
