---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'CKAN Action API for London Datastore, a consistent JSON-over-HTTP interface over a catalog of an open datasets. Standard actions include package_search, package_show, package_list, organization_list, '
  name: London Datastore CKAN Action API
  slug: catalog
artifact_total: 5
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.london.gov.uk/about/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://data.london.gov.uk/dataset/registered-social-landlord-housing-stock-2n83y
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://data.london.gov.uk/about/privacy-policy
- group: auth
  href: https://artifacts.apis.io/data-london-gov-uk/security/data-london-gov-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/data-london-gov-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://data.london.gov.uk
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/data-london-gov-uk/plans/data-london-gov-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/data-london-gov-uk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/data-london-gov-uk/rate-limits/data-london-gov-uk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/data-london-gov-uk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/data-london-gov-uk/finops/data-london-gov-uk-finops.yml
  title: ''
  type: FinOps
  url: finops/data-london-gov-uk-finops.yml
- group: other
  href: https://artifacts.apis.io/data-london-gov-uk/review.yml
  title: ''
  type: Review
  url: review.yml
- group: company
  title: ''
  type: Blog
  url: https://data.london.gov.uk/feed/
created: '2026-06-04'
description: London Datastore is a open data portal open-data portal for GB running CKAN. It exposes the CKAN catalog API, a standardized machine-readable interface over approximately an open datasets, supporting programmatic dataset search, metadata retrieval, and resource access. Because it runs CKAN, it shares a consistent API surface with every other CKAN portal, making it uniformly harvestable and integrable.
finops:
- has_sources: true
  method: generated
  name: London Datastore Finops
  primary_unit: ''
  service_category: Open Data
  slug: data-london-gov-uk-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/data-london-gov-uk.png
layout: provider
modified: '2026-06-04'
name: London Datastore
nav: Providers
network: true
overview: 'London Datastore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Government Data.


  London Datastore''s developer surface includes signup flow, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: London Datastore Plans Pricing
  plan_count: 1
  slug: data-london-gov-uk-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: London Datastore Rate Limits
  slug: data-london-gov-uk-rate-limits
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 13.3
      score: 11.9
      weight: 0.15
    base: 16.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/data-london-gov-uk/data-london-gov-uk-2026-06-20T175547.png
security:
- kind: domain-security
  name: London Datastore Domain Security
  slug: data-london-gov-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: data-london-gov-uk
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Government Data
- Open Data Portal
- GB
website: https://data.london.gov.uk
---
