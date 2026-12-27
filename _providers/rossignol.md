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
  url: https://rossignol.com/
- group: operate
  title: ''
  type: Support
  url: https://www.rossignol.com/us-en/ls-contact-us.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.rossignol.com/us-en/faq-page.html
- group: company
  title: ''
  type: Blog
  url: https://www.rossignol.com/us-en/news/show
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rossignol.com/us-en/ls-privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rossignol.com/us-en/ls-terms-conditions.html
- group: auth
  href: https://artifacts.apis.io/rossignol/security/rossignol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rossignol-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rossignol/terms/rossignol-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rossignol-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rossignol/privacy/rossignol-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rossignol-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rossignol/eligibility/rossignol-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rossignol-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rossignol/ai-preferences/rossignol-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rossignol-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rossignol/data-license/rossignol-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rossignol-data-license.yml
created: '2026-07-17'
description: Rossignol is a French outdoor sports equipment and apparel manufacturer (Rossignol Group), one of the world's best-known makers of alpine skis, cross-country skis, snowboards, bindings, boots, poles, helmets and goggles, alongside a growing range of apparel, footwear, mountain bikes and accessories. Founded in Voiron, France, the company sells direct-to-consumer through localized e-commerce storefronts across 40+ countries and regions. It was surfaced as a portfolio company of IDG Capital and added to the API Evangelist network; this pass enriched it as a consumer brand with a public e-commerce presence but no public developer, API, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rossignol.png
layout: provider
modified: '2026-07-21'
name: Rossignol
nav: Providers
network: true
overview: 'Rossignol is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, E-Commerce, and Sporting Goods.


  Rossignol''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rossignol/rossignol-2026-09-02T154137.png
security:
- kind: domain-security
  name: Rossignol Domain Security
  slug: rossignol-domain-security
  summary_line: TLSv1.2 · DMARC
slug: rossignol
tags:
- Company
- Consumer
- Retail
- E-Commerce
- Sporting Goods
- Outdoor
- Apparel
- Winter Sports
website: https://rossignol.com/
---
