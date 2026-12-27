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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Plane Agentic Access
  operation_count: 48
  slug: plane-so-agentic-access
  summary_line: 48 operations · 29 acting
api_count: 1
apis:
- baseURL: https://api.plane.so/api/v1
  baseurl_source: declared
  description: The Cycle Work Items API from Plane — 3 operation(s) for cycle work items.
  name: Plane Cycle Work Items API
  slug: plane-so-cycle-work-items-api
- baseURL: https://api.plane.so/api/v1
  baseurl_source: declared
  description: The Cycles API from Plane — 2 operation(s) for cycles.
  name: Plane Cycles API
  slug: plane-so-cycles-api
- baseURL: https://api.plane.so/api/v1
  baseurl_source: declared
  description: The Labels API from Plane — 2 operation(s) for labels.
  name: Plane Labels API
  slug: plane-so-labels-api
- baseURL: https://api.plane.so/api/v1
  baseurl_source: declared
  description: The Members API from Plane — 1 operation(s) for members.
  name: Plane Members API
  slug: plane-so-members-api
- baseURL: https://api.plane.so/api/v1
  baseurl_source: declared
  description: The Module Work Items API from Plane — 2 operation(s) for module work items.
  name: Plane Module Work Items API
  slug: plane-so-module-work-items-api
- baseURL: https://api.plane.so/api/v1
  baseurl_source: declared
  description: The Modules API from Plane — 2 operation(s) for modules.
  name: Plane Modules API
  slug: plane-so-modules-api
- baseURL: https://api.plane.so/api/v1
  baseurl_source: declared
  description: The Projects API from Plane — 2 operation(s) for projects.
  name: Plane Projects API
  slug: plane-so-projects-api
- baseURL: https://api.plane.so/api/v1
  baseurl_source: declared
  description: The States API from Plane — 2 operation(s) for states.
  name: Plane States API
  slug: plane-so-states-api
- baseURL: https://api.plane.so/api/v1
  baseurl_source: declared
  description: The Work Item Comments API from Plane — 2 operation(s) for work item comments.
  name: Plane Work Item Comments API
  slug: plane-so-work-item-comments-api
- baseURL: https://api.plane.so/api/v1
  baseurl_source: declared
  description: The Work Item Links API from Plane — 2 operation(s) for work item links.
  name: Plane Work Item Links API
  slug: plane-so-work-item-links-api
- baseURL: https://api.plane.so/api/v1
  baseurl_source: declared
  description: The Work Items API from Plane — 2 operation(s) for work items.
  name: Plane Work Items API
  slug: plane-so-work-items-api
artifact_total: 32
collections:
- collection_type: open
  name: Plane Cycle Work Items API
  slug: open-plane-so-cycle-work-items-api
- collection_type: open
  name: Plane Cycle Work Items Cycles API
  slug: open-plane-so-cycles-api
- collection_type: open
  name: Plane Cycle Work Items Labels API
  slug: open-plane-so-labels-api
- collection_type: open
  name: Plane Cycle Work Items Members API
  slug: open-plane-so-members-api
- collection_type: open
  name: Plane Cycle Work Items Module Work Items API
  slug: open-plane-so-module-work-items-api
- collection_type: open
  name: Plane Cycle Work Items Modules API
  slug: open-plane-so-modules-api
- collection_type: open
  name: Plane Cycle Work Items Projects API
  slug: open-plane-so-projects-api
- collection_type: open
  name: Plane Cycle Work Items States API
  slug: open-plane-so-states-api
- collection_type: open
  name: Plane Cycle Work Items Work Item Comments API
  slug: open-plane-so-work-item-comments-api
- collection_type: open
  name: Plane Cycle Work Items Work Item Links API
  slug: open-plane-so-work-item-links-api
- collection_type: open
  name: Plane Cycle Work Items API
  slug: open-plane-so-work-items-api
- collection_type: open
  name: Plane API
  slug: open-plane-so
common:
- group: other
  href: https://artifacts.apis.io/plane-so/capabilities/plane-so-capability-edges.yml
  title: Plane Business Capability Map
  type: CapabilityMap
  url: capabilities/plane-so-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/plane-so/agentic-access/plane-so-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plane-so-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/plane-so/security/plane-so-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plane-so-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/plane-so/security/plane-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plane-so-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/plane-so/authentication/plane-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plane-so-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/makeplane
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/planepowers
- group: company
  title: ''
  type: Website
  url: https://plane.so
- group: docs
  title: ''
  type: Documentation
  url: https://developers.plane.so
- group: commercial
  href: https://artifacts.apis.io/plane-so/plans/plane-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plane-so-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/plane-so/rate-limits/plane-so-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plane-so-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/plane-so/finops/plane-so-finops.yml
  title: ''
  type: FinOps
  url: finops/plane-so-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://plane.so/blog
created: '2026-06-21'
description: Plane is an open-source project and product management tool for planning, tracking, and shipping work across workspaces, projects, cycles, and modules. It is available as a self-hosted Community Edition (AGPL v3.0) and as Plane Cloud, and exposes a REST API at https://api.plane.so/api/v1 secured with an X-API-Key header for managing projects, work items, cycles, modules, states, labels, and members.
finops:
- has_sources: true
  method: generated
  name: Plane Finops
  primary_unit: ''
  service_category: Developer Tools and Productivity
  slug: plane-so-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plane-so.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.plane.so over HTTP.
  name: Plane MCP Server
  slug: plane-so
modified: '2026-06-21'
name: Plane
nav: Providers
network: true
overview: 'Plane publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Cycle Work Items API, Cycles API, Labels API, and 8 more. Tagged areas include Project Management, Issue Tracking, Work Management, Open Source, and Productivity.


  The Plane catalog on APIs.io includes 1 Spectral governance ruleset.


  Plane''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Plane Plans Pricing
  plan_count: 6
  slug: plane-so-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Plane Rate Limits
  slug: plane-so-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Plane API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: plane-so-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.44
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 31.4
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/plane-so/plane-so-2026-09-02T151412.png
security:
- kind: authentication
  name: Plane Authentication
  slug: plane-so-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Plane Domain Security
  slug: plane-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Plane Trust Center
  slug: plane-so-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: plane-so
tags:
- Project Management
- Issue Tracking
- Work Management
- Open Source
- Productivity
website: https://plane.so
---
