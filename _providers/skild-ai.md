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
  href: https://artifacts.apis.io/skild-ai/security/skild-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skild-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skild.ai
- group: company
  title: ''
  type: Blog
  url: https://www.skild.ai/blogs
- group: company
  title: ''
  type: Careers
  url: https://www.skild.ai/career
- group: operate
  title: ''
  type: Contact
  url: https://www.skild.ai/contact
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SkildAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skild-ai
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/skild.ai
created: '2026-05-23'
description: 'Skild AI is a Pittsburgh-founded robotics AI company developing the Skild Brain, a general-purpose, omni-bodied physical AI system intended to control many different robot embodiments across many tasks without being tied to a specific hardware design. The company is initially targeting three application platforms: security and inspection robots that can navigate dangerous environments, mobile manipulation systems combining grasping and navigation, and autonomous packing with dexterous skills. Skild publishes a research blog discussing topics such as learning from humans and video data. The company is backed by Sequoia, General Catalyst, Felicis, SoftBank, Bezos Expeditions, and other investors. Skild AI does not currently publish a public API, SDK, model weights, or developer documentation; commercial engagement appears to run through direct partnerships and pilots.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skild-ai.png
layout: provider
modified: '2026-05-23'
name: Skild AI
nav: Providers
network: true
overview: 'Skild AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Foundation Models, Embodied AI, Robot Brain, and General-Purpose Robotics.


  Skild AI''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 17.9
      score: 3.3
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.09
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skild-ai/skild-ai-2026-06-20T194007.png
security:
- kind: domain-security
  name: Skild AI Domain Security
  slug: skild-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skild-ai
tags:
- Robotics
- Foundation Models
- Embodied AI
- Robot Brain
- General-Purpose Robotics
- Mobile Manipulation
- Security Robots
- Inspection Robots
- Learning From Video
- Pittsburgh
- Skild Brain
website: https://www.skild.ai
---
