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
  url: https://egab.co
- group: auth
  href: https://artifacts.apis.io/egab/security/egab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/egab-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/egab/llms/egab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/egab-llms.txt
- group: company
  title: ''
  type: About
  url: https://www.egab.co/about
- group: operate
  title: ''
  type: Support
  url: https://www.egab.co/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.egab.co/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.egab.co/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.egab.co/terms-conditions
- group: start
  title: ''
  type: SignUp
  url: https://app.egab.co/auth/journalist?action=signup
- group: start
  title: ''
  type: Login
  url: https://app.egab.co/auth/journalist
- group: commercial
  href: https://artifacts.apis.io/egab/terms/egab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/egab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/egab/privacy/egab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/egab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/egab/eligibility/egab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/egab-eligibility.yml
created: '2026-07-17'
description: Egab is a journalism platform founded in late 2020 and headquartered in Cairo, Egypt, that connects local journalists across the Global South — the Middle East, Africa, and beyond (60+ countries) — with international media outlets. It specializes in solutions journalism, offering journalists mentoring, editorial support, skills development, and fair compensation from pitch to publication, while giving newsrooms cost-efficient access to authentic, exclusive stories and diverse local contributors without flying in reporters.
image: https://cdn.prod.website-files.com/690ce1e6f0839cc2541ed34f/69557070762b9f9bd91c12a7_default%20egab.png
layout: provider
modified: '2026-07-19'
name: Egab
nav: Providers
network: true
overview: 'Egab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Journalism, Media, News, and Solutions Journalism.


  Egab''s developer surface includes support, engineering blog, signup flow, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 10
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
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 11.7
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
screenshot: https://apis.io/screenshots/egab/egab-2026-07-25T212951.png
security:
- kind: domain-security
  name: Egab Domain Security
  slug: egab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: egab
tags:
- Company
- Journalism
- Media
- News
- Solutions Journalism
- Global South
- Publishing
- Newsrooms
- Content Marketplace
website: https://egab.co
---
