---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Federal Labor Relations Authority administers federal labor-management relations law.
  name: Federal Labor Relations Authority
  slug: federal-labor-relations-authority
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/federal-labor-relations-authority/rate-limits/federal-labor-relations-authority-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/federal-labor-relations-authority-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/federal-labor-relations-authority/finops/federal-labor-relations-authority-finops.yml
  title: ''
  type: FinOps
  url: finops/federal-labor-relations-authority-finops.yml
- group: auth
  href: https://artifacts.apis.io/federal-labor-relations-authority/security/federal-labor-relations-authority-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/federal-labor-relations-authority-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/federal-labor-relations-authority
- group: company
  title: ''
  type: Website
  url: https://www.flra.gov/
- group: company
  title: ''
  type: Blog
  url: https://www.flra.gov/rss.xml
- group: operate
  title: Contact the FLRA
  type: Support
  url: https://www.flra.gov/contact
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.flra.gov/privacy
- group: commercial
  href: https://artifacts.apis.io/federal-labor-relations-authority/plans/federal-labor-relations-authority-plans-pricing.yml
  title: Plans and Pricing
  type: Plans
  url: plans/federal-labor-relations-authority-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/federal-labor-relations-authority/llms/federal-labor-relations-authority-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/federal-labor-relations-authority-llms.txt
- group: other
  href: https://artifacts.apis.io/federal-labor-relations-authority/privacy/federal-labor-relations-authority-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/federal-labor-relations-authority-privacy-policy.yml
coverage:
  checked: '2026-09-09'
  detail: The FLRA runs a Drupal website with an eFiling flow and an eLibrary case-document search for end users, but no developer program of any kind — /api, /api-docs, /developers, /developer, /jsonapi, /graphql, /openapi.json, /swagger.json and every named /.well-known/ path all return the Drupal 404 page, api.flra.gov / data.flra.gov / developer.flra.gov do not resolve in DNS, and the agency's own Open Government page says its data is still "in the process" of being submitted to data.gov, so the only machine-readable output it publishes is seven RSS feeds.
  evidence:
  - status: 404
    url: https://www.flra.gov/openapi.json
  - status: 404
    url: https://www.flra.gov/api-docs
  - status: 404
    url: https://www.flra.gov/developers
  - status: 404
    url: https://www.flra.gov/jsonapi
  - status: 404
    url: https://www.flra.gov/.well-known/api-catalog
  - status: 200
    url: https://www.flra.gov/open-government
  - status: 200
    url: https://www.flra.gov/rss.xml
  reason: no-developer-program
  state: none
created: '2024-12-03'
description: The Federal Labor Relations Authority oversees the Federal service labor-management relations program. It administers the law that protects the right of employees of the Federal Government to organize, bargain collectively, and participate through labor organizations of their own choosing in decisions affecting them.
finops:
- has_sources: false
  method: generated
  name: Federal Labor Relations Authority Finops
  primary_unit: request
  service_category: API
  slug: federal-labor-relations-authority-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/federal-labor-relations-authority.png
layout: provider
modified: '2026-09-09'
name: Federal Labor Relations Authority
nav: Providers
network: true
overview: 'Federal Labor Relations Authority is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Labor, Labor-Relations, Collective-Bargaining, and Public Sector.


  Federal Labor Relations Authority''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Federal Labor Relations Authority Plans Pricing
  plan_count: 0
  slug: federal-labor-relations-authority-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Federal Labor Relations Authority Rate Limits
  slug: federal-labor-relations-authority-rate-limits
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 13.3
      score: 9.3
      weight: 0.15
    base: 9.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/federal-labor-relations-authority/federal-labor-relations-authority-2026-07-25T214321.png
security:
- kind: domain-security
  name: Federal Labor Relations Authority Domain Security
  slug: federal-labor-relations-authority-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: federal-labor-relations-authority
tags:
- Federal Government
- Labor
- Labor-Relations
- Collective-Bargaining
- Public Sector
- Government
- Legal
website: https://www.flra.gov/
---
