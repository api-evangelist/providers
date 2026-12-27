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
- group: company
  title: ''
  type: Website
  url: https://www.oferteo.pl
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oferteo.pl/cennik
- group: start
  title: ''
  type: SignUp
  url: https://www.oferteo.pl/rejestracja
- group: start
  title: ''
  type: Login
  url: https://www.oferteo.pl/logowanie
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oferteo.pl/regulamin.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oferteo.pl/polityka-ochrony-prywatnosci
- group: operate
  title: ''
  type: Support
  url: https://www.oferteo.pl/kontakt.html
- group: auth
  href: https://artifacts.apis.io/oferteo/security/oferteo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oferteo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/oferteo/well-known/oferteo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oferteo-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/oferteo/terms/oferteo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oferteo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oferteo/privacy/oferteo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oferteo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oferteo/eligibility/oferteo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oferteo-eligibility.yml
created: '2026-07-17'
description: Oferteo (oferteo.pl) is a Polish online services marketplace that connects people and businesses seeking services (Zlecający) with local contractors and service providers (Wykonawcy). Clients post a request across hundreds of categories — construction and renovation, IT, legal, health, events, transport and more — and matched providers respond with competitive quotes. The platform layers on verified reviews, a buyer-protection program (Ochrona Zlecających), and native iOS/Android apps for both sides of the marketplace. Oferteo operates nationwide across Poland and reports tens of millions of submitted requests and offers, millions of registered clients, and hundreds of thousands of registered providers. It was surfaced as a portfolio company of Point Nine and added to the API Evangelist network. No public developer API surface was found during enrichment; this profile currently carries verified identity, website link-properties, and infrastructure/security probes.
image: https://www.oferteo.pl/favicon.ico
layout: provider
modified: '2026-07-20'
name: Oferteo
nav: Providers
network: true
overview: 'Oferteo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Services, Poland, and Contractors.


  Oferteo''s developer surface includes pricing, signup flow, support, and 9 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oferteo/oferteo-2026-10-11T191219.png
security:
- kind: domain-security
  name: Oferteo Domain Security
  slug: oferteo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: oferteo
tags:
- Company
- Marketplace
- Services
- Poland
- Contractors
- Quotes
- Reviews
- Local Services
website: https://www.oferteo.pl
---
