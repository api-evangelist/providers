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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Open Trivia DB Agentic Access
  operation_count: 5
  slug: open-trivia-db-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://opentdb.com
  baseurl_source: spec
  conformant_ops: 1
  description: Retrieve available trivia categories.
  name: Open Trivia DB Categories API
  slug: open-trivia-db-categories-api
- baseURL: https://opentdb.com
  baseurl_source: spec
  description: Retrieve trivia questions.
  name: Open Trivia DB Questions API
  slug: open-trivia-db-questions-api
- baseURL: https://opentdb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Manage session tokens to track served questions.
  name: Open Trivia DB Tokens API
  slug: open-trivia-db-tokens-api
artifact_total: 13
collections:
- collection_type: open
  name: Open Trivia DB Categories API
  slug: open-open-trivia-db-categories-api
- collection_type: open
  name: Open Trivia DB Categories Questions API
  slug: open-open-trivia-db-questions-api
- collection_type: open
  name: Open Trivia DB Categories Tokens API
  slug: open-open-trivia-db-tokens-api
- collection_type: open
  name: Open Trivia DB API
  slug: open-open-trivia-db
common:
- group: commercial
  href: https://artifacts.apis.io/open-trivia-db/plans/open-trivia-db-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-trivia-db-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-trivia-db/rate-limits/open-trivia-db-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-trivia-db-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-trivia-db/finops/open-trivia-db-finops.yml
  title: ''
  type: FinOps
  url: finops/open-trivia-db-finops.yml
- group: agent
  href: https://artifacts.apis.io/open-trivia-db/agentic-access/open-trivia-db-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-trivia-db-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/open-trivia-db/security/open-trivia-db-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-trivia-db-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opentdb.com
- group: docs
  title: ''
  type: Documentation
  url: https://opentdb.com/api_config.php
created: '2025-02-12'
description: The Open Trivia Database provides a completely free JSON API for use in programming projects. Use of this API does not require an API key, just generate the URL and use it in your own application to retrieve trivia questions across multiple categories, difficulties, and types.
finops:
- has_sources: false
  method: generated
  name: Open Trivia DB Finops
  primary_unit: request
  service_category: API
  slug: open-trivia-db-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-trivia-db.png
layout: provider
modified: '2026-05-19'
name: Open Trivia DB
nav: Providers
network: true
overview: 'Open Trivia DB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Categories API, Questions API, and Tokens API. Tagged areas include Free, Games, Questions, Trivia, and Quiz.


  The Open Trivia DB catalog on APIs.io includes 1 Spectral governance ruleset.


  Open Trivia DB''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: Open Trivia DB Plans Pricing
  plan_count: 3
  slug: open-trivia-db-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Open Trivia DB Rate Limits
  slug: open-trivia-db-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Open Trivia DB API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: open-trivia-db-rules
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 13.3
      score: 1.1
      weight: 0.15
    base: 24.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.25
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 22.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/open-trivia-db/open-trivia-db-2026-06-20T190856.png
security:
- kind: domain-security
  name: Open Trivia DB Domain Security
  slug: open-trivia-db-domain-security
  summary_line: TLSv1.3 · HSTS
slug: open-trivia-db
tags:
- Free
- Games
- Questions
- Trivia
- Quiz
- Open Data
- Public APIs
- Open Source
website: https://opentdb.com
---
