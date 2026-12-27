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
  name: Federal Railroad Administration Agentic Access
  operation_count: 5
  slug: federal-railroad-administration-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://safetydata.fra.dot.gov/MasterWebService/publicapi
  baseurl_source: declared
  description: The Accidents API from Federal Railroad Administration — 1 operation(s) for accidents.
  name: Federal Railroad Administration Accidents API
  slug: federal-railroad-administration-accidents-api
- baseURL: https://safetydata.fra.dot.gov/MasterWebService/publicapi
  baseurl_source: declared
  description: The Crossings API from Federal Railroad Administration — 1 operation(s) for crossings.
  name: Federal Railroad Administration Crossings API
  slug: federal-railroad-administration-crossings-api
- baseURL: https://safetydata.fra.dot.gov/MasterWebService/publicapi
  baseurl_source: declared
  description: The Incidents API from Federal Railroad Administration — 1 operation(s) for incidents.
  name: Federal Railroad Administration Incidents API
  slug: federal-railroad-administration-incidents-api
- baseURL: https://safetydata.fra.dot.gov/MasterWebService/publicapi
  baseurl_source: declared
  description: The Inspections API from Federal Railroad Administration — 1 operation(s) for inspections.
  name: Federal Railroad Administration Inspections API
  slug: federal-railroad-administration-inspections-api
- baseURL: https://safetydata.fra.dot.gov/MasterWebService/publicapi
  baseurl_source: declared
  description: The Operational Data API from Federal Railroad Administration — 1 operation(s) for operational data.
  name: Federal Railroad Administration Operational Data API
  slug: federal-railroad-administration-operational-data-api
artifact_total: 17
collections:
- collection_type: open
  name: Federal Railroad Administration Public Accidents API
  slug: open-federal-railroad-administration-accidents-api
- collection_type: open
  name: Federal Railroad Administration Public Accidents Crossings API
  slug: open-federal-railroad-administration-crossings-api
- collection_type: open
  name: Federal Railroad Administration Public Accidents Incidents API
  slug: open-federal-railroad-administration-incidents-api
- collection_type: open
  name: Federal Railroad Administration Public Accidents Inspections API
  slug: open-federal-railroad-administration-inspections-api
- collection_type: open
  name: Federal Railroad Administration Public Accidents Operational Data API
  slug: open-federal-railroad-administration-operational-data-api
- collection_type: open
  name: Federal Railroad Administration Public API
  slug: open-federal-railroad-administration
common:
- group: commercial
  href: https://artifacts.apis.io/federal-railroad-administration/plans/federal-railroad-administration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/federal-railroad-administration-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/federal-railroad-administration/rate-limits/federal-railroad-administration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/federal-railroad-administration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/federal-railroad-administration/finops/federal-railroad-administration-finops.yml
  title: ''
  type: FinOps
  url: finops/federal-railroad-administration-finops.yml
- group: agent
  href: https://artifacts.apis.io/federal-railroad-administration/agentic-access/federal-railroad-administration-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/federal-railroad-administration-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/federal-railroad-administration/security/federal-railroad-administration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/federal-railroad-administration-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/federal-railroad-administration
- group: company
  title: ''
  type: Website
  url: https://www.fra.dot.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://safetydata.fra.dot.gov/MasterWebService/publicapi/
created: '2024-03-29'
description: The Federal Railroad Administration (FRA) is an agency within the Department of Transportation that is responsible for regulating and overseeing the safety of the nation's railroad systems.
finops:
- has_sources: false
  method: generated
  name: Federal Railroad Administration Finops
  primary_unit: request
  service_category: API
  slug: federal-railroad-administration-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/federal-railroad-administration.png
layout: provider
modified: '2026-05-19'
name: Federal Railroad Administration
nav: Providers
network: true
overview: 'Federal Railroad Administration publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accidents API, Crossings API, Incidents API, and 2 more. Tagged areas include Federal Government, Railroads, Safety, and Transportation.


  The Federal Railroad Administration catalog on APIs.io includes 1 Spectral governance ruleset.


  Federal Railroad Administration''s developer surface includes documentation and 7 more developer resources.'
plans:
- name: Federal Railroad Administration Plans Pricing
  plan_count: 3
  slug: federal-railroad-administration-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Federal Railroad Administration Rate Limits
  slug: federal-railroad-administration-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Federal Railroad Administration API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: federal-railroad-administration-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 13.3
      score: 2.8
      weight: 0.15
    base: 21.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.77
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 43.3
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/federal-railroad-administration/federal-railroad-administration-2026-06-20T181126.png
security:
- kind: domain-security
  name: Federal Railroad Administration Domain Security
  slug: federal-railroad-administration-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: federal-railroad-administration
tags:
- Federal Government
- Railroads
- Safety
- Transportation
website: https://www.fra.dot.gov/
---
