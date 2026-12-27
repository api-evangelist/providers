---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WABCO's fleet management and telematics capabilities, now delivered through ZF's Commercial Vehicle Control Systems division. Provides remote diagnostics, vehicle connectivity, real-time fleet trackin
  name: WABCO Fleet Management API
  slug: wabco-fleet-management
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/wabco-holdings/plans/wabco-holdings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wabco-holdings-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wabco-holdings/rate-limits/wabco-holdings-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wabco-holdings-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wabco-holdings/finops/wabco-holdings-finops.yml
  title: ''
  type: FinOps
  url: finops/wabco-holdings-finops.yml
- group: other
  title: ZF Friedrichshafen
  type: ParentCompany
  url: https://apis.io/providers/zf-friedrichshafen/
- group: auth
  href: https://artifacts.apis.io/wabco-holdings/security/wabco-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wabco-holdings-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WABCO
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wabco
- group: company
  title: ''
  type: Website
  url: https://www.wabco-holdings.com
- group: start
  title: ''
  type: Portal
  url: https://wabco-solutioncentre.com
- group: company
  title: ''
  type: Blog
  url: https://www.wabco-holdings.com/news
created: '2025-03-01'
description: WABCO Holdings was a leading global supplier of technologies and services that improve the safety, efficiency, and connectivity of commercial vehicles. The company developed advanced braking, stability, suspension, and transmission automation systems. WABCO was acquired by ZF Friedrichshafen in 2020 and now operates as ZF's Commercial Vehicle Control Systems division, continuing to serve OEMs, fleets, and aftermarket customers worldwide with integrated telematics, fleet management, and vehicle safety technologies.
finops:
- has_sources: false
  method: generated
  name: WABCO Holdings Finops
  primary_unit: request
  service_category: API
  slug: wabco-holdings-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wabco-holdings.png
jsonld:
- class_count: 33
  name: Wabco Holdings Context
  property_count: 2
  slug: wabco-holdings-context
layout: provider
modified: '2026-05-03'
name: WABCO Holdings
nav: Providers
network: true
overview: 'WABCO Holdings is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Commercial Vehicles, Fleet Management, Telematics, Safety Systems, and Transportation.


  The WABCO Holdings catalog on APIs.io includes 1 JSON-LD context.


  WABCO Holdings'' developer surface includes developer portal, engineering blog, and 8 more developer resources.'
plans:
- name: WABCO Holdings Plans Pricing
  plan_count: 3
  slug: wabco-holdings-plans-pricing
press:
- date: ''
  title: WABCO and Mobileye Introduce Advanced Driver ...
  url: https://www.oemoffhighway.com/electronics/smart-systems/automated-systems/press-release/12259947/wabco-and-mobileye-introduce-advanced-driver-assistance-system-and-road-experience-management-technology
- date: ''
  title: ZF Presseinformation
  url: https://press.zf.com/press/media/en/press_media/2020/pdf_1/kits_4/global_en_de_2/zf_vitrual_media_talk_cv/tx2020-10-06_PI-ZF-CV_Virtual_Media_Talk__en.pdf
- date: ''
  title: ZF Launches Advanced WABCO TOOLBOX PLUS ...
  url: https://www.prnewswire.com/news-releases/zf-launches-advanced-wabco-toolbox-plus-diagnostic-software-301093170.html
- date: ''
  title: WABCO Holdings Inc.
  url: https://www.sec.gov/Archives/edgar/data/1390844/000139084420000003/wbc10k12312019.htm
- date: ''
  title: WABCO Holdings Inc. Business Report FY ended Dec. 2017
  url: https://www.marklines.com/en/top500/cf/s500_370_hl2017
random_paper: 25
rate_limits:
- limit_count: 5
  name: WABCO Holdings Rate Limits
  slug: wabco-holdings-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    base: 16.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.21
  coverage:
    artifact_dirs: 11
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 19.8
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wabco-holdings/wabco-holdings-2026-06-20T201202.png
security:
- kind: domain-security
  name: WABCO Holdings Domain Security
  slug: wabco-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wabco-holdings
tags:
- Commercial Vehicles
- Fleet Management
- Telematics
- Safety Systems
- Transportation
- Fortune 1000
website: https://www.wabco-holdings.com
---
