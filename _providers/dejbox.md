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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public OAuth2 / OpenID Connect authorization server (Ory-style) backing the Refectory (Dejbox) consumer and B2B applications. Advertises a standards-compliant OpenID discovery document with authorizat
  name: Refectory Identity (OAuth2 / OpenID Connect)
  slug: refectory-identity-oauth2-openid-connect
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.refectory.fr/blog/
- group: auth
  href: https://artifacts.apis.io/dejbox/security/dejbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dejbox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.refectory.fr/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@refectory.fr
- group: agent
  href: https://artifacts.apis.io/dejbox/llms/dejbox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dejbox-llms.txt
- group: agent
  href: https://artifacts.apis.io/dejbox/well-known/dejbox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dejbox-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dejbox/authentication/dejbox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dejbox-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dejbox/scopes/dejbox-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dejbox-scopes.yml
- group: design
  href: https://artifacts.apis.io/dejbox/conformance/dejbox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dejbox-conformance.yml
created: '2026-07-17'
description: Dejbox is a French corporate-catering company founded in Lille in 2015 by Adrien Verhack and Vincent Dupied, acquired by the Carrefour Group in January 2020 and since rebranded as Refectory (refectory.fr). It delivers prepared, seasonal meals to employees of companies located in the peripheral zones of major French cities via a digital canteen (click-and-collect precommande before 10:30) and connected self-service fridges, controlling 100% of its value chain through its own Manufactures and a national network of 23 logistics hubs. Originally surfaced as a Partech portfolio company, it operates in Bordeaux, Grenoble, Lille, Lyon, Nantes, Paris and other French cities. Its consumer platform runs on a public OAuth2/OIDC identity server (customers.refectory.fr) and an API gateway (gateway.refectory.fr).
image: https://www.refectory.fr/_nuxt/icons/512x512.0114ee25.png
layout: provider
modified: '2026-10-06'
name: Dejbox (Refectory)
nav: Providers
network: true
overview: 'Dejbox (Refectory) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food & Agritech, Corporate Catering, Food Delivery, and B2B.


  Dejbox (Refectory)''s developer surface includes engineering blog, support, authentication, and 6 more developer resources.'
random_paper: 36
scopes:
- name: Dejbox (Refectory) Scopes
  scope_count: 3
  slug: dejbox-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 11.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.57
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 12.6
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dejbox/dejbox-2026-07-25T211637.png
security:
- kind: authentication
  name: Dejbox (Refectory) Authentication
  slug: dejbox-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Dejbox (Refectory) Domain Security
  slug: dejbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dejbox
tags:
- Company
- Food & Agritech
- Corporate Catering
- Food Delivery
- B2B
- France
- Meal Delivery
- OAuth
- Authentication
website: https://www.refectory.fr/
---
