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
  url: https://wattpad.com
- group: operate
  title: ''
  type: Support
  url: https://support.wattpad.com/hc
- group: company
  title: ''
  type: Blog
  url: https://company.wattpad.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Wattpad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.wattpad.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.wattpad.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://www.wattpad.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wattpad.com/
- group: design
  href: https://artifacts.apis.io/wattpad/lifecycle/wattpad-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wattpad-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/wattpad/llms/wattpad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wattpad-llms.txt
- group: auth
  href: https://artifacts.apis.io/wattpad/security/wattpad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wattpad-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/wattpad/terms/wattpad-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wattpad-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wattpad/privacy/wattpad-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wattpad-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wattpad/eligibility/wattpad-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wattpad-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wattpad/ai-preferences/wattpad-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wattpad-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wattpad/data-license/wattpad-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wattpad-data-license.yml
created: '2026-07-17'
description: Wattpad is a Toronto-based social storytelling platform where a global community of more than 90 million writers and readers create, share, and read serialized original fiction across every genre. Founded in 2006 and acquired by Naver (WEBTOON) in 2021, Wattpad extends its stories into publishing, film, and TV through Wattpad WEBTOON Studios. Wattpad formerly operated a public developer API (developer.wattpad.com), but public access was discontinued around April 2018 and the API is now internal-only, so this profile captures the company's web properties and operational surface rather than an active API program.
image: https://images.squarespace-cdn.com/content/5f1b3f20d14261210b6a0a7e/18dfb9b8-8ade-433d-8937-96589517bd8d/Media-Kit_Box_Logos_V1.jpg
layout: provider
modified: '2026-07-21'
name: Wattpad
nav: Providers
network: true
overview: 'Wattpad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Storytelling, Publishing, and Entertainment.


  Wattpad''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.45
  coverage:
    artifact_dirs: 13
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
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wattpad/wattpad-2026-09-02T170456.png
security:
- kind: domain-security
  name: Wattpad Domain Security
  slug: wattpad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wattpad
tags:
- Company
- Consumer
- Storytelling
- Publishing
- Entertainment
- Media
- Social Network
- Books
website: https://wattpad.com
---
