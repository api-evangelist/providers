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
api_count: 8
apis:
- description: Core Python built-in modules and standard library.
  name: Python Standard Library
  slug: python-standard-library
- description: HTTP library for Python - elegant and simple HTTP requests.
  name: Requests
  slug: requests
- description: Lightweight WSGI web application framework.
  name: Flask
  slug: flask
- description: High-level Python web framework for rapid development.
  name: Django
  slug: django
- description: Data analysis and manipulation library.
  name: Pandas
  slug: pandas
- description: Fundamental package for scientific computing with Python.
  name: NumPy
  slug: numpy
- description: Modern, fast web framework for building APIs with Python 3.7+.
  name: FastAPI
  slug: fastapi
- description: SQL toolkit and Object-Relational Mapping (ORM) library.
  name: SQLAlchemy
  slug: sqlalchemy
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/python/plans/python-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/python-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/python/rate-limits/python-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/python-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/python/finops/python-finops.yml
  title: ''
  type: FinOps
  url: finops/python-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://pyfound.blogspot.com/feeds/posts/default
- group: auth
  href: https://artifacts.apis.io/python/security/python-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/python-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thepsf
- group: company
  title: ''
  type: Website
  url: https://www.python.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.python.org/3/
- group: operate
  title: ''
  type: Community
  url: https://www.python.org/community/
created: '2024-01-01'
description: A collection of commonly used Python APIs and libraries including the standard library and popular frameworks like Flask, Django, FastAPI, Pandas, and NumPy.
finops:
- has_sources: false
  method: generated
  name: Python Standard Library and Popular Finops
  primary_unit: request
  service_category: API
  slug: python-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/python.png
layout: provider
modified: '2026-10-06'
name: Python Standard Library and Popular
nav: Providers
network: true
overview: 'Python Standard Library and Popular is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Framework, Library, Programming Language, and Python.


  Python Standard Library and Popular''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Python Standard Library and Popular Plans Pricing
  plan_count: 3
  slug: python-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Python Standard Library and Popular Rate Limits
  slug: python-rate-limits
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 10.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 44.6
    operational_transparency: 11.9
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/python/python-2026-06-20T192330.png
security:
- kind: domain-security
  name: Python Standard Library and Popular Domain Security
  slug: python-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: python
tags:
- Framework
- Library
- Programming Language
- Python
website: https://www.python.org
---
