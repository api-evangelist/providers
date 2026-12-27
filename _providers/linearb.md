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
    agent_skills: partial
    agentic_access: derived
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: LinearB Agentic Access
  operation_count: 19
  slug: linearb-agentic-access
  summary_line: 19 operations · 13 acting
api_count: 1
apis:
- baseURL: https://public-api.linearb.io/api/v1
  baseurl_source: declared
  description: The Deployments API from LinearB — 1 operation(s) for deployments.
  name: LinearB Deployments API
  slug: linearb-deployments-api
- baseURL: https://public-api.linearb.io/api/v1
  baseurl_source: declared
  description: The Incidents API from LinearB — 2 operation(s) for incidents.
  name: LinearB Incidents API
  slug: linearb-incidents-api
- baseURL: https://public-api.linearb.io/api/v1
  baseurl_source: declared
  description: The Measurements API from LinearB — 2 operation(s) for measurements.
  name: LinearB Measurements API
  slug: linearb-measurements-api
- baseURL: https://public-api.linearb.io/api/v1
  baseurl_source: declared
  description: The Services API from LinearB — 2 operation(s) for services.
  name: LinearB Services API
  slug: linearb-services-api
- baseURL: https://public-api.linearb.io/api/v1
  baseurl_source: declared
  description: The Teams API from LinearB — 4 operation(s) for teams.
  name: LinearB Teams API
  slug: linearb-teams-api
artifact_total: 20
collections:
- collection_type: open
  name: LinearB Public Deployments API
  slug: open-linearb-deployments-api
- collection_type: open
  name: LinearB Public Deployments Incidents API
  slug: open-linearb-incidents-api
- collection_type: open
  name: LinearB Public Deployments Measurements API
  slug: open-linearb-measurements-api
- collection_type: open
  name: LinearB Public Deployments Services API
  slug: open-linearb-services-api
- collection_type: open
  name: LinearB Public Deployments Teams API
  slug: open-linearb-teams-api
- collection_type: open
  name: LinearB Public API
  slug: open-linearb
common:
- group: company
  title: ''
  type: Blog
  url: https://linearb.io/blog
- group: other
  href: https://artifacts.apis.io/linearb/capabilities/linearb-capability-edges.yml
  title: LinearB Business Capability Map
  type: CapabilityMap
  url: capabilities/linearb-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/linearb/agentic-access/linearb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linearb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/linearb/security/linearb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/linearb-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/linearb/security/linearb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linearb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/linearb/authentication/linearb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linearb-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/linear-b
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/linearb
- group: company
  title: ''
  type: Website
  url: https://linearb.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.linearb.io/api-overview/
- group: commercial
  href: https://artifacts.apis.io/linearb/plans/linearb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linearb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/linearb/rate-limits/linearb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linearb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linearb/finops/linearb-finops.yml
  title: ''
  type: FinOps
  url: finops/linearb-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/linear-b/agent-plugins
created: '2026-06-21'
description: LinearB is a software engineering intelligence (SEI) and developer productivity platform that correlates Git, CI/CD, project management, and incident data into DORA and engineering metrics. The LinearB REST API lets teams report deployments, push incidents, export measurements, and manage teams and services programmatically.
finops:
- has_sources: true
  method: generated
  name: LinearB Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: linearb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/linearb.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.linearb.io over HTTP.
  name: LinearB MCP Server
  slug: linearb
modified: '2026-10-06'
name: LinearB
nav: Providers
network: true
overview: 'LinearB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Deployments API, Incidents API, Measurements API, and 2 more. Tagged areas include Engineering Analytics, SEI, Developer Productivity, DORA Metrics, and DevOps.


  The LinearB catalog on APIs.io includes 1 Spectral governance ruleset.


  LinearB''s developer surface includes engineering blog, authentication, documentation, and 11 more developer resources.'
plans:
- name: LinearB Plans Pricing
  plan_count: 3
  slug: linearb-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: LinearB Rate Limits
  slug: linearb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: LinearB API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: linearb-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.88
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
    contract_quality: 54.1
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 32.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/linearb/linearb-2026-07-25T225235.png
security:
- kind: authentication
  name: LinearB Authentication
  slug: linearb-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LinearB Domain Security
  slug: linearb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LinearB Trust Center
  slug: linearb-trust-center
  summary_line: SOC 2, ISO 27001
slug: linearb
tags:
- Engineering Analytics
- SEI
- Developer Productivity
- DORA Metrics
- DevOps
website: https://linearb.io/
---
