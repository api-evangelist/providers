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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: false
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
  score: 23.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Workiz Agentic Access
  operation_count: 15
  slug: workiz-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.workiz.com/api/v1
  baseurl_source: declared
  description: Work orders - the core scheduling and dispatch entity in Workiz.
  name: Workiz Jobs API
  slug: workiz-jobs-api
- baseURL: https://api.workiz.com/api/v1
  baseurl_source: declared
  description: Prospective work that can be converted into jobs.
  name: Workiz Leads API
  slug: workiz-leads-api
- baseURL: https://api.workiz.com/api/v1
  baseurl_source: declared
  description: Payments recorded against a job.
  name: Workiz Payments API
  slug: workiz-payments-api
- baseURL: https://api.workiz.com/api/v1
  baseurl_source: declared
  description: Users - technicians, dispatchers, and office staff.
  name: Workiz Team API
  slug: workiz-team-api
- baseURL: https://api.workiz.com/api/v1
  baseurl_source: declared
  description: Technician time-off records that affect availability.
  name: Workiz Time Off API
  slug: workiz-time-off-api
artifact_total: 17
collections:
- collection_type: open
  name: Workiz Jobs API
  slug: open-workiz-jobs-api
- collection_type: open
  name: Workiz Jobs Leads API
  slug: open-workiz-leads-api
- collection_type: open
  name: Workiz Jobs Payments API
  slug: open-workiz-payments-api
- collection_type: open
  name: Workiz Jobs Team API
  slug: open-workiz-team-api
- collection_type: open
  name: Workiz Jobs Time Off API
  slug: open-workiz-time-off-api
- collection_type: open
  name: Workiz API
  slug: open-workiz
common:
- group: other
  href: https://artifacts.apis.io/workiz/capabilities/workiz-capability-edges.yml
  title: Workiz Business Capability Map
  type: CapabilityMap
  url: capabilities/workiz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/workiz/agentic-access/workiz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workiz-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workiz/security/workiz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workiz-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.workiz.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/workiz
- group: company
  title: ''
  type: Website
  url: https://www.workiz.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.workiz.com/
- group: commercial
  href: https://artifacts.apis.io/workiz/plans/workiz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workiz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/workiz/rate-limits/workiz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workiz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/workiz/finops/workiz-finops.yml
  title: ''
  type: FinOps
  url: finops/workiz-finops.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.workiz.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://workiz.com/.well-known/agent-skills/index.json
created: '2026-07-03'
description: Workiz is field service management (FSM) software for home-service businesses - HVAC, plumbing, electrical, appliance repair, garage doors, locksmiths, carpet cleaning, and similar trades. It combines scheduling and dispatch, a CRM, jobs and leads, estimates and invoicing, payments, and communications (calls, SMS, email) in one platform. Workiz exposes a documented REST API (the Developer API add-on) for reading and writing jobs, leads, team members, time off, and payments, plus outbound webhooks for new-job and new-lead events. All calls are made to https://api.workiz.com/api/v1/ with the account API token embedded in the request path.
finops:
- has_sources: true
  method: generated
  name: Workiz Finops
  primary_unit: ''
  service_category: Business Application Software
  slug: workiz-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workiz.png
layout: provider
modified: '2026-07-03'
name: Workiz
nav: Providers
network: true
overview: 'Workiz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Jobs API, Leads API, Payments API, and 2 more. Tagged areas include Field Service Management, Home Services, Scheduling, Dispatch, and CRM.


  The Workiz catalog on APIs.io includes 1 Spectral governance ruleset.


  Workiz''s developer surface includes engineering blog, documentation, and 10 more developer resources.'
plans:
- name: Workiz Plans Pricing
  plan_count: 4
  slug: workiz-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Workiz Rate Limits
  slug: workiz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Workiz API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: workiz-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.58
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
    contract_quality: 50.8
    developer_ergonomics: 26.0
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 26.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workiz/workiz-2026-09-02T170947.png
security:
- kind: domain-security
  name: Workiz Domain Security
  slug: workiz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: workiz
tags:
- Field Service Management
- Home Services
- Scheduling
- Dispatch
- CRM
- Job
- Invoicing
website: https://www.workiz.com
---
