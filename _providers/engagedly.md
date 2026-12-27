---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Engagedly Agentic Access
  operation_count: 34
  slug: engagedly-agentic-access
  summary_line: 34 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.engagedly.com/beta/
  baseurl_source: declared
  description: Access praise and recognition activities
  name: Engagedly Activities API
  slug: engagedly-activities-api
- baseURL: https://api.engagedly.com/beta/
  baseurl_source: declared
  description: Handle business unit operations
  name: Engagedly Businesses API
  slug: engagedly-businesses-api
- baseURL: https://api.engagedly.com/beta/
  baseurl_source: declared
  description: Create and manage organizational departments
  name: Engagedly Departments API
  slug: engagedly-departments-api
- baseURL: https://api.engagedly.com/beta/
  baseurl_source: declared
  description: Define and manage job roles
  name: Engagedly Job Titles API
  slug: engagedly-job-titles-api
- baseURL: https://api.engagedly.com/beta/
  baseurl_source: declared
  description: Manage office locations and addresses
  name: Engagedly Locations API
  slug: engagedly-locations-api
- baseURL: https://api.engagedly.com/beta/
  baseurl_source: declared
  description: List available permission roles
  name: Engagedly Permissions API
  slug: engagedly-permissions-api
- baseURL: https://api.engagedly.com/beta/
  baseurl_source: declared
  description: Retrieve system and custom user attribute definitions
  name: Engagedly User Attributes API
  slug: engagedly-user-attributes-api
- baseURL: https://api.engagedly.com/beta/
  baseurl_source: declared
  description: Manage user profiles, permissions, and activation status
  name: Engagedly Users API
  slug: engagedly-users-api
artifact_total: 28
collections:
- collection_type: open
  name: Engagedly Activities API
  slug: open-engagedly-activities-api
- collection_type: open
  name: Engagedly Activities Businesses API
  slug: open-engagedly-businesses-api
- collection_type: open
  name: Engagedly Activities Departments API
  slug: open-engagedly-departments-api
- collection_type: open
  name: Engagedly Activities Job Titles API
  slug: open-engagedly-job-titles-api
- collection_type: open
  name: Engagedly Activities Locations API
  slug: open-engagedly-locations-api
- collection_type: open
  name: Engagedly Activities Permissions API
  slug: open-engagedly-permissions-api
- collection_type: open
  name: Engagedly Activities User Attributes API
  slug: open-engagedly-user-attributes-api
- collection_type: open
  name: Engagedly Activities Users API
  slug: open-engagedly-users-api
common:
- group: other
  href: https://artifacts.apis.io/engagedly/capabilities/engagedly-capability-edges.yml
  title: Engagedly Business Capability Map
  type: CapabilityMap
  url: capabilities/engagedly-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/engagedly/agentic-access/engagedly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/engagedly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/engagedly/security/engagedly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engagedly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/engagedly/authentication/engagedly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/engagedly-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://engagedly.com
- group: docs
  title: ''
  type: Documentation
  url: https://engagedly.github.io/api-docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/engagedly
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/9246522/
- group: company
  title: ''
  type: Blog
  url: https://engagedly.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://engagedly.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.engagedly.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/engagedlyInc
- group: commercial
  href: https://artifacts.apis.io/engagedly/plans/engagedly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/engagedly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/engagedly/rate-limits/engagedly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/engagedly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/engagedly/finops/engagedly-finops.yml
  title: ''
  type: FinOps
  url: finops/engagedly-finops.yml
created: '2026-06-13'
description: Engagedly is a people strategy execution platform with a REST API for managing performance reviews, goal tracking, 360 feedback, learning paths, and employee recognition programs. The API enables programmatic access to users, departments, locations, job titles, activities, and organizational data using header-based authentication with client and secret keys.
examples:
- key_count: 18
  name: Create User Request
  slug: create-user-request
- key_count: 3
  name: List Praises Response
  slug: list-praises-response
- key_count: 3
  name: List Users Response
  slug: list-users-response
finops:
- has_sources: false
  method: generated
  name: Engagedly Finops
  primary_unit: ''
  service_category: ''
  slug: engagedly-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/engagedly.png
json_schemas:
- name: Engagedly User
  property_count: 26
  slug: engagedly-user
jsonld:
- class_count: 26
  name: Engagedly Context
  property_count: 42
  slug: engagedly-context
layout: provider
modified: '2026-06-13'
name: Engagedly
nav: Providers
network: true
overview: 'Engagedly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Activities API, Businesses API, Departments API, and 5 more. Tagged areas include Performance Management, HR Software, Employee Engagement, Goal Tracking, and 360 Feedback.


  The Engagedly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Engagedly''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Engagedly Plans Pricing
  plan_count: 8
  slug: engagedly-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Engagedly Rate Limits
  slug: engagedly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Engagedly — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: engagedly-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.42
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 71.2
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/engagedly/engagedly-2026-06-20T180715.png
security:
- kind: authentication
  name: Engagedly Authentication
  slug: engagedly-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Engagedly Domain Security
  slug: engagedly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: engagedly
tags:
- Performance Management
- HR Software
- Employee Engagement
- Goal Tracking
- 360 Feedback
- LMS
- Employee Recognition
- Talent Management
- OKRs
- People Operations
website: https://engagedly.com
---
