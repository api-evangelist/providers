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
- group: auth
  href: https://artifacts.apis.io/masterclass/security/masterclass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/masterclass-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/masterclass/llms/masterclass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/masterclass-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://www.masterclass.com/help-center
- group: commercial
  title: ''
  type: Pricing
  url: https://www.masterclass.com/checkout
- group: company
  title: ''
  type: Blog
  url: https://www.masterclass.com/articles
- group: company
  title: ''
  type: Website
  url: https://www.masterclass.com
created: '2026-07-17'
description: MasterClass is an online education streaming platform where members learn from a roster of 200+ world-renowned instructors across categories including Arts & Entertainment, Business, Design & Style, Sports & Gaming, Writing, Food, Music, Science & Tech, Home & Lifestyle, Community & Government, and Wellness. Content is delivered as video lessons with downloadable workbooks on web, iOS, Android, Apple TV, Roku, and Amazon Fire TV under Standard, Plus, and Premium membership plans. Newer offerings include MasterClass at Work, MasterClass On Call, and the AI-native MasterClass Executive program. Founded by David Rogier; backed by Atomico, Bloomberg Beta, and IVP. MasterClass exposes no public developer API — it is a consumer edtech product, not an API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/masterclass.png
layout: provider
modified: '2026-07-20'
name: MasterClass
nav: Providers
network: true
overview: 'MasterClass is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, Education, E-Learning, and Streaming.


  MasterClass'' developer surface includes support, pricing, engineering blog, and 3 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.21
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/masterclass/masterclass-2026-07-25T230343.png
security:
- kind: domain-security
  name: MasterClass Domain Security
  slug: masterclass-domain-security
  summary_line: TLSv1.3 · DMARC
slug: masterclass
tags:
- Company
- EdTech
- Education
- E-Learning
- Streaming
- Video
- Professional Development
website: https://www.masterclass.com
---
