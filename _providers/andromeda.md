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
  href: https://artifacts.apis.io/andromeda/security/andromeda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andromeda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://andromedarobotics.ai
- group: company
  title: ''
  type: Blog
  url: https://andromedarobotics.ai/news
- group: operate
  title: ''
  type: Support
  url: https://andromedarobotics.ai/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://andromedarobotics.ai/get-an-abi
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://andromedarobotics.ai/privacy-policy-2025
- group: other
  href: https://artifacts.apis.io/andromeda/privacy/andromeda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/andromeda-privacy-policy.yml
created: '2026-07-17'
description: Andromeda is a robotics company building personalised humanoid robot companions for aged care and assisted living. Its flagship robot, Abi, adapts to each resident's personality, ability, and language to provide social connection, conversation, and engagement that improves resident mood and wellbeing while extending care-team capacity. Founded by Grace Brown and backed by Forerunner Ventures and Paradigm, Andromeda has deployed Abi across aged-care providers in Australia and the United States (partners include mecwacare and Medical & Aged Care Group) and has been featured by the BBC, CNN, Forbes, and ABC Australia. The company currently publishes a public marketing and news site but no developer platform, API, or public technical documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/andromeda.png
layout: provider
modified: '2026-07-17'
name: Andromeda
nav: Providers
network: true
overview: 'Andromeda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Humanoid Robots, Aged Care, and Assisted Living.


  Andromeda''s developer surface includes engineering blog, support, signup flow, and 4 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.81
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/andromeda/andromeda-2026-07-25T200228.png
security:
- kind: domain-security
  name: Andromeda Domain Security
  slug: andromeda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: andromeda
tags:
- Company
- Robotics
- Humanoid Robots
- Aged Care
- Assisted Living
- Elder Care
- AI Companion
- Healthcare
website: https://andromedarobotics.ai
---
