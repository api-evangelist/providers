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
  url: https://www.worldview.space
- group: operate
  title: ''
  type: Support
  url: https://www.worldview.space/contact
- group: company
  title: ''
  type: Blog
  url: https://www.worldview.space/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.termly.io/document/terms-of-use-for-website/d1fdbae4-86c3-4502-8539-eed15567a232
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.termly.io/document/privacy-policy/5f9abeb4-820c-4e7b-86d7-942948997968
- group: agent
  href: https://artifacts.apis.io/world-view/llms/world-view-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/world-view-llms.txt
- group: auth
  href: https://artifacts.apis.io/world-view/security/world-view-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/world-view-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/world-view/terms/world-view-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/world-view-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/world-view/privacy/world-view-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/world-view-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/world-view/eligibility/world-view-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/world-view-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/world-view/ai-preferences/world-view-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/world-view-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/world-view/data-license/world-view-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/world-view-data-license.yml
created: '2026-07-17'
description: World View (World View Enterprises) is a Tucson, Arizona-based stratospheric balloon company focused on remote sensing and persistent intelligence, surveillance, and reconnaissance (ISR). Its uncrewed high-altitude balloons carry EO/FMV, IR, SAR, and hyperspectral sensors for defense, government, and commercial missions. Acquired by Ondas Holdings in 2026, it now operates as part of the Ondas Sentinel multi-domain intelligence platform, with partnerships including Palantir and Sierra Nevada Corporation. World View publishes no public developer program or API.
image: https://cdn.prod.website-files.com/64236d0eb149436157b67ff5/6a511449866173c888241665_ondas-webclip.gif
layout: provider
modified: '2026-07-21'
name: World View
nav: Providers
network: true
overview: 'World View is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Aerospace, Stratospheric Balloons, and Remote Sensing.


  World View''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.66
  coverage:
    artifact_dirs: 12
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.7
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
screenshot: https://apis.io/screenshots/world-view/world-view-2026-09-02T170956.png
security:
- kind: domain-security
  name: World View Domain Security
  slug: world-view-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: world-view
tags:
- Company
- Enterprise
- Aerospace
- Stratospheric Balloons
- Remote Sensing
- Defense
- ISR
website: https://www.worldview.space
---
