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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/recyda/security/recyda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recyda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.recyda.com
- group: company
  title: ''
  type: Blog
  url: https://www.recyda.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.recyda.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.recyda.com
- group: operate
  title: ''
  type: Support
  url: https://www.recyda.com/contact
created: '2026-07-17'
description: Recyda is a German software company offering an all-in-one platform for packaging sustainability and regulatory compliance. The platform centralizes packaging data, automates Extended Producer Responsibility (EPR) fee calculation and declaration across 20+ countries, and assesses packaging recyclability against standards such as the ZSVR Minimum Standard and EN 18120. It supports EU Packaging and Packaging Waste Regulation (PPWR) compliance, portfolio-wide assessments, and submission-ready reporting, turning weeks of manual compliance work into minutes. Recyda is trusted by global brands and is backed by venture firm Speedinvest.
image: https://app.recyda.com/static/img/og.png
layout: provider
modified: '2026-07-21'
name: Recyda
nav: Providers
network: true
overview: 'Recyda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Packaging, Sustainability, Compliance, and Epr.


  Recyda''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.83
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/recyda/recyda-2026-09-02T153118.png
security:
- kind: domain-security
  name: Recyda Domain Security
  slug: recyda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: recyda
tags:
- Company
- Packaging
- Sustainability
- Compliance
- Epr
- Recyclability
- RegTech
- ESG
website: https://www.recyda.com
---
