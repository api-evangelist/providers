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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Httpstat.us Agentic Access
  operation_count: 2
  slug: httpstat-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://httpstat.us
  baseurl_source: spec
  description: The Httpstat API from Httpstat.us — 1 operation(s) for httpstat.
  name: Httpstat.us Httpstat API
  slug: httpstat-httpstat-api
- baseURL: https://httpstat.us
  baseurl_source: spec
  description: The Random API from Httpstat.us — 1 operation(s) for random.
  name: Httpstat.us Random API
  slug: httpstat-random-api
artifact_total: 11
collections:
- collection_type: open
  name: Httpstat API
  slug: open-httpstat-httpstat-api
- collection_type: open
  name: Httpstat Random API
  slug: open-httpstat-random-api
- collection_type: open
  name: httpstat
  slug: open-httpstat
common:
- group: commercial
  href: https://artifacts.apis.io/httpstat/plans/httpstat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/httpstat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/httpstat/rate-limits/httpstat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/httpstat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/httpstat/finops/httpstat-finops.yml
  title: ''
  type: FinOps
  url: finops/httpstat-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Readify/httpstatus/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Readify/httpstatus/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/httpstat/agentic-access/httpstat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/httpstat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/httpstat/security/httpstat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/httpstat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://httpstat.us/
- group: other
  title: ''
  type: Repository
  url: https://github.com/Readify/httpstatus
created: '2024-11-15'
description: httpstat.us is a super simple service for generating different HTTP status codes. It is useful for testing how your own scripts and applications deal with varying HTTP responses, allowing developers to simulate different server response scenarios.
finops:
- has_sources: false
  method: generated
  name: Httpstat.us Finops
  primary_unit: request
  service_category: API
  slug: httpstat-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/httpstat.png
layout: provider
modified: '2026-05-19'
name: Httpstat.us
nav: Providers
network: true
overview: 'Httpstat.us publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Httpstat API and Random API. Tagged areas include HTTP, Status-Codes, Testing, and Developer Tools.


  The Httpstat.us catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: Httpstat.us Plans Pricing
  plan_count: 3
  slug: httpstat-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Httpstat.us Rate Limits
  slug: httpstat-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Httpstat.us API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: httpstat-rules
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: base
      contribution: -2.09
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 20.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.56
  coverage:
    artifact_dirs: 12
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 49.3
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 0.0
  previous_composite: 16.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Httpstat.us Domain Security
  slug: httpstat-domain-security
  summary_line: TLSv1.2
slug: httpstat
tags:
- HTTP
- Status-Codes
- Testing
- Developer Tools
website: https://httpstat.us/
---
