---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ai-build/plans/ai-build-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ai-build-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://ai-build.com/type/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://ai-build.com/type/news/feed/
- group: auth
  href: https://artifacts.apis.io/ai-build/security/ai-build-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-build-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ai-build.com
- group: company
  title: ''
  type: About
  url: https://ai-build.com/company/
- group: commercial
  title: ''
  type: Pricing
  url: https://ai-build.com/aibuild-os-pricing/
- group: company
  title: ''
  type: Blog
  url: https://ai-build.com/type/blog/
- group: operate
  title: ''
  type: Support
  url: https://ai-build.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ai-build.com/aibuild-website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai-build.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ai-build/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ai_build
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCDPXj-ulWvZnVwQNVVfq2_Q
- group: commercial
  href: https://artifacts.apis.io/ai-build/terms/ai-build-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ai-build-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ai-build/privacy/ai-build-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ai-build-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ai-build/eligibility/ai-build-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ai-build-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ai-build/ai-preferences/ai-build-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ai-build-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ai-build/data-license/ai-build-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ai-build-data-license.yml
created: '2026-07-17'
description: AI Build (Aibuild) is a London and Silicon Valley based software company, founded in 2015, that is transforming additive manufacturing with agentic AI. Its flagship Aibuild OS is an autonomous engineering platform whose computer-use AI operates CAD, CAE, and CAM software the way a human engineer would, carrying work from design intent through to manufacturing-ready output. Aibuild CAM provides toolpathing for large-format and robotic 3D printing, CNC machining, mould design, and analysis, while Aibuild FETS delivers finite element thermomechanical simulation. The company is a portfolio company of Seedcamp and SuperSeed and appears in the API Evangelist network as a company profile; it currently publishes no public API or developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ai-build.png
layout: provider
modified: '2026-10-06'
name: AI Build
nav: Providers
network: true
overview: 'AI Build is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Artificial Intelligence, Manufacturing, and Robotics.


  AI Build''s developer surface includes engineering blog, pricing, support, YouTube channel, and 15 more developer resources.'
plans:
- name: AI Build Plans Pricing
  plan_count: 5
  slug: ai-build-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 19.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.66
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.7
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
screenshot: https://apis.io/screenshots/ai-build/ai-build-2026-07-25T195336.png
security:
- kind: domain-security
  name: AI Build Domain Security
  slug: ai-build-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ai-build
tags:
- Company
- 3D Printing
- Artificial Intelligence
- Manufacturing
- Robotics
- CAD
- CAM
- Software
website: https://ai-build.com
---
