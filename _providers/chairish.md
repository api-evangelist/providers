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
- group: other
  href: https://artifacts.apis.io/chairish/hosts/chairish-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chairish-hosts.yml
- group: other
  href: https://artifacts.apis.io/chairish/vendors/chairish-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chairish-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.chairish.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chairish.com/pages/privacy-request
- group: company
  title: ''
  type: Blog
  url: https://www.chairish.com/blog/
- group: auth
  href: https://artifacts.apis.io/chairish/security/chairish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chairish-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chairish.com
- group: other
  href: https://artifacts.apis.io/chairish/privacy/chairish-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chairish-privacy-policy.yml
coverage:
  checked: '2026-10-08'
  detail: No public developer documentation or API specification was found; attempts to fetch OpenAPI at https://api.chairish.com/openapi.json returned HTTP 410.
  evidence:
  - status: 410
    url: https://api.chairish.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: Chairish is an online marketplace for buying and selling vintage and used furniture, decor, and art. It connects collectors and designers with curated, high-quality pieces, offering a curated shopping experience and a platform for sellers to consign items. The site features a wide range of categories including furniture, lighting, rugs, and accessories, emphasizing style and sustainability.
image: https://chairish-prod-static-images.freetls.fastly.net/logos/logo-1200-630.jpg
layout: provider
modified: '2026-10-07'
name: Chairish
nav: Providers
network: true
overview: 'Chairish is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Vintage, Furniture, E-Commerce, and Art.


  Chairish''s developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.57
  coverage:
    artifact_dirs: 10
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
  previous_composite: 7.6
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/chairish/chairish-2026-11-03T123805.png
security:
- kind: domain-security
  name: Chairish Domain Security
  slug: chairish-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: chairish
tags:
- Marketplace
- Vintage
- Furniture
- E-Commerce
- Art
website: https://www.chairish.com
---
