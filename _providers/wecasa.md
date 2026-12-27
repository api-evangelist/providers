---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/wecasa/plans/wecasa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wecasa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wecasa/rate-limits/wecasa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wecasa-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.wecasa.fr/
- group: operate
  title: ''
  type: Support
  url: https://help.wecasa.fr/fr/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.wecasa.fr/en/
- group: company
  title: ''
  type: Blog
  url: https://www.wecasa.fr/mag/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wecasa
- group: start
  title: ''
  type: SignUp
  url: https://www.wecasa.fr/pro
- group: start
  title: ''
  type: Login
  url: https://www.wecasa.fr/customer-area/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wecasa.fr/page/conditions-generales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wecasa.fr/page/politique-confidentialite
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.wecasa.fr/page/mentions-legales
- group: operate
  title: ''
  type: Contact
  url: https://www.wecasa.fr/page/contact
- group: company
  title: ''
  type: Careers
  url: https://careers.wecasa.fr/
- group: build
  href: https://artifacts.apis.io/wecasa/packages/wecasa-packages.yml
  title: ''
  type: Packages
  url: packages/wecasa-packages.yml
- group: auth
  href: https://artifacts.apis.io/wecasa/security/wecasa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wecasa-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wecasa/llms/wecasa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wecasa-llms.txt
- group: commercial
  href: https://artifacts.apis.io/wecasa/terms/wecasa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wecasa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wecasa/privacy/wecasa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wecasa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wecasa/eligibility/wecasa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wecasa-eligibility.yml
coverage:
  checked: '2026-08-17'
  detail: Wecasa ships software only as an end-user product — a consumer booking app and a separate Wecasa Pro app for professionals — and every candidate developer hostname (api., developers., developer., docs., app., admin., partners.wecasa.fr) fails to resolve in DNS at all, so there is no portal, reference or contract to read; the /pro "become a partner" funnel is a human recruitment form that hands the professional a mobile app, not a partner API.
  evidence:
  - status: 200
    url: https://www.wecasa.fr/pro
  - status: 404
    url: https://www.wecasa.fr/openapi.json
  - status: 404
    url: https://www.wecasa.fr/graphql
  - status: 404
    url: https://www.wecasa.fr/llms.txt
  - status: 404
    url: https://www.wecasa.fr/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: Wecasa is a French on-demand home-services marketplace that connects households with vetted independent professionals who deliver the service at the customer's home. Its catalogue spans household cleaning and ironing, childcare and babysitting, mobile hairdressing, at-home beauty and nail care, massage and wellness, and personal fitness coaching. Customers book, schedule and pay through the Wecasa web site or the iOS/Android app; the professionals who fulfil the work run their business through the separate Wecasa Pro app. Founded in France and backed by Serena, the company operates in France, the United Kingdom, Germany, Austria and Switzerland. Wecasa publishes no public developer program, API reference or machine-readable contract — the platform is a consumer application and a partner-onboarding funnel, not a developer product.
image: https://www.wecasa.fr/assets/wecasa-social-logo-6c1be70d86b862e2d55d6968f50c56a9b37fc182ecadbfb12e1cad6ca8206a58.jpg
layout: provider
modified: '2026-08-17'
name: Wecasa
nav: Providers
network: true
overview: 'Wecasa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Marketplace, Home Services, and Beauty and Wellness.


  Wecasa''s developer surface includes support, engineering blog, signup flow, and 17 more developer resources.'
plans:
- name: Wecasa Plans Pricing
  plan_count: 0
  slug: wecasa-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Wecasa Rate Limits
  slug: wecasa-rate-limits
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.68
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wecasa/wecasa-2026-09-02T170541.png
security:
- kind: domain-security
  name: Wecasa Domain Security
  slug: wecasa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wecasa
tags:
- Company
- Consumer
- Marketplace
- Home Services
- Beauty and Wellness
- Cleaning
- Childcare
- On-Demand
- France
- Mobile App
website: https://www.wecasa.fr/
---
