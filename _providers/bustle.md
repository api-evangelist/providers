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
  type: Blog
  url: https://www.bdg.com/news
- group: company
  title: ''
  type: Website
  url: https://bdg.com
- group: company
  title: ''
  type: About
  url: https://bdg.com/the-company
- group: operate
  title: ''
  type: Support
  url: https://bdg.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bdg.com/info/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bdg.com/info/terms-of-service
- group: auth
  href: https://artifacts.apis.io/bustle/security/bustle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bustle-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bustle/terms/bustle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bustle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bustle/privacy/bustle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bustle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bustle/eligibility/bustle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bustle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bustle/ai-preferences/bustle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bustle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bustle/data-license/bustle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bustle-data-license.yml
created: '2026-07-17'
description: Bustle is the flagship lifestyle and culture publication of Bustle Digital Group (BDG), a New York-based digital media company that moves culture forward through premium editorial content, social storytelling, and live experiences. BDG operates a portfolio of eight brands - Bustle, NYLON, Scary Mommy, W Magazine, Inverse, The Zoe Report, Romper, and Elite Daily - spanning lifestyle, fashion, parenting, entertainment, and luxury. The company produces award-winning branded content and campaigns through its BDG Studios and BDGx experiential arm. Bustle is a consumer media publisher rather than an API provider; this profile is maintained in the API Evangelist network as a company/portfolio lead, and no public developer API or specification has been identified on its properties.
image: https://imgix.bustle.com/uploads/image/2026/3/12/1b21221c/bdg_2026_share.png?w=1200&h=630&fit=crop&fm=jpg
layout: provider
modified: '2026-10-06'
name: Bustle
nav: Providers
network: true
overview: 'Bustle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Digital Publishing, Content, and Lifestyle.


  Bustle''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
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
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.9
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
screenshot: https://apis.io/screenshots/bustle/bustle-2026-07-25T204116.png
security:
- kind: domain-security
  name: Bustle Domain Security
  slug: bustle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bustle
tags:
- Company
- Media
- Digital Publishing
- Content
- Lifestyle
- Entertainment
- Advertising
- Consumer
website: https://bdg.com
---
