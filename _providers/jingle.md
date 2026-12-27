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
  href: https://artifacts.apis.io/jingle/security/jingle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jingle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jingle-app.com/
- group: company
  title: ''
  type: Blog
  url: https://www.jingle-app.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jingle-app.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.jingle-app.com/merchants
- group: operate
  title: ''
  type: Support
  url: mailto:support@jingle-app.com
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/jingle-quick-services/id1613771626
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.jingle.consumerapp
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/digitalJingle
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/jingle.app
created: '2026-07-17'
description: Jingle is a consumer marketplace mobile app for fast, direct local deliveries from mobile stores and services — "shops-on-wheels" — operating in the San Francisco Bay Area. Users sign up with a phone number (no password) and enable push notifications to be alerted when their favorite mobile vendors are nearby — artisanal food trucks, farmers'-market sellers, and one-click services such as bike repair, car wash, manicures, pedicures, and knife sharpening — then request a "jingle" to summon them. Deliveries are handled directly by the businesses themselves, cutting out delivery middlemen. Merchants use the app at their discretion to broadcast their presence to nearby neighborhoods, and residential complexes can partner to bring vendors on-site. Jingle is a portfolio company of Bessemer Venture Partners. The company publishes no public API, developer portal, or SDK; this profile captures its public consumer and merchant surface.
image: https://static1.squarespace.com/static/651dd5eb181fde0f253fdaf5/t/66247ef8e2542b7b45b2d5fb/1713667833018/jinglelogo.png?format=1500w
layout: provider
modified: '2026-07-19'
name: Jingle
nav: Providers
network: true
overview: 'Jingle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Delivery, Marketplace, and Local Commerce.


  Jingle''s developer surface includes engineering blog, signup flow, support, and 7 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.66
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jingle/jingle-2026-07-25T223155.png
security:
- kind: domain-security
  name: Jingle Domain Security
  slug: jingle-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jingle
tags:
- Company
- Consumer
- Delivery
- Marketplace
- Local Commerce
- Mobile App
- Logistics
- On-Demand
- San Francisco
website: https://www.jingle-app.com/
---
