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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Graylog provides a REST API for managing log data, streams, dashboards, alerts, users, and system configuration. The API is browseable via the bundled API Browser at /api/api-browser/.
  name: Graylog REST API
  slug: graylog
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/graylog/plans/graylog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/graylog-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/graylog/rate-limits/graylog-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/graylog-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/graylog/finops/graylog-finops.yml
  title: ''
  type: FinOps
  url: finops/graylog-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Graylog2/graylog2-server/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Graylog2/graylog2-server/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Graylog2/graylog2-server/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Graylog2/graylog2-server/blob/master/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/graylog/security/graylog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graylog-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/graylog
- group: company
  title: ''
  type: Website
  url: https://graylog.org
- group: docs
  title: ''
  type: Documentation
  url: https://go2docs.graylog.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Graylog2
- group: company
  title: ''
  type: Blog
  url: https://graylog.org/post/
- group: build
  title: ''
  type: Integrations
  url: https://graylog.org/partners/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/Graylog2/graylog-mcp-registry
- group: agent
  title: ''
  type: LlmsText
  url: https://graylog.org/llms.txt
created: '2026-03-25'
description: Graylog is an open source log management platform for collecting, indexing, and analyzing log data with alerting and dashboard capabilities.
finops:
- has_sources: false
  method: generated
  name: Graylog Finops
  primary_unit: request
  service_category: API
  slug: graylog-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/graylog.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Graylog
nav: Providers
network: true
overview: 'Graylog is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logging, Observability, Log Management, and SIEM.


  Graylog''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Graylog Plans Pricing
  plan_count: 3
  slug: graylog-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Graylog Rate Limits
  slug: graylog-rate-limits
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 11.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.0
    operational_transparency: 21.4
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graylog/graylog-2026-06-20T182348.png
security:
- kind: domain-security
  name: Graylog Domain Security
  slug: graylog-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: graylog
tags:
- Logging
- Observability
- Log Management
- SIEM
website: https://graylog.org
---
