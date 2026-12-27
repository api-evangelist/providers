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
  band: agent-aware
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Walk Score Agentic Access
  operation_count: 7
  slug: walk-score-agentic-access
  summary_line: 7 operations
api_count: 2
apis:
- baseURL: https://transit.walkscore.com
  baseurl_source: contract
  description: Supported cities list
  name: Walk Score Cities API
  slug: walk-score-cities-api
- baseURL: https://transit.walkscore.com
  baseurl_source: contract
  description: Transit route details
  name: Walk Score Routes API
  slug: walk-score-routes-api
- baseURL: https://api.walkscore.com
  baseurl_source: declared
  description: Walk Score, Transit Score, and Bike Score for locations
  name: Walk Score Scores API
  slug: walk-score-scores-api
- baseURL: https://transit.walkscore.com
  baseurl_source: contract
  description: Transit stop search and details
  name: Walk Score Stops API
  slug: walk-score-stops-api
artifact_total: 25
collections:
- collection_type: open
  name: Walk Score Cities API
  slug: open-walk-score-cities-api
- collection_type: open
  name: Walk Score Cities Routes API
  slug: open-walk-score-routes-api
- collection_type: open
  name: Walk Score Cities Scores API
  slug: open-walk-score-scores-api
- collection_type: open
  name: Walk Score Cities Stops API
  slug: open-walk-score-stops-api
- collection_type: open
  name: Walk Score Transit API
  slug: open-walk-score-transit
- collection_type: open
  name: Walk Score API
  slug: open-walk-score
common:
- group: commercial
  href: https://artifacts.apis.io/walk-score/plans/walk-score-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/walk-score-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/walk-score/rate-limits/walk-score-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/walk-score-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/walk-score/finops/walk-score-finops.yml
  title: ''
  type: FinOps
  url: finops/walk-score-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.walkscore.com/press/
- group: agent
  href: https://artifacts.apis.io/walk-score/agentic-access/walk-score-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/walk-score-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/walk-score/security/walk-score-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walk-score-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/walk-score/authentication/walk-score-authentication.yml
  title: ''
  type: Authentication
  url: authentication/walk-score-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/walk-score
- group: company
  title: ''
  type: Website
  url: https://www.walkscore.com
- group: start
  title: ''
  type: Portal
  url: https://www.walkscore.com/professional/api.php
- group: docs
  title: ''
  type: Documentation
  url: https://walkscore-api.readthedocs.io/en/latest/
- group: start
  title: ''
  type: Signup
  url: https://www.walkscore.com/professional/api-sign-up.php
created: '2025-03-01'
description: Walk Score measures the walkability, transit accessibility, and bikeability of any address in the United States and Canada. The Walk Score API returns Walk Score, Transit Score, and Bike Score for any geographic location, supporting real estate platforms, commute calculators, urban planning tools, and location intelligence applications. The Public Transit API provides detailed transit data including nearby stops, route networks, and supported cities, enabling comprehensive transportation accessibility analysis.
examples:
- key_count: 2
  name: Walk Score Get Transit Score Example
  slug: walk-score-get-transit-score-example
- key_count: 2
  name: Walk Score Get Walk Score Example
  slug: walk-score-get-walk-score-example
- key_count: 2
  name: Walk Score Search Transit Stops Example
  slug: walk-score-search-transit-stops-example
finops:
- has_sources: false
  method: generated
  name: Walk Score Finops
  primary_unit: request
  service_category: API
  slug: walk-score-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/walk-score.png
json_schemas:
- name: Walk Score Response
  property_count: 13
  slug: walk-score-score
- name: Walk Score Transit Stop
  property_count: 9
  slug: walk-score-transit-stop
json_structures:
- name: Walk Score Score Structure
  property_count: 0
  slug: walk-score-score-structure
jsonld:
- class_count: 28
  name: Walk Score Context
  property_count: 7
  slug: walk-score-context
layout: provider
modified: '2026-10-06'
name: Walk Score
nav: Providers
network: true
overview: 'Walk Score publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Cities API, Routes API, Scores API, and 1 more. Tagged areas include Walkability, Transit, Bikeability, Location, and Real Estate.


  The Walk Score catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Walk Score''s developer surface includes engineering blog, authentication, developer portal, documentation, signup flow, and 7 more developer resources.'
plans:
- name: Walk Score Plans Pricing
  plan_count: 3
  slug: walk-score-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Walk Score Rate Limits
  slug: walk-score-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Walk Score — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: walk-score-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Walk Score API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: walk-score-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 35.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.96
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.9
    catalog_earned_first_party: 0.0
    catalog_gap: 54.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 65.1
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/walk-score/walk-score-2026-06-20T201208.png
security:
- kind: authentication
  name: Walk Score Authentication
  slug: walk-score-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Walk Score Domain Security
  slug: walk-score-domain-security
  summary_line: TLSv1.2 · DMARC
slug: walk-score
tags:
- Walkability
- Transit
- Bikeability
- Location
- Real Estate
- Urban Planning
- Transportation
website: https://www.walkscore.com
---
