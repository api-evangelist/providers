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
    pagination_ratio: na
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
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: PeopleForce Agentic Access
  operation_count: 15
  slug: peopleforce-agentic-access
  summary_line: 15 operations · 4 acting
api_count: 1
apis:
- baseURL: https://app.peopleforce.io/api/public/v2
  baseurl_source: declared
  description: Recruitment candidate management.
  name: PeopleForce Candidates API
  slug: peopleforce-candidates-api
- baseURL: https://app.peopleforce.io/api/public/v2
  baseurl_source: declared
  description: Departments within the organization.
  name: PeopleForce Departments API
  slug: peopleforce-departments-api
- baseURL: https://app.peopleforce.io/api/public/v2
  baseurl_source: declared
  description: Divisions within the organization.
  name: PeopleForce Divisions API
  slug: peopleforce-divisions-api
- baseURL: https://app.peopleforce.io/api/public/v2
  baseurl_source: declared
  description: Employee profiles, positions, and compensation.
  name: PeopleForce Employees API
  slug: peopleforce-employees-api
- baseURL: https://app.peopleforce.io/api/public/v2
  baseurl_source: declared
  description: Time off and leave management.
  name: PeopleForce Leave Requests API
  slug: peopleforce-leave-requests-api
- baseURL: https://app.peopleforce.io/api/public/v2
  baseurl_source: declared
  description: Job positions.
  name: PeopleForce Positions API
  slug: peopleforce-positions-api
- baseURL: https://app.peopleforce.io/api/public/v2
  baseurl_source: declared
  description: Open positions and vacancies.
  name: PeopleForce Vacancies API
  slug: peopleforce-vacancies-api
artifact_total: 23
collections:
- collection_type: open
  name: PeopleForce Candidates API
  slug: open-peopleforce-candidates-api
- collection_type: open
  name: PeopleForce Candidates Departments API
  slug: open-peopleforce-departments-api
- collection_type: open
  name: PeopleForce Candidates Divisions API
  slug: open-peopleforce-divisions-api
- collection_type: open
  name: PeopleForce Candidates Employees API
  slug: open-peopleforce-employees-api
- collection_type: open
  name: PeopleForce Candidates Leave Requests API
  slug: open-peopleforce-leave-requests-api
- collection_type: open
  name: PeopleForce Candidates Positions API
  slug: open-peopleforce-positions-api
- collection_type: open
  name: PeopleForce Candidates Vacancies API
  slug: open-peopleforce-vacancies-api
- collection_type: open
  name: PeopleForce API
  slug: open-peopleforce
common:
- group: commercial
  href: https://artifacts.apis.io/peopleforce/plans/peopleforce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peopleforce-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/peopleforce/rate-limits/peopleforce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peopleforce-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/peopleforce/finops/peopleforce-finops.yml
  title: ''
  type: FinOps
  url: finops/peopleforce-finops.yml
- group: other
  href: https://artifacts.apis.io/peopleforce/capabilities/peopleforce-capability-edges.yml
  title: PeopleForce Business Capability Map
  type: CapabilityMap
  url: capabilities/peopleforce-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://peopleforce.io
- group: agent
  href: https://artifacts.apis.io/peopleforce/agentic-access/peopleforce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peopleforce-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/peopleforce/security/peopleforce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peopleforce-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/peopleforce/authentication/peopleforce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peopleforce-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://peopleforce.io/blog
created: '2025-02-08'
description: PeopleForce is an HR platform whose REST API allows retrieving information about HR entities such as employees, candidates, vacancies, leave requests, departments, divisions, and positions, and performing actions on them.
finops:
- has_sources: false
  method: generated
  name: PeopleForce Finops
  primary_unit: request
  service_category: API
  slug: peopleforce-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/peopleforce.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.peopleforce.io over HTTP.
  name: PeopleForce MCP Server
  slug: peopleforce
modified: '2026-09-16'
name: PeopleForce
nav: Providers
network: true
overview: 'PeopleForce publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Candidates API, Departments API, Divisions API, and 4 more. Tagged areas include Human Resources, Recruiting, and Employees.


  The PeopleForce catalog on APIs.io includes 1 Spectral governance ruleset.


  PeopleForce''s developer surface includes authentication, engineering blog, and 7 more developer resources.'
plans:
- name: PeopleForce Plans Pricing
  plan_count: 3
  slug: peopleforce-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: PeopleForce Rate Limits
  slug: peopleforce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: PeopleForce API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: peopleforce-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.8
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.52
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 30.2
    discoverability: 66.7
    operational_transparency: 7.1
  previous_composite: 26.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/peopleforce/peopleforce-2026-06-20T191548.png
security:
- kind: authentication
  name: PeopleForce Authentication
  slug: peopleforce-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PeopleForce Domain Security
  slug: peopleforce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: peopleforce
tags:
- Human Resources
- Recruiting
- Employees
website: https://peopleforce.io
---
