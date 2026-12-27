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
    agentic_access: false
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
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: /API
  baseurl_source: spec
  description: The Public API from OpenTopography API — 3 operation(s) for public.
  name: OpenTopography API Public API
  slug: opentopography-api-public-api
artifact_total: 8
collections:
- collection_type: open
  name: OpenTopography Public API
  slug: open-opentopography-api-public-api
- collection_type: open
  name: OpenTopography API
  slug: open-opentopography-api
common:
- group: commercial
  href: https://artifacts.apis.io/opentopography-api/plans/opentopography-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opentopography-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opentopography-api/rate-limits/opentopography-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opentopography-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opentopography-api/finops/opentopography-api-finops.yml
  title: ''
  type: FinOps
  url: finops/opentopography-api-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://opentopography.org/news
- group: company
  title: ''
  type: BlogRSS
  url: https://opentopography.org/index.php/news/rss_2.0
- group: auth
  href: https://artifacts.apis.io/opentopography-api/security/opentopography-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentopography-api-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/opentopography
- group: company
  title: OpenTopography
  type: Website
  url: https://opentopography.org/
- group: start
  title: Portal
  type: Portal
  url: https://portal.opentopography.org/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://portal.opentopography.org/apidocs
- group: company
  title: Blog
  type: Blog
  url: https://opentopography.org/blog
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/OpenTopography
- group: operate
  title: Contact
  type: Support
  url: https://opentopography.org/contact
- group: other
  title: Citations
  type: Citations
  url: https://opentopography.org/citations
- group: commercial
  title: Privacy
  type: Privacy
  url: https://opentopography.org/privacy
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://opentopography.org/usageterms
- group: commercial
  href: https://artifacts.apis.io/opentopography-api/terms/opentopography-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opentopography-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opentopography-api/eligibility/opentopography-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opentopography-api-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/opentopography-api/data-license/opentopography-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opentopography-api-data-license.yml
created: '2024-11-14'
description: OpenTopography API is a web service that provides users with access to high-resolution topographic data and tools for analysis and visualization. The API allows users to query a vast collection of LiDAR and other topographic data from around the world, making it easier for researchers, engineers, and scientists to study the Earth's surface and its features.
finops:
- has_sources: false
  method: generated
  name: OpenTopography API Finops
  primary_unit: request
  service_category: API
  slug: opentopography-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opentopography-api.png
layout: provider
modified: '2026-10-06'
name: OpenTopography API
nav: Providers
network: true
overview: 'OpenTopography API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include DEM, Data, Elevation, Geospatial, and LiDAR.


  The OpenTopography API catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenTopography API''s developer surface includes engineering blog, developer portal, documentation, support, privacy policy, and 14 more developer resources.'
plans:
- name: OpenTopography API Plans Pricing
  plan_count: 3
  slug: opentopography-api-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: OpenTopography API Rate Limits
  slug: opentopography-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: OpenTopography API API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: opentopography-api-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 33.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.05
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 13.6
    contract_quality: 42.7
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 32.0
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/opentopography-api/opentopography-api-2026-06-20T191044.png
security:
- kind: domain-security
  name: OpenTopography API Domain Security
  slug: opentopography-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: opentopography-api
tags:
- DEM
- Data
- Elevation
- Geospatial
- LiDAR
- Topographical
- Topography
website: https://opentopography.org/
---
