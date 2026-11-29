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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: REST API for PDF generation (HTML, URL, visual-editor templates) and image generation. Bearer-token auth via API key. Regional endpoints improve latency.
  name: APITemplate.io REST API
  slug: rest
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/apitemplate/security/apitemplate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apitemplate-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apitemplate-io
- group: company
  title: ''
  type: Website
  url: https://apitemplate.io/
- group: docs
  title: ''
  type: Documentation
  url: https://apitemplate.io/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://apitemplate.io/pricing/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/apitemplateio
- group: commercial
  href: https://artifacts.apis.io/apitemplate/plans/apitemplate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apitemplate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apitemplate/rate-limits/apitemplate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apitemplate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apitemplate/finops/apitemplate-finops.yml
  title: ''
  type: FinOps
  url: finops/apitemplate-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://apitemplate.io/feed/
created: '2026-05-08'
description: APITemplate.io is a templating service that auto-generates PDFs and images programmatically from HTML/CSS templates with Jinja2-style data binding. Drag-and-drop visual editor; sync and async generation with webhooks; regional endpoints in US, EU, Singapore and Australia. SDKs for Python, JavaScript, PHP, C# and Java.
finops:
- has_sources: true
  method: generated
  name: APITemplate.io Finops
  primary_unit: plan-month
  service_category: Document Generation
  slug: apitemplate-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apitemplate.png
layout: provider
modified: '2026-05-08'
name: APITemplate.io
nav: Providers
network: true
overview: 'APITemplate.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Document Generation, PDF, Image, Templates, and Jinja2.


  APITemplate.io''s developer surface includes documentation, pricing, GitHub presence, engineering blog, and 6 more developer resources.'
plans:
- name: APITemplate.io Plans Pricing
  plan_count: 8
  slug: apitemplate-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: APITemplate.io Rate Limits
  slug: apitemplate-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 19.0
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apitemplate/apitemplate-2026-06-20T172257.png
security:
- kind: domain-security
  name: APITemplate.io Domain Security
  slug: apitemplate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apitemplate
tags:
- Document Generation
- PDF
- Image
- Templates
- Jinja2
website: https://apitemplate.io/
---
