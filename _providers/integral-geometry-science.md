---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/integral-geometry-science/security/integral-geometry-science-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/integral-geometry-science-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.igs-group.com/
- group: operate
  title: ''
  type: Support
  url: https://www.igs-group.com/en/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.igs-group.com/en/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.igs-group.com/en/news
- group: agent
  href: https://artifacts.apis.io/integral-geometry-science/llms/integral-geometry-science-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/integral-geometry-science-llms.txt
- group: commercial
  href: https://artifacts.apis.io/integral-geometry-science/plans/integral-geometry-science-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/integral-geometry-science-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/integral-geometry-science/rate-limits/integral-geometry-science-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/integral-geometry-science-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/integral-geometry-science/privacy/integral-geometry-science-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/integral-geometry-science-privacy-policy.yml
coverage:
  checked: '2026-08-23'
  detail: 'IGS sells microwave-imaging instruments and diagnostic systems, not software: its complete 306-URL sitemap carries no developer, docs, or API path in any of its three locales, and /openapi.json, /api-docs, /llms.txt and every /.well-known/ path return a real 404 on www.igs-group.com.'
  evidence:
  - status: 200
    url: https://www.igs-group.com/sitemap-igs-group-9rjqA-0.xml
  - status: 404
    url: https://www.igs-group.com/openapi.json
  - status: 404
    url: https://www.igs-group.com/.well-known/agent-card.json
  - status: 404
    url: https://www.igs-group.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-23'
description: 'Integral Geometry Science Inc. (IGS) is a Kobe University deep-tech spinout founded on 2 April 2012 by Dr. Kenjiro Kimura, who published the first analytical solution to the inverse problem of wave scattering. IGS turns that mathematics into measurement hardware and imaging software that makes the inside of an object visible without cutting it open: microwave mammography for painless, radiation-free breast cancer screening (designated under Japan''s Sakigake scheme), non-destructive current-density imaging for rechargeable battery inspection, walk-through security screening for concealed hazardous materials, and rebar corrosion and fracture inspection for civil infrastructure. The company is headquartered in Kobe, Hyogo, Japan, holds patents across Japan, the United States, China and Europe, and is backed by SBI Investment and Japan''s NEDO deep-tech program. IGS sells instruments and diagnostic systems to hospitals, manufacturers and infrastructure operators; it publishes
  no public developer program, API, or SDK.'
image: https://www.igs-group.com/images/ogp.png
layout: provider
modified: '2026-08-23'
name: Integral Geometry Science
nav: Providers
network: true
overview: 'Integral Geometry Science is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Medical Imaging, Healthcare, and Batteries.


  Integral Geometry Science''s developer surface includes support, engineering blog, and 7 more developer resources.'
plans:
- name: Integral Geometry Science Plans Pricing
  plan_count: 0
  slug: integral-geometry-science-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Integral Geometry Science Rate Limits
  slug: integral-geometry-science-rate-limits
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/integral-geometry-science/integral-geometry-science-2026-09-02T145910.png
security:
- kind: domain-security
  name: Integral Geometry Science Domain Security
  slug: integral-geometry-science-domain-security
  summary_line: TLSv1.3 · HSTS
slug: integral-geometry-science
tags:
- Company
- Medical Devices
- Medical Imaging
- Healthcare
- Batteries
- Non-Destructive Testing
- Security Screening
- Infrastructure
- Deep Tech
- Hardware
- Japan
website: https://www.igs-group.com/
---
