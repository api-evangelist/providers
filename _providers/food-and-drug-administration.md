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
    pagination_ratio: paginated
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
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Food and Drug Administration Agentic Access
  operation_count: 22
  slug: food-and-drug-administration-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- baseURL: https://api.fda.gov
  baseurl_source: declared
  conformant_ops: 0
  description: Adverse events involving animal and veterinary products.
  name: Food and Drug Administration Animal & Veterinary API
  slug: food-and-drug-administration-animal-veterinary-api
- baseURL: https://api.fda.gov
  baseurl_source: declared
  description: Device-related endpoints (adverse events, classifications, recalls, 510(k), PMA, UDI).
  name: Food and Drug Administration Device API
  slug: food-and-drug-administration-device-api
- baseURL: https://api.fda.gov
  baseurl_source: declared
  conformant_ops: 0
  description: Drug-related endpoints (adverse events, labeling, recalls, NDC).
  name: Food and Drug Administration Drug API
  slug: food-and-drug-administration-drug-api
- baseURL: https://api.fda.gov
  baseurl_source: declared
  conformant_ops: 0
  description: Food-related endpoints (enforcement reports, adverse events).
  name: Food and Drug Administration Food API
  slug: food-and-drug-administration-food-api
- baseURL: https://api.fda.gov
  baseurl_source: declared
  conformant_ops: 0
  description: Cross-cutting datasets (NSDE, substance, harmonized).
  name: Food and Drug Administration Other API
  slug: food-and-drug-administration-other-api
- baseURL: https://api.fda.gov
  baseurl_source: declared
  conformant_ops: 0
  description: Tobacco product problem reports.
  name: Food and Drug Administration Tobacco API
  slug: food-and-drug-administration-tobacco-api
artifact_total: 20
collections:
- collection_type: open
  name: openFDA Animal & Veterinary API
  slug: open-food-and-drug-administration-animal-veterinary-api
- collection_type: open
  name: openFDA Animal & Veterinary Device API
  slug: open-food-and-drug-administration-device-api
- collection_type: open
  name: openFDA Animal & Veterinary Drug API
  slug: open-food-and-drug-administration-drug-api
- collection_type: open
  name: openFDA Animal & Veterinary Food API
  slug: open-food-and-drug-administration-food-api
- collection_type: open
  name: openFDA Animal & Veterinary Other API
  slug: open-food-and-drug-administration-other-api
- collection_type: open
  name: openFDA Animal & Veterinary Tobacco API
  slug: open-food-and-drug-administration-tobacco-api
- collection_type: open
  name: openFDA API
  slug: open-openfda
common:
- group: commercial
  href: https://artifacts.apis.io/food-and-drug-administration/plans/food-and-drug-administration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/food-and-drug-administration-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/food-and-drug-administration/rate-limits/food-and-drug-administration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/food-and-drug-administration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/food-and-drug-administration/finops/food-and-drug-administration-finops.yml
  title: ''
  type: FinOps
  url: finops/food-and-drug-administration-finops.yml
- group: agent
  href: https://artifacts.apis.io/food-and-drug-administration/agentic-access/food-and-drug-administration-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/food-and-drug-administration-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/food-and-drug-administration/security/food-and-drug-administration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/food-and-drug-administration-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/food-and-drug-administration/authentication/food-and-drug-administration-authentication.yml
  title: ''
  type: Authentication
  url: authentication/food-and-drug-administration-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fda
- group: company
  title: ''
  type: Website
  url: https://www.fda.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://open.fda.gov/apis
- group: auth
  title: ''
  type: Authentication
  url: https://open.fda.gov/apis/authentication/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://open.fda.gov/terms/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/FDA/openfda
- group: commercial
  href: https://artifacts.apis.io/food-and-drug-administration/terms/food-and-drug-administration-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/food-and-drug-administration-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/food-and-drug-administration/eligibility/food-and-drug-administration-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/food-and-drug-administration-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/food-and-drug-administration/ai-preferences/food-and-drug-administration-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/food-and-drug-administration-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/food-and-drug-administration/data-license/food-and-drug-administration-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/food-and-drug-administration-data-license.yml
created: '2024-12-03'
description: openFDA is an Elasticsearch-based public API that serves FDA data on drugs, devices, foods, animal/veterinary products, and tobacco. Each noun exposes one or more datasets including adverse events, recall enforcement reports, product labeling, classifications, registrations, and approvals.
finops:
- has_sources: false
  method: generated
  name: Food and Drug Administration Finops
  primary_unit: request
  service_category: API
  slug: food-and-drug-administration-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/food-and-drug-administration.png
layout: provider
modified: '2026-05-19'
name: Food and Drug Administration
nav: Providers
network: true
overview: 'Food and Drug Administration publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Animal & Veterinary API, Device API, Drug API, and 3 more. Tagged areas include Drugs, Devices, Federal Government, Food Safety, and Public Data.


  The Food and Drug Administration catalog on APIs.io includes 1 Spectral governance ruleset.


  Food and Drug Administration''s developer surface includes authentication, documentation, GitHub presence, and 13 more developer resources.'
plans:
- name: Food and Drug Administration Plans Pricing
  plan_count: 3
  slug: food-and-drug-administration-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Food and Drug Administration Rate Limits
  slug: food-and-drug-administration-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Food and Drug Administration — openfda rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: openfda-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.11
      facet: regulatory
      mean: 13.3
      score: 12.6
      weight: 0.15
    base: 31.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 50.7
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/food-and-drug-administration/food-and-drug-administration-2026-06-20T181356.png
security:
- kind: authentication
  name: Food and Drug Administration Authentication
  slug: food-and-drug-administration-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Food and Drug Administration Domain Security
  slug: food-and-drug-administration-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: food-and-drug-administration
tags:
- Drugs
- Devices
- Federal Government
- Food Safety
- Public Data
- Recalls
- Adverse Events
website: https://www.fda.gov/
---
