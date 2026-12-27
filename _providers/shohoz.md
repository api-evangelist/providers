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
- group: auth
  href: https://artifacts.apis.io/shohoz/security/shohoz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shohoz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shohoz.com
- group: company
  title: ''
  type: Blog
  url: https://www.shohoz.com/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.shohoz.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shohoz.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shohoz.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/shohoz/terms/shohoz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shohoz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shohoz/privacy/shohoz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shohoz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shohoz/eligibility/shohoz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shohoz-eligibility.yml
created: '2026-07-17'
description: Shohoz (Shohoj Limited) is a Bangladeshi consumer technology platform and digital super-app, billed as Bangladesh's largest online ticket destination. Founded in 2014 as an online ticketing service, it lets users book bus, train, air, launch (ferry), event, and movie tickets from its website and mobile apps, and expanded into ride-hailing (car and motorbike), on-demand delivery, and other everyday services. The company reports 10M+ users, 250M+ tickets sold, and 1,000+ transport and merchant partners across 3,000+ routes. Shohoz is a technology-first business but does not publish a public developer program, API reference, SDKs, or documentation surface; this profile captures its public identity and domain-security posture for the API Evangelist network.
image: https://www.shohoz.com/assets/img/shohoz_logo_fb.png
layout: provider
modified: '2026-07-21'
name: Shohoz
nav: Providers
network: true
overview: 'Shohoz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ticketing, Ride Hailing, Mobility, and Travel.


  Shohoz''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - bangladesh
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.8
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
screenshot: https://apis.io/screenshots/shohoz/shohoz-2026-09-02T155249.png
security:
- kind: domain-security
  name: Shohoz Domain Security
  slug: shohoz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shohoz
tags:
- Company
- Ticketing
- Ride Hailing
- Mobility
- Travel
- Transportation
- Delivery
- Bangladesh
- Consumer
website: https://shohoz.com
---
