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
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bureau of Reclamation Agentic Access
  operation_count: 17
  slug: bureau-of-reclamation-agentic-access
  summary_line: 17 operations
api_count: 6
apis:
- baseURL: https://data.usbr.gov/rise/api/
  baseurl_source: declared
  description: The Catalog API from Bureau of Reclamation — 5 operation(s) for catalog.
  name: Bureau of Reclamation Catalog API
  slug: bureau-of-reclamation-catalog-api
- baseURL: https://data.usbr.gov/rise/api/
  baseurl_source: declared
  description: The Locations API from Bureau of Reclamation — 2 operation(s) for locations.
  name: Bureau of Reclamation Locations API
  slug: bureau-of-reclamation-locations-api
- baseURL: https://data.usbr.gov/rise/api/
  baseurl_source: declared
  description: The Model Runs API from Bureau of Reclamation — 3 operation(s) for model runs.
  name: Bureau of Reclamation Model Runs API
  slug: bureau-of-reclamation-model-runs-api
- baseURL: https://data.usbr.gov/rise/api/
  baseurl_source: declared
  description: The Parameters API from Bureau of Reclamation — 2 operation(s) for parameters.
  name: Bureau of Reclamation Parameters API
  slug: bureau-of-reclamation-parameters-api
- baseURL: https://data.usbr.gov/rise/api/
  baseurl_source: declared
  description: The Reference Data API from Bureau of Reclamation — 4 operation(s) for reference data.
  name: Bureau of Reclamation Reference Data API
  slug: bureau-of-reclamation-reference-data-api
- baseURL: https://data.usbr.gov/rise/api/
  baseurl_source: declared
  description: The Results API from Bureau of Reclamation — 1 operation(s) for results.
  name: Bureau of Reclamation Results API
  slug: bureau-of-reclamation-results-api
artifact_total: 19
collections:
- collection_type: open
  name: Reclamation Information Sharing Environment (RISE) Catalog API
  slug: open-bureau-of-reclamation-catalog-api
- collection_type: open
  name: Reclamation Information Sharing Environment (RISE) Catalog Locations API
  slug: open-bureau-of-reclamation-locations-api
- collection_type: open
  name: Reclamation Information Sharing Environment (RISE) Catalog Model Runs API
  slug: open-bureau-of-reclamation-model-runs-api
- collection_type: open
  name: Reclamation Information Sharing Environment (RISE) Catalog Parameters API
  slug: open-bureau-of-reclamation-parameters-api
- collection_type: open
  name: Reclamation Information Sharing Environment (RISE) Catalog Reference Data API
  slug: open-bureau-of-reclamation-reference-data-api
- collection_type: open
  name: Reclamation Information Sharing Environment (RISE) Catalog Results API
  slug: open-bureau-of-reclamation-results-api
- collection_type: open
  name: Reclamation Information Sharing Environment (RISE) API
  slug: open-bureau-of-reclamation
common:
- group: commercial
  href: https://artifacts.apis.io/bureau-of-reclamation/plans/bureau-of-reclamation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bureau-of-reclamation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bureau-of-reclamation/rate-limits/bureau-of-reclamation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bureau-of-reclamation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bureau-of-reclamation/finops/bureau-of-reclamation-finops.yml
  title: ''
  type: FinOps
  url: finops/bureau-of-reclamation-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.usbr.gov/newsroom/
- group: agent
  href: https://artifacts.apis.io/bureau-of-reclamation/agentic-access/bureau-of-reclamation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bureau-of-reclamation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bureau-of-reclamation/security/bureau-of-reclamation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bureau-of-reclamation-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usbr
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bureau-of-reclamation
- group: company
  title: ''
  type: Website
  url: https://www.usbr.gov
- group: start
  title: ''
  type: Portal
  url: https://data.usbr.gov/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usbr.gov/privacy.html
- group: start
  title: ''
  type: Data Portal
  url: https://catalog.data.gov/dataset?organization=usbr-gov
created: '2024-11-30'
description: Established in 1902, the Bureau of Reclamation is best known for the dams, powerplants, and canals it constructed in the 17 western states. These water projects led to homesteading and promoted the economic development of the West. Reclamation has constructed more than 600 dams and reservoirs including Hoover Dam on the Colorado River and Grand Coulee on the Columbia River.
finops:
- has_sources: false
  method: generated
  name: Bureau of Reclamation Finops
  primary_unit: request
  service_category: API
  slug: bureau-of-reclamation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bureau-of-reclamation.png
layout: provider
modified: '2026-10-06'
name: Bureau of Reclamation
nav: Providers
network: true
overview: 'Bureau of Reclamation is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Catalog API, Locations API, Model Runs API, and 3 more. Tagged areas include Energy, Federal Government, Infrastructure, Water, and Hydrology.


  The Bureau of Reclamation catalog on APIs.io includes 1 Spectral governance ruleset.


  Bureau of Reclamation''s developer surface includes engineering blog, developer portal, and 10 more developer resources.'
plans:
- name: Bureau of Reclamation Plans Pricing
  plan_count: 3
  slug: bureau-of-reclamation-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Bureau of Reclamation Rate Limits
  slug: bureau-of-reclamation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Bureau of Reclamation API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: bureau-of-reclamation-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 27.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.04
  coverage:
    artifact_dirs: 14
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 20.9
    discoverability: 71.4
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.0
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
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bureau-of-reclamation/bureau-of-reclamation-2026-06-20T173820.png
security:
- kind: domain-security
  name: Bureau of Reclamation Domain Security
  slug: bureau-of-reclamation-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: bureau-of-reclamation
tags:
- Energy
- Federal Government
- Infrastructure
- Water
- Hydrology
- Reservoirs
website: https://www.usbr.gov
---
