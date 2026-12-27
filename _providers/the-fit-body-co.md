---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/the-fit-body-co/security/the-fit-body-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-fit-body-co-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/the-fit-body-co/well-known/the-fit-body-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-fit-body-co-well-known.yml
- group: auth
  href: https://artifacts.apis.io/the-fit-body-co/authentication/the-fit-body-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-fit-body-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/the-fit-body-co/scopes/the-fit-body-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/the-fit-body-co-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://fitbody.mx
created: '2026-07-17'
description: The Fit Body Co (Fitbody) is a Mexican direct-to-consumer sports nutrition and dietary supplements brand selling isolated and hydrolyzed protein powders, creatine, vitamins, and wellness products, along with digital recipe guides, through a Shopify-based online storefront at fitbody.mx. It is a portfolio company of 500 Global. As an e-commerce retail brand it publishes no public developer API, developer portal, SDK, or API documentation; this API Evangelist profile captures its company identity and domain-security posture rather than an API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-fit-body-co.png
layout: provider
modified: '2026-07-21'
name: The Fit Body Co
nav: Providers
network: true
overview: 'The Fit Body Co is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports Nutrition, Dietary Supplements, E-Commerce, and Health and Wellness.


  The Fit Body Co''s developer surface includes authentication and 4 more developer resources.'
random_paper: 19
scopes:
- name: The Fit Body Co Scopes
  scope_count: 4
  slug: the-fit-body-co-scopes
  summary_line: 4 scopes
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 12.1
      score: 14.6
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.24
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-fit-body-co/the-fit-body-co-2026-09-02T163357.png
security:
- kind: authentication
  name: The Fit Body Co Authentication
  slug: the-fit-body-co-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: The Fit Body Co Domain Security
  slug: the-fit-body-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-fit-body-co
tags:
- Company
- Sports Nutrition
- Dietary Supplements
- E-Commerce
- Health and Wellness
- Consumer Products
- Mexico
- Shopify
website: https://fitbody.mx
---
