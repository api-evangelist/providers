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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API enabling independent insurance agencies to generate homeowners insurance quotes, bind policies, manage endorsements, and process renewals programmatically. Agencies can build custom interface
  name: Openly Quote & Bind API
  slug: openly-quote-bind-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/openly/security/openly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.openly.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/openly-insurance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openlyllc
- group: company
  title: ''
  type: Blog
  url: https://openly.com/the-open-door
- group: commercial
  title: ''
  type: Pricing
  url: https://openly.com/homeowners
- group: operate
  title: ''
  type: StatusPage
  url: https://status.openly.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/openlyllc
- group: commercial
  href: https://artifacts.apis.io/openly/plans/openly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openly/rate-limits/openly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openly/finops/openly-finops.yml
  title: ''
  type: FinOps
  url: finops/openly-finops.yml
created: '2026-06-13'
description: Openly is an independent agent home insurance platform founded in 2017 and headquartered in Boston, Massachusetts. The company provides REST APIs for generating homeowners insurance quotes, binding policies, managing endorsements, and processing renewals. Openly operates as a general agency and program administrator, enabling tech-savvy independent agencies to build custom interfaces and plug into the Openly platform on the backend. The platform leverages actuarial science, machine learning, and advanced technology to provide fully underwritten quotes in seconds, supporting primary residences, secondary and seasonal homes, and landlord (rented-to-others) policies with coverage up to $5M guaranteed replacement cost.
finops:
- has_sources: false
  method: generated
  name: Openly Finops
  primary_unit: ''
  service_category: ''
  slug: openly-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openly.png
layout: provider
modified: '2026-06-13'
name: Openly
nav: Providers
network: true
overview: 'Openly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Home Insurance, Quotes, Bind, and Policy.


  Openly''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Openly Plans Pricing
  plan_count: 2
  slug: openly-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Openly Rate Limits
  slug: openly-rate-limits
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 16.6
      score: 7.0
      weight: 0.15
    base: 15.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openly/openly-2026-06-20T191015.png
security:
- kind: domain-security
  name: Openly Domain Security
  slug: openly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openly
tags:
- Insurance
- Home Insurance
- Quotes
- Bind
- Policy
- Endorsements
- Renewal
- Insurtech
website: https://openly.com/
---
