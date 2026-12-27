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
  href: https://artifacts.apis.io/lala/plans/lala-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lala-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://meetlala.io
- group: commercial
  title: ''
  type: Pricing
  url: https://meetlala.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.meetlala.io/login
- group: start
  title: ''
  type: Login
  url: https://app.meetlala.io/login
- group: operate
  title: ''
  type: Support
  url: mailto:info@meetlala.io
- group: operate
  title: ''
  type: FAQ
  url: https://meetlala.io/#faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meetlala
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/meetlala
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/meetlala.io
- group: company
  title: ''
  type: Twitter
  url: https://x.com/meetlala.io
- group: auth
  href: https://artifacts.apis.io/lala/security/lala-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lala-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lala/llms/lala-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lala-llms.txt
created: '2026-07-17'
description: Lala (meetlala.io) is an AI content platform for educators that turns recordings of online classes into publishable social media content. Instructors either host lessons natively on Lala's own video-call product or upload an existing recording by file or link, and Lala automatically curates short-form Reels in Instagram and TikTok aspect ratios, assembles packaged courses, and returns a transcription and summary after each class. It is sold in three tiers -- Free, Pro and Enterprise -- metered on upload minutes, video-call participants and Reels generated per class, and is aimed at tutors, music instructors, teacherpreneurs, schools and universities. Lala is a 500 Global portfolio company that came out of the 500 Georgia program. As of July 2026 Lala publishes no public API, developer portal, SDKs or machine-readable API description.
image: https://meetlala.io/assets/images/og-image.png
layout: provider
modified: '2026-07-19'
name: Lala
nav: Providers
network: true
overview: 'Lala is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Artificial Intelligence, and Video.


  Lala''s developer surface includes pricing, signup flow, support, FAQ, and 9 more developer resources.'
plans:
- name: Lala Plans Pricing
  plan_count: 3
  slug: lala-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 18.4
      score: 1.0
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lala/lala-2026-07-25T224437.png
security:
- kind: domain-security
  name: Lala Domain Security
  slug: lala-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lala
tags:
- Company
- Education
- EdTech
- Artificial Intelligence
- Video
- Content Generation
- Social Media
- Transcription
- E-Learning
website: https://meetlala.io
---
