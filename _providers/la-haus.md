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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/la-haus/security/la-haus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/la-haus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lahaus.com/
- group: company
  title: ''
  type: About
  url: https://www.lahaus.com/quienes-somos
- group: company
  title: ''
  type: Blog
  url: https://www.lahaus.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.lahaus.com/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/la-haus
- group: operate
  title: ''
  type: Support
  url: https://www.lahaus.com/centro-de-ayuda
- group: start
  title: ''
  type: Login
  url: https://www.lahaus.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lahaus.com/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lahaus.com/politicas-tratamiento-datos
- group: other
  title: ''
  type: Cookies
  url: https://www.lahaus.com/static/politica-cookies-co-v1
- group: company
  title: ''
  type: Careers
  url: https://www.lahaus.com/trabaja-con-nosotros
- group: build
  title: ''
  type: Tools
  url: https://www.lahaus.com/herramientas
- group: docs
  title: ''
  type: Guides
  url: https://www.lahaus.com/guias-inmobiliarias
- group: build
  href: https://artifacts.apis.io/la-haus/packages/la-haus-packages.yml
  title: ''
  type: Packages
  url: packages/la-haus-packages.yml
- group: agent
  href: https://artifacts.apis.io/la-haus/llms/la-haus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/la-haus-llms.txt
- group: commercial
  href: https://artifacts.apis.io/la-haus/terms/la-haus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/la-haus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/la-haus/privacy/la-haus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/la-haus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/la-haus/eligibility/la-haus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/la-haus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/la-haus/ai-preferences/la-haus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/la-haus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/la-haus/data-license/la-haus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/la-haus-data-license.yml
created: '2026-08-04'
description: 'La Haus is a Latin American proptech company, founded in 2017 and headquartered in Medellín and Bogotá, Colombia, that operates the residential real-estate marketplaces lahaus.com (Colombia) and lahaus.mx (Mexico) together with an in-house brokerage. The platform lists de-duplicated, verified new-construction and resale housing from vetted developers, adds mortgage and down-payment simulators, buyer guides and an AI assistant, and takes buyers through negotiation and closing at no cost to the buyer. It has raised more than $135M in equity plus debt facilities from Kaszek, NFX, Acrew Capital, Greenspring Associates, SoftBank and Bezos Expeditions. La Haus publishes NO public developer portal, API documentation, SDK or machine-readable contract: the consumer sites are server-rendered applications whose /api/* paths are disallowed in robots.txt, and api.lahaus.com is a private AWS API Gateway that answers every anonymous request with MissingAuthenticationToken. Partner/portal
  syndication runs through access-controlled marketing feed integrations (Trovit). This profile therefore records the company''s public web surface and security posture rather than an API surface.'
image: https://media.lahaus.com/statics/static/images/open-graph-tags/Colombia.png
layout: provider
modified: '2026-08-04'
name: La Haus
nav: Providers
network: true
overview: 'La Haus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Marketplace, and Housing.


  La Haus'' developer surface includes engineering blog, support, tooling, and 18 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.3
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: La Haus Domain Security
  slug: la-haus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: la-haus
tags:
- Company
- Real Estate
- PropTech
- Marketplace
- Housing
- Mortgage
- Brokerage
- Latin America
- Colombia
- Mexico
website: https://www.lahaus.com/
---
