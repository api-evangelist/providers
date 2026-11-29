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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NHTSA Crash API Agentic Access
  operation_count: 6
  slug: nhtsa-crash-api-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://crashviewer.nhtsa.dot.gov/CrashAPI
  baseurl_source: spec
  description: Case list and case detail lookups
  name: NHTSA Crash API Cases API
  slug: nhtsa-crash-api-cases-api
- baseURL: https://crashviewer.nhtsa.dot.gov/CrashAPI
  baseurl_source: spec
  description: Crash queries by location, vehicle, and occupant
  name: NHTSA Crash API Crashes API
  slug: nhtsa-crash-api-crashes-api
- baseURL: https://crashviewer.nhtsa.dot.gov/CrashAPI
  baseurl_source: spec
  description: Fatality Analysis Reporting System datasets and queries
  name: NHTSA Crash API FARS API
  slug: nhtsa-crash-api-fars-api
artifact_total: 13
collections:
- collection_type: open
  name: NHTSA Crash Data Cases API
  slug: open-nhtsa-crash-api-cases-api
- collection_type: open
  name: NHTSA Crash Data Cases Crashes API
  slug: open-nhtsa-crash-api-crashes-api
- collection_type: open
  name: NHTSA Crash Data Cases FARS API
  slug: open-nhtsa-crash-api-fars-api
- collection_type: open
  name: NHTSA Crash Data API
  slug: open-nhtsa-crash-api-nhtsa-crash-data-api
common:
- group: commercial
  href: https://artifacts.apis.io/nhtsa-crash-api/plans/nhtsa-crash-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nhtsa-crash-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nhtsa-crash-api/rate-limits/nhtsa-crash-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nhtsa-crash-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nhtsa-crash-api/finops/nhtsa-crash-api-finops.yml
  title: ''
  type: FinOps
  url: finops/nhtsa-crash-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/nhtsa-crash-api/agentic-access/nhtsa-crash-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nhtsa-crash-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nhtsa-crash-api/security/nhtsa-crash-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nhtsa-crash-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nhtsa.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://crashviewer.nhtsa.dot.gov/CrashAPI
- group: operate
  title: ''
  type: Support
  url: https://www.nhtsa.gov/contact
created: '2026-03-16'
description: The NHTSA Crash Data API provides access to the National Highway Traffic Safety Administration's crash data including crash reports, vehicle information, and safety statistics collected through the Fatality Analysis Reporting System (FARS) and Crash Report Sampling System (CRSS).
finops:
- has_sources: false
  method: generated
  name: NHTSA Crash API Finops
  primary_unit: request
  service_category: API
  slug: nhtsa-crash-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nhtsa-crash-api.png
layout: provider
modified: '2026-05-19'
name: NHTSA Crash API
nav: Providers
network: true
overview: 'NHTSA Crash API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Cases API, Crashes API, and FARS API. Tagged areas include Crash Data, Government, NHTSA, Traffic Safety, and Transportation.


  The NHTSA Crash API catalog on APIs.io includes 1 Spectral governance ruleset.


  NHTSA Crash API''s developer surface includes documentation, support, and 6 more developer resources.'
plans:
- name: NHTSA Crash API Plans Pricing
  plan_count: 3
  slug: nhtsa-crash-api-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: NHTSA Crash API Rate Limits
  slug: nhtsa-crash-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: NHTSA Crash API API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: nhtsa-crash-api-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.0
      facet: regulatory
      mean: 13.3
      score: 0.0
      weight: 0.15
    base: 25.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.09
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
    developer_ergonomics: 14.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 23.1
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
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/nhtsa-crash-api/nhtsa-crash-api-2026-06-20T190316.png
security:
- kind: domain-security
  name: NHTSA Crash API Domain Security
  slug: nhtsa-crash-api-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: nhtsa-crash-api
tags:
- Crash Data
- Government
- NHTSA
- Traffic Safety
- Transportation
website: https://www.nhtsa.gov/
---
