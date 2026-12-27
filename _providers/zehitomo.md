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
  url: https://zehitomo.com
- group: company
  title: ''
  type: Blog
  url: https://www.zehitomo.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.zehitomo.com/hc/ja
- group: start
  title: ''
  type: Login
  url: https://www.zehitomo.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zehitomo.com/static/pdf/terms-of-use-clients-20250303.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zehitomo.com/static/pdf/privacy-policy-20260604.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zehitomo
- group: auth
  href: https://artifacts.apis.io/zehitomo/security/zehitomo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zehitomo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zehitomo/terms/zehitomo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zehitomo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zehitomo/privacy/zehitomo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zehitomo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zehitomo/eligibility/zehitomo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zehitomo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zehitomo/ai-preferences/zehitomo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zehitomo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zehitomo/data-license/zehitomo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zehitomo-data-license.yml
created: '2026-07-17'
description: Zehitomo is a Tokyo-based online marketplace that matches consumers in Japan with local professionals across hundreds of service categories — including photographers, personal trainers, house cleaners, graphic and web designers, videographers, tax accountants, interpreters, construction and repair trades, and business consultants. Clients describe the job they need done and receive quotes and proposals from vetted local pros, while professionals pay to respond to matched leads. Founded in 2015 and backed by 500 Global, Zehitomo runs a consumer-facing web and mobile product; it does not publish a public developer API, SDK, or developer portal.
image: https://res.cloudinary.com/zehitomo/image/upload/v1652747398/assets/openGraphLogo.png
layout: provider
modified: '2026-07-21'
name: Zehitomo
nav: Providers
network: true
overview: 'Zehitomo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Local Services, Marketplace, Japan, and Professional Services.


  Zehitomo''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.7
  coverage:
    artifact_dirs: 11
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
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 14.7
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
screenshot: https://apis.io/screenshots/zehitomo/zehitomo-2026-09-02T171540.png
security:
- kind: domain-security
  name: Zehitomo Domain Security
  slug: zehitomo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zehitomo
tags:
- Company
- Local Services
- Marketplace
- Japan
- Professional Services
- Matching
- Gig Economy
- Consumer
website: https://zehitomo.com
---
