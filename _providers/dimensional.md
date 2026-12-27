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
  url: https://www.dimensional.me/
- group: company
  title: ''
  type: Blog
  url: https://about.dimensional.me/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.dimensional.me/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.dimensional.me/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:hello@dimensional.me
- group: auth
  href: https://artifacts.apis.io/dimensional/security/dimensional-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dimensional-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dimensional/terms/dimensional-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dimensional-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dimensional/privacy/dimensional-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dimensional-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dimensional/eligibility/dimensional-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dimensional-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dimensional/ai-preferences/dimensional-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dimensional-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dimensional/data-license/dimensional-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dimensional-data-license.yml
created: '2026-07-17'
description: Dimensional is a Toronto-based personality-science company whose consumer mobile app assesses more than 200 traits across 15 dimensions — including cognition, values, communication styles, interests, love styles, attachment style, conflict resolution, strengths, and political ideology — to build detailed personality profiles. Users compare results with friends and explore relationship compatibility, positioning the product against social-media highlight reels in favor of authentic connection. The app is available on iOS with an Android beta, and the company is backed by Bloomberg Beta. No public API, SDK, or developer platform is published at this time; this profile captures the company's public web and security surface.
image: https://www.dimensional.me/favicon.png
layout: provider
modified: '2026-07-18'
name: Dimensional
nav: Providers
network: true
overview: 'Dimensional is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personality Science, Psychology, Consumer, and Mobile App.


  Dimensional''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 11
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
    artifact_dirs: 9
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
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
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
screenshot: https://apis.io/screenshots/dimensional/dimensional-2026-07-25T212039.png
security:
- kind: domain-security
  name: Dimensional Domain Security
  slug: dimensional-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dimensional
tags:
- Company
- Personality Science
- Psychology
- Consumer
- Mobile App
- Social
- Relationships
- Assessment
website: https://www.dimensional.me/
---
