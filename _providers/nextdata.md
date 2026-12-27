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
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Nextdata OS platform for building autonomous data products across structured and unstructured data, with AI-native data management, governance, and discovery primitives.
  name: Nextdata
  slug: nextdata
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/nextdata/plans/nextdata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nextdata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nextdata/rate-limits/nextdata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nextdata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nextdata/finops/nextdata-finops.yml
  title: ''
  type: FinOps
  url: finops/nextdata-finops.yml
- group: auth
  href: https://artifacts.apis.io/nextdata/security/nextdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextdata-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nextdata-technologies
- group: company
  title: Nextdata Website
  type: Website
  url: https://www.nextdata.com/
- group: other
  title: Nextdata Product
  type: Product
  url: https://www.nextdata.com/product
- group: operate
  title: Contact Sales
  type: ContactSales
  url: https://www.nextdata.com/contact
created: '2025-08-19'
description: Nextdata OS is a unified, automated data management platform for unstructured and structured data, designed for AI and analytics workloads. Founded by Zhamak Dehghani (creator of the data mesh paradigm), Nextdata enables organizations to build autonomous data products with embedded governance and discovery.
finops:
- has_sources: false
  method: generated
  name: Nextdata Finops
  primary_unit: request
  service_category: API
  slug: nextdata-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nextdata.png
layout: provider
modified: '2026-04-28'
name: Nextdata
nav: Providers
network: true
overview: Nextdata is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Data Mesh, Artificial Intelligence, Data Management, and Data Products.
plans:
- name: Nextdata Plans Pricing
  plan_count: 3
  slug: nextdata-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Nextdata Rate Limits
  slug: nextdata-rate-limits
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 10.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.69
  coverage:
    artifact_dirs: 6
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nextdata/nextdata-2026-06-20T190256.png
security:
- kind: domain-security
  name: Nextdata Domain Security
  slug: nextdata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nextdata
tags:
- Data
- Data Mesh
- Artificial Intelligence
- Data Management
- Data Products
website: https://www.nextdata.com/
---
