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
  type: Website
  url: https://homeday.de
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/homeday-de
- group: company
  title: ''
  type: Blog
  url: https://medium.com/homeday
- group: operate
  title: ''
  type: Support
  url: https://hilfe.homeday.de
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.homeday.de/de/datenschutz/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.homeday.de/de/agb/
- group: auth
  href: https://artifacts.apis.io/homeday/security/homeday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homeday-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/homeday/terms/homeday-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/homeday-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/homeday/privacy/homeday-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/homeday-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/homeday/eligibility/homeday-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/homeday-eligibility.yml
created: '2026-07-17'
description: Homeday is a German proptech real estate brokerage founded in 2015 and headquartered in Berlin, combining a nationwide network of local partner brokers with digital tools to help owners sell, buyers purchase, and both finance residential property across Germany. Its consumer products include free online and in-person property valuation, full-service sales brokerage, buyer representation, mortgage and financing brokerage through partner banks, and the Preisatlas transparent real estate price map for Germany. Homeday is backed by 500 Global and other investors. The company runs an active engineering organization on GitHub (homeday-de) publishing internal tooling, a Vue component library, design assets, and Ruby clients for third-party real estate APIs (ImmobilienScout24, onOffice), but does not currently publish a first-party public developer API or OpenAPI specification. This profile was added to the API Evangelist network as a venture-portfolio lead and enriched with identity,
  link-property, and domain-security signals.
image: https://www.homeday.de/media/pages/trust-elements/3452490923-1582548902/logo_homeday-logoicon-socialmedia.png
layout: provider
modified: '2026-07-19'
name: Homeday
nav: Providers
network: true
overview: 'Homeday is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Germany, and Brokerage.


  Homeday''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 20.6
      score: 9.1
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homeday/homeday-2026-07-25T221338.png
security:
- kind: domain-security
  name: Homeday Domain Security
  slug: homeday-domain-security
  summary_line: TLSv1.2 · DMARC
slug: homeday
tags:
- Company
- Real Estate
- PropTech
- Germany
- Brokerage
- Mortgage
- Property Valuation
website: https://homeday.de
---
