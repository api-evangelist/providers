---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
  href: https://artifacts.apis.io/katalistai/plans/katalistai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/katalistai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://katalist.ai
- group: start
  title: ''
  type: SignUp
  url: https://app.katalist.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://katalist.ai/katalist-pricing
- group: company
  title: ''
  type: Blog
  url: https://katalist.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://help.katalist.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://katalist.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/katalistai/security/katalistai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/katalistai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/katalistai/privacy/katalistai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/katalistai-privacy-policy.yml
created: '2026-07-17'
description: Katalist is an AI-powered storyboarding and video platform that turns scripts and ideas into visual stories with consistent characters and scenes. Founded in 2023, it converts scripts (CSV, Word, PowerPoint) into storyboards in one click, keeps characters consistent across shots, lets creators customize framing, angles, poses and scenes, and includes a video studio that layers voiceover, music and sound effects. It targets filmmakers, directors, advertisers, content creators, animators and educators looking to move from concept to visualized story faster. Backed by 500 Global, Katalist is a consumer/creative generative-AI SaaS accessed through its web application; it does not currently publish a public developer API, OpenAPI definition, or developer documentation surface.
image: https://cdn.prod.website-files.com/6468ed584d728a73522a74ce/65ad18b2ad020b9b39255b41_Katalist.svg
layout: provider
modified: '2026-07-19'
name: KatalistAI
nav: Providers
network: true
overview: 'KatalistAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Storyboarding, and Video.


  KatalistAI''s developer surface includes signup flow, pricing, engineering blog, support, and 5 more developer resources.'
plans:
- name: KatalistAI Plans Pricing
  plan_count: 7
  slug: katalistai-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 17.9
      score: 5.5
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.72
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/katalistai/katalistai-2026-07-25T223521.png
security:
- kind: domain-security
  name: KatalistAI Domain Security
  slug: katalistai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: katalistai
tags:
- Company
- Artificial Intelligence
- Generative AI
- Storyboarding
- Video
- Content Creation
- Filmmaking
- Creative Tools
- Software-as-a-Service
website: https://katalist.ai
---
