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
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://jokr.com/blog/
- group: auth
  href: https://artifacts.apis.io/jokr/security/jokr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jokr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jokr.it/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jokr.it/terms-n-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jokr.it/privacy-policy
created: '2026-07-17'
description: JOKR is an instant grocery and convenience delivery company headquartered in Luxembourg (JOKR S.a.r.L) that operates an online supermarket delivering fresh products and local brands to consumers within minutes or on a scheduled window through its mobile app. The service offers more than 10,000 products with AI-powered personalized recommendations and competitive supermarket pricing, and reports roughly 3 million app downloads and 5 million users. In Brazil it operates under the DAKI brand (soudaki.com), the leading online supermarket in cities including Sao Paulo and Belo Horizonte. JOKR is a consumer-facing quick-commerce business with no public developer API surface; this profile captures its identity and domain posture in the API Evangelist network. Backed by Balderton Capital, GGV Capital, and HV Capital.
image: https://static.wixstatic.com/media/aaf663_39c1f68df92c43cfa01b317f7d4a8e97~mv2.png
layout: provider
modified: '2026-10-06'
name: jokr
nav: Providers
network: true
overview: 'jokr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery Delivery, Quick Commerce, Instant Delivery, and Q-Commerce.


  jokr''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.51
  coverage:
    artifact_dirs: 5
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - luxembourg
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jokr/jokr-2026-07-25T223227.png
security:
- kind: domain-security
  name: jokr Domain Security
  slug: jokr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jokr
tags:
- Company
- Grocery Delivery
- Quick Commerce
- Instant Delivery
- Q-Commerce
- E-Commerce
- Retail
- Consumer
- Logistics
website: https://www.jokr.it/
---
