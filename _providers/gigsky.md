---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.gigsky.com
  baseurl_source: declared
  description: Programmatic access to GigSky's catalog of regional and global eSIM data plans by destination and price zone, used by partners and enterprises to browse and select connectivity. Endpoints, base URL, a
  name: GigSky Plans & Catalog API
  slug: gigsky-plans-catalog-api
- baseURL: https://api.gigsky.com
  baseurl_source: declared
  description: RESTful eSIM/SIM provisioning and lifecycle management through the GigSky Enterprise Manager (GEM) and IoT SIM Management portal - assigning and activating eSIM profiles, country-by-country connectivi
  name: GigSky eSIM Provisioning API
  slug: gigsky-esim-provisioning-api
- baseURL: https://api.gigsky.com
  baseurl_source: declared
  description: Order placement and fulfillment for eSIM plans and SIM deployments by partners and enterprises, tied to GigSky's pay-as-you-go and pooled-data billing models. Order endpoints, base URL, and authentica
  name: GigSky Orders API
  slug: gigsky-orders-api
- baseURL: https://api.gigsky.com
  baseurl_source: declared
  description: Reporting on data consumption and connectivity usage per SIM, user group, sub-account, or pooled plan, supporting GigSky's monthly statement and pay-as-you-go billing. Usage endpoints and authenticati
  name: GigSky Usage API
  slug: gigsky-usage-api
artifact_total: 10
collections:
- collection_type: open
  name: GigSky Enterprise & IoT API
  slug: open-gigsky
common:
- group: auth
  href: https://artifacts.apis.io/gigsky/security/gigsky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gigsky-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gigsky/authentication/gigsky-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gigsky-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gigsky
- group: company
  title: ''
  type: Website
  url: https://www.gigsky.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gigsky.com/enterprise-solutions
- group: commercial
  href: https://artifacts.apis.io/gigsky/plans/gigsky-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gigsky-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gigsky/rate-limits/gigsky-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gigsky-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gigsky/finops/gigsky-finops.yml
  title: ''
  type: FinOps
  url: finops/gigsky-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gigsky.com/blog
created: '2026-06-21'
description: GigSky is a global eSIM and mobile-data roaming platform offering travel and enterprise/IoT cellular connectivity across 190+ destinations. For business, enterprise, and IoT customers it provides the GigSky Enterprise Manager (GEM) and IoT SIM Management portal with RESTful APIs for eSIM provisioning, plan/catalog and connectivity management, orders, and usage controls. The partner/reseller and enterprise API surface is account-gated rather than publicly documented.
finops:
- has_sources: true
  method: generated
  name: GigSky Finops
  primary_unit: ''
  service_category: Telecommunications and Connectivity
  slug: gigsky-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gigsky.png
layout: provider
modified: '2026-06-21'
name: GigSky
nav: Providers
network: true
overview: 'GigSky publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Plans & Catalog API, eSIM Provisioning API, Orders API, and 1 more. Tagged areas include eSIM, Mobile Data, Roaming, Connectivity, and IoT.


  GigSky''s developer surface includes authentication, documentation, engineering blog, and 6 more developer resources.'
plans:
- name: GigSky Plans Pricing
  plan_count: 3
  slug: gigsky-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: GigSky Rate Limits
  slug: gigsky-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.81
      facet: regulatory
      mean: 20.4
      score: 8.3
      weight: 0.15
    base: 21.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.03
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 39.3
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 20.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gigsky/gigsky-2026-07-25T215813.png
security:
- kind: authentication
  name: GigSky Authentication
  slug: gigsky-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GigSky Domain Security
  slug: gigsky-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gigsky
tags:
- eSIM
- Mobile Data
- Roaming
- Connectivity
- IoT
- Telecommunications
website: https://www.gigsky.com/
---
