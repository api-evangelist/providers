---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/django/security/django-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/django-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/django/security/django-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/django-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/django-software-foundation
- group: company
  title: ''
  type: Website
  url: https://www.djangoproject.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.djangoproject.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/django/django
- group: company
  title: ''
  type: Blog
  url: https://www.djangoproject.com/rss/weblog/
created: '2025-01-01'
description: A high-level Python web framework that encourages rapid development and clean, pragmatic design. Django follows the model-template-views architectural pattern and includes an ORM, automatic admin interface, robust template system, and quick internationalization support. The current release line is Django 6.0, supported by the non-profit Django Software Foundation, and it powers some of the busiest websites globally.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/django.png
layout: provider
modified: '2026-04-28'
name: Django
nav: Providers
network: true
overview: 'Django is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Backend, MVC, ORM, Python, and Web Framework.


  Django''s developer surface includes documentation, engineering blog, and 5 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.21
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/django/django-2026-06-20T180055.png
security:
- kind: domain-security
  name: Django Domain Security
  slug: django-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Django Vulnerability Disclosure
  slug: django-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: django
tags:
- Backend
- MVC
- ORM
- Python
- Web Framework
website: https://www.djangoproject.com/
---
