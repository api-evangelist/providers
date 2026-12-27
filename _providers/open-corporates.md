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
  score: 13.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API providing access to the world's largest open database of companies. Search and retrieve company registration data, officer information, corporate filings, and jurisdiction data across more th
  name: OpenCorporates API
  slug: open-corporates-api
- description: Data on corporate entities and directors in many countries
  name: OpenCorporates
  slug: opencorporates
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/open-corporates/security/open-corporates-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-corporates-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opencorporates.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.opencorporates.com/documentation/API-Reference
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/openc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/opencorporates
- group: company
  title: ''
  type: Blog
  url: https://blog.opencorporates.com
- group: commercial
  title: ''
  type: Pricing
  url: https://opencorporates.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opencorporates.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/opencorporates
- group: commercial
  href: https://artifacts.apis.io/open-corporates/plans/open-corporates-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-corporates-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-corporates/rate-limits/open-corporates-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-corporates-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-corporates/finops/open-corporates-finops.yml
  title: ''
  type: FinOps
  url: finops/open-corporates-finops.yml
created: 2026-06-13
description: OpenCorporates is the world's largest open database of companies, providing a REST API for searching and retrieving company registration data, officer information, and corporate filings globally across more than 140 jurisdictions. The API enables access to company details, director and officer records, statutory filings, and corporate groupings, making it a primary resource for compliance, due diligence, investigative journalism, and corporate transparency.
finops:
- has_sources: false
  method: generated
  name: OpenCorporates Finops
  primary_unit: ''
  service_category: ''
  slug: open-corporates-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-corporates.png
layout: provider
modified: '2026-06-13'
name: OpenCorporates
nav: Providers
network: true
overview: 'OpenCorporates is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Companies, Corporate Data, Business Intelligence, Compliance, and Due Diligence.


  OpenCorporates'' developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: OpenCorporates Plans Pricing
  plan_count: 6
  slug: open-corporates-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 9
  name: OpenCorporates Rate Limits
  slug: open-corporates-rate-limits
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 22.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 20.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/open-corporates/open-corporates-2026-06-20T190736.png
security:
- kind: domain-security
  name: OpenCorporates Domain Security
  slug: open-corporates-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: open-corporates
tags:
- Companies
- Corporate Data
- Business Intelligence
- Compliance
- Due Diligence
- Officers
- Filings
- Corporate Transparency
- Open Data
website: https://opencorporates.com
---
