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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Numbers API Agentic Access
  operation_count: 10
  slug: numbers-api-agentic-access
  summary_line: 10 operations
api_count: 2
apis:
- baseURL: http://numbersapi.com
  baseurl_source: spec
  description: The Date API from Numbers API — 1 operation(s) for date.
  name: Numbers API Date API
  slug: numbers-api-date-api
- baseURL: http://numbersapi.com
  baseurl_source: spec
  description: The Math API from Numbers API — 1 operation(s) for math.
  name: Numbers API Math API
  slug: numbers-api-math-api
- baseURL: http://numbersapi.com
  baseurl_source: spec
  description: The Numbers API API from Numbers API — 1 operation(s) for numbers api.
  name: Numbers API Numbers API
  slug: numbers-api-numbers-api-api
- baseURL: http://numbersapi.com
  baseurl_source: spec
  description: The Random API from Numbers API — 4 operation(s) for random.
  name: Numbers API Random API
  slug: numbers-api-random-api
- baseURL: http://numbersapi.com
  baseurl_source: spec
  description: The Trivia API from Numbers API — 1 operation(s) for trivia.
  name: Numbers API Trivia API
  slug: numbers-api-trivia-api
- baseURL: http://numbersapi.com
  baseurl_source: spec
  description: The Year API from Numbers API — 1 operation(s) for year.
  name: Numbers API Year API
  slug: numbers-api-year-api
- baseURL: http://numbersapi.com
  baseurl_source: spec
  description: Multiple facts returned in a single request as a JSON map.
  name: Numbers API Batch API
  slug: numbers-api-batch-api
artifact_total: 36
collections:
- collection_type: open
  name: Numbers Date API
  slug: open-numbers-api-date-api
- collection_type: open
  name: Numbers Date Math API
  slug: open-numbers-api-math-api
- collection_type: open
  name: Numbers Date Numbers API API
  slug: open-numbers-api-numbers-api-api
- collection_type: open
  name: Numbers Date Random API
  slug: open-numbers-api-random-api
- collection_type: open
  name: Numbers Date Trivia API
  slug: open-numbers-api-trivia-api
- collection_type: open
  name: Numbers Date Year API
  slug: open-numbers-api-year-api
common:
- group: agent
  href: https://artifacts.apis.io/numbers-api/agentic-access/numbers-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/numbers-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/numbers-api/security/numbers-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numbers-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://numbersapi.com
- group: docs
  title: ''
  type: Documentation
  url: http://numbersapi.com/#42
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/divad12
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/in/davidhu2000/
- group: company
  title: ''
  type: Blog
  url: http://numbersapi.com
- group: commercial
  title: ''
  type: Pricing
  url: http://numbersapi.com
- group: operate
  title: ''
  type: StatusPage
  url: http://numbersapi.com
- group: other
  title: ''
  type: X
  url: https://x.com/numbersapi
- group: commercial
  href: https://artifacts.apis.io/numbers-api/plans/numbers-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/numbers-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/numbers-api/rate-limits/numbers-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/numbers-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/numbers-api/finops/numbers-api-finops.yml
  title: ''
  type: FinOps
  url: finops/numbers-api-finops.yml
- group: docs
  title: ''
  type: Documentation
  url: http://numbersapi.com/#api
- group: company
  title: ''
  type: Blog
  url: http://david-hu.com/2012/03/05/announcing-numbers-api.html
created: '2026-06-13'
description: 'Free REST API providing interesting mathematical facts, trivia, dates, and year facts about numbers for educational and fun applications. Returns short, readable facts about any number or date across four categories: trivia, mathematical properties, notable years, and day-of-year historical events. No authentication or API key required.'
examples:
- key_count: 4
  name: Batch Facts Json
  slug: batch-facts-json
- key_count: 5
  name: Date Fact Json
  slug: date-fact-json
- key_count: 4
  name: Math Fact Json
  slug: math-fact-json
- key_count: 4
  name: Numbers Batch Facts Example
  slug: numbers-batch-facts-example
- key_count: 5
  name: Numbers Date Fact Example
  slug: numbers-date-fact-example
- key_count: 4
  name: Numbers Fact Example
  slug: numbers-fact-example
- key_count: 4
  name: Numbers Math Fact Example
  slug: numbers-math-fact-example
- key_count: 4
  name: Numbers Trivia Fact Example
  slug: numbers-trivia-fact-example
- key_count: 4
  name: Numbers Year Fact Example
  slug: numbers-year-fact-example
- key_count: 4
  name: Trivia Fact Json
  slug: trivia-fact-json
- key_count: 5
  name: Year Fact Json
  slug: year-fact-json
finops:
- has_sources: false
  method: generated
  name: Numbers API Finops
  primary_unit: ''
  service_category: ''
  slug: numbers-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/numbers-api.png
json_schemas:
- name: NumberFact
  property_count: 6
  slug: number-fact
- name: BatchFacts
  property_count: 0
  slug: numbers-batch-facts
- name: Fact
  property_count: 6
  slug: numbers-fact
json_structures:
- name: Numbers Batch Facts Structure
  property_count: 0
  slug: numbers-batch-facts-structure
- name: Numbers Fact Structure
  property_count: 6
  slug: numbers-fact-structure
jsonld:
- class_count: 5
  name: Numbers Api Context
  property_count: 6
  slug: numbers-api-context
layout: provider
modified: '2026-09-16'
name: Numbers API
nav: Providers
network: true
overview: 'Numbers API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Date API, Math API, Numbers API, and 4 more. Tagged areas include Numbers, Trivia, Math, Facts, and Education.


  The Numbers API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Numbers API''s developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Numbers API Plans Pricing
  plan_count: 1
  slug: numbers-api-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Numbers API Rate Limits
  slug: numbers-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Numbers API — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: numbers-api-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 18.4
      score: 6.0
      weight: 0.15
    base: 26.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.8
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 72.2
    developer_ergonomics: 1.2
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 24.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/numbers-api/numbers-api-2026-06-20T190517.png
security:
- kind: domain-security
  name: Numbers API Domain Security
  slug: numbers-api-domain-security
  summary_line: no transport/DNS hardening detected
slug: numbers-api
tags:
- Numbers
- Trivia
- Math
- Facts
- Education
- Free
- No Auth
website: http://numbersapi.com
---
