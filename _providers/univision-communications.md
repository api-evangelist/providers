---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 3
apis:
- description: ViX is the world's largest Spanish-language streaming service offering over 65,000 hours of content across free (ad-supported) and premium subscription tiers. ViX provides programmatic advertising acc
  name: ViX Streaming Platform
  slug: vix-streaming
- description: TelevisaUnivision's advertising technology platform enables brands and agencies to reach U.S. Spanish-speaking and bilingual audiences through data-driven linear TV, addressable TV, connected TV (ViX)
  name: TelevisaUnivision Advertising Platform
  slug: advertising-platform
- description: Uforia is the largest Spanish-language audio platform in the United States, operating 40 radio stations and delivering streaming audio content. It provides advertisers access to the U.S. Hispanic audi
  name: Uforia Audio Platform
  slug: uforia-audio
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/univision-communications/json-ld/univision-communications-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/univision-communications-context.jsonld
- group: design
  href: https://artifacts.apis.io/univision-communications/vocabulary/univision-communications-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/univision-communications-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/univision-communications/hosts/univision-communications-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/univision-communications-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corporate.televisaunivision.com/terms-of-use/
- group: start
  title: ''
  type: SignUp
  url: https://corporate.televisaunivision.com/press/2017/07/11/registering-year-year-audience-gains-unimas-attracted-total-viewers-2-adults-18-49-adults-18-34/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corporate.televisaunivision.com/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://corporate.televisaunivision.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://corporate.televisaunivision.com/our-company/leadership/
- group: docs
  title: ''
  type: Documentation
  url: https://help.televisaunivision.com/
- group: commercial
  href: https://artifacts.apis.io/univision-communications/plans/univision-communications-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/univision-communications-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/univision-communications/rate-limits/univision-communications-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/univision-communications-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/univision-communications/finops/univision-communications-finops.yml
  title: ''
  type: FinOps
  url: finops/univision-communications-finops.yml
- group: auth
  href: https://artifacts.apis.io/univision-communications/security/univision-communications-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/univision-communications-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corporate.televisaunivision.com
- group: company
  title: ''
  type: About
  url: https://corporate.televisaunivision.com/our-company/
- group: company
  title: ''
  type: Blog
  url: https://corporate.televisaunivision.com/press/press-releases/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/televisaunivision
- group: build
  title: ''
  type: GitHub
  url: https://github.com/televisa-univision
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/univision-communications/refs/heads/main/vocabulary/univision-communications-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/univision-communications/refs/heads/main/json-ld/univision-communications-context.jsonld
coverage:
  checked: '2026-12-19'
  detail: Corporate website provides only HTML pages with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://corporate.televisaunivision.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-24'
description: TelevisaUnivision (formerly Univision Communications) is the world's leading Spanish-language media company, operating television networks (Univision, UniMás, TUDN, Galavisión), the ViX streaming platform, Uforia audio platform, and a suite of advanced advertising technology solutions. The company serves advertisers and media partners through programmatic ad platforms, first-party audience data, and content partnerships rather than a public developer API.
finops:
- has_sources: true
  method: generated
  name: TelevisaUnivision (Univision Communications) Finops
  primary_unit: ''
  service_category: Media and Advertising
  slug: univision-communications-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/univision-communications.png
jsonld:
- class_count: 24
  name: Univision Communications Context
  property_count: 27
  slug: univision-communications-context
layout: provider
modified: '2026-05-03'
name: TelevisaUnivision (Univision Communications)
nav: Providers
network: true
overview: 'TelevisaUnivision (Univision Communications) is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Streaming, Hispanic, Advertising, and Television.


  The TelevisaUnivision (Univision Communications) catalog on APIs.io includes 1 JSON-LD context.


  TelevisaUnivision (Univision Communications)''s developer surface includes signup flow, documentation, engineering blog, GitHub presence, and 16 more developer resources.'
plans:
- name: TelevisaUnivision (Univision Communications) Plans Pricing
  plan_count: 1
  slug: univision-communications-plans-pricing
press:
- date: ''
  title: Veritone® Announces Multi-Market Agreement with Univision ...
  url: https://financialpost.com/pmn/press-releases-pmn/business-wire-news-releases-pmn/veritone-announces-multi-market-agreement-with-univision-radio-network-to-provide-near-real-time-intelligence-for-ad-campaigns-and-branded-solutions
- date: ''
  title: Univision Local Media Joins the Sinclair and ...
  url: https://www.nexstar.tv/univision-local-media-joins-sinclair-nexstar-consortium-promote-broadcast-spectrum-aggregation-innovation-monetization/
- date: ''
  title: Univision Partners With Google to Transform Its Business ...
  url: https://www.googlecloudpresscorner.com/2021-04-26-Univision-Partners-With-Google-to-Transform-Its-Business-and-Become-the-Media-Company-of-Tomorrow
- date: ''
  title: Univision Partners With Google to Transform Its Business ...
  url: https://www.prnewswire.com/news-releases/univision-partners-with-google-to-transform-its-business-and-become-the-media-company-of-tomorrow-301276246.html
- date: ''
  title: Veritone® Announces Multi-Market Agreement with Univision ...
  url: https://investors.veritone.com/news-events/press-releases/detail/167/veritone-announces-multi-market-agreement-with-univision-radio-network-to-provide-near-real-time-intelligence-for-ad-campaigns-and-branded-solutions
random_paper: 34
rate_limits:
- limit_count: 1
  name: TelevisaUnivision (Univision Communications) Rate Limits
  slug: univision-communications-rate-limits
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.43
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 17.5
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 15.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/univision-communications/univision-communications-2026-06-20T200411.png
security:
- kind: domain-security
  name: TelevisaUnivision (Univision Communications) Domain Security
  slug: univision-communications-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: univision-communications
tags:
- Media
- Streaming
- Hispanic
- Advertising
- Television
- Radio
- Content
website: https://corporate.televisaunivision.com
---
