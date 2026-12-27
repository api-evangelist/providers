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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://aim.vision/news
- group: operate
  href: https://artifacts.apis.io/aim/rate-limits/aim-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aim-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/aim/packages/aim-packages.yml
  title: ''
  type: Packages
  url: packages/aim-packages.yml
- group: company
  title: ''
  type: Website
  url: https://aim.vision/
- group: company
  title: ''
  type: About
  url: https://aim.vision/about
- group: operate
  title: ''
  type: FAQ
  url: https://aim.vision/faqs
- group: company
  title: ''
  type: News
  url: https://aim.vision/news
- group: company
  title: ''
  type: Careers
  url: https://aim.vision/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aim.vision/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aim.vision/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aim-intelligent-machines
- group: company
  title: ''
  type: Twitter
  url: https://x.com/scale_earth
- group: agent
  href: https://artifacts.apis.io/aim/llms/aim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aim-llms.txt
- group: auth
  href: https://artifacts.apis.io/aim/security/aim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aim-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aim/plans/aim-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aim-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/aim/terms/aim-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aim-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aim/privacy/aim-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aim-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aim/eligibility/aim-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aim-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aim/ai-preferences/aim-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aim-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aim/data-license/aim-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aim-data-license.yml
coverage:
  checked: '2026-09-14'
  detail: AIM Intelligent Machines sells an autonomous-earthmoving retrofit kit through equipment dealers, and its entire public web surface is the eight marketing and legal pages listed in its own sitemap.xml — there is no docs, api, developer or app subdomain (all fail to resolve), no GitHub organization, and every contract and .well-known path probed on aim.vision and www.aim.vision returns a hard 404.
  evidence:
  - status: 200
    url: https://aim.vision/sitemap.xml
  - status: 0
    url: https://docs.aim.vision/
  - status: 0
    url: https://api.aim.vision/
  - status: 404
    url: https://aim.vision/openapi.json
  - status: 404
    url: https://aim.vision/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/aim-intelligent-machines
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: AIM (AIM Intelligent Machines) is a Redmond, Washington robotics and artificial-intelligence company building autonomous earthmoving for mining, construction and defense. Its plug-and-play retrofit kit converts existing heavy equipment — excavators, bulldozers, haul trucks — into self-operating machines regardless of make, model, size or age, while preserving the OEM warranty, pairing rugged onboard hardware and 360-degree camera-based perception with a tablet-based control interface and a "Site Intelligence" analytics dashboard for remote fleet tasking, terrain mapping and productivity reporting. Founded in 2021 by engineers from Waymo, SpaceX, Google, Tesla, Apple, Microsoft, Trimble and Hexagon, AIM is backed by General Catalyst (partners Quentin Clark and Max Rimpel), Khosla Ventures, DCVC, Human Capital, Ironspring Ventures and Mantis, and has announced a strategic partnership with Komatsu and a LiDAR partnership with Ouster. AIM sells through equipment dealers rather than
  a self-serve product, and as of this pass publishes no public developer program, API reference, SDK or machine-readable contract of any kind — its entire public web surface is eight marketing and legal pages.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aim.png
layout: provider
modified: '2026-09-14'
name: AIM Intelligent Machines
nav: Providers
network: true
overview: 'AIM Intelligent Machines is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Robotics, Autonomy, and Heavy Equipment.


  AIM Intelligent Machines'' developer surface includes engineering blog, FAQ, product news, and 17 more developer resources.'
plans:
- name: AIM Intelligent Machines Plans Pricing
  plan_count: 0
  slug: aim-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: AIM Intelligent Machines Rate Limits
  slug: aim-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.79
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aim/aim-2026-10-11T093328.png
security:
- kind: domain-security
  name: AIM Intelligent Machines Domain Security
  slug: aim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aim
tags:
- Company
- Artificial Intelligence
- Robotics
- Autonomy
- Heavy Equipment
- Earthmoving
- Mining
- Construction
- Defense
- General Catalyst Portfolio
website: https://aim.vision/
---
