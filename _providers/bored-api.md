---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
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
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bored API Agentic Access
  operation_count: 3
  slug: bored-api-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://bored-api.appbrewery.com
  baseurl_source: spec
  conformant_ops: 2
  description: Operations for discovering and retrieving activities
  name: Bored API Activities API
  slug: bored-api-activities-api
artifact_total: 11
collections:
- collection_type: open
  name: Bored Activities API
  slug: open-bored-api-activities-api
common:
- group: agent
  href: https://artifacts.apis.io/bored-api/agentic-access/bored-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bored-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bored-api/security/bored-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bored-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bored-api.appbrewery.com/
- group: docs
  title: ''
  type: Documentation
  url: https://bored-api.appbrewery.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/drewthoennes/Bored-API
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/the-app-brewery/
- group: company
  title: ''
  type: Blog
  url: https://appbrewery.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://bored-api.appbrewery.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://bored-api.appbrewery.com/
- group: other
  title: ''
  type: X
  url: https://x.com/appbrewery
- group: commercial
  href: https://artifacts.apis.io/bored-api/plans/bored-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bored-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bored-api/rate-limits/bored-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bored-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bored-api/finops/bored-api-finops.yml
  title: ''
  type: FinOps
  url: finops/bored-api-finops.yml
created: '2026-06-13'
description: Free REST API that suggests random activities to do when bored, filterable by type, number of participants, price range, and accessibility. A teaching tool by The App Brewery with no authentication required.
examples:
- key_count: 10
  name: Random Activity Response
  slug: random-activity-response
finops:
- has_sources: false
  method: generated
  name: Bored API Finops
  primary_unit: ''
  service_category: ''
  slug: bored-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bored-api.png
json_schemas:
- name: Activity
  property_count: 10
  slug: activity
jsonld:
- class_count: 1
  name: Bored Api Context
  property_count: 10
  slug: bored-api-context
layout: provider
modified: '2026-06-13'
name: Bored API
nav: Providers
network: true
overview: 'Bored API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Activities API. Tagged areas include Activities, Boredom, Random, Entertainment, and Lifestyle.


  The Bored API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bored API''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Bored API Plans Pricing
  plan_count: 1
  slug: bored-api-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Bored API Rate Limits
  slug: bored-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bored API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bored-api-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 29.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.1
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 58.6
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bored-api/bored-api-2026-06-20T173608.png
security:
- kind: domain-security
  name: Bored API Domain Security
  slug: bored-api-domain-security
  summary_line: TLSv1.3
slug: bored-api
tags:
- Activities
- Boredom
- Random
- Entertainment
- Lifestyle
- Free
website: https://bored-api.appbrewery.com/
---
