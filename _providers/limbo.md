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
  url: https://limborevolution.com/
- group: company
  title: ''
  type: Blog
  url: https://content.viv.co/blog
- group: start
  title: ''
  type: SignUp
  url: https://content.viv.co/join-0
- group: start
  title: ''
  type: Login
  url: https://vivpowered.chargebeeportal.com
- group: other
  title: ''
  type: Research
  url: https://content.viv.co/research
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/limborevolution/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCowc1zZMykJbkw7P8cATy8Q
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/limborevolution/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/limborevolution/
- group: auth
  href: https://artifacts.apis.io/limbo/security/limbo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limbo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/limbo/llms/limbo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limbo-llms.txt
created: '2026-07-17'
description: Limbo is a direct-to-consumer digital weight-loss and metabolic-health program operated by Vitals in View, Inc., with subsidiaries in the UK (company no. 15047668) and Ireland (company no. 725671). Members wear a body-worn "energy sensor" that reads metabolic signals, and a companion app turns those readings into personalized, nudge-based guidance intended to change eating habits without calorie counting. The company is Seedcamp-backed, raised a seed round in September 2022, and is mid-rebrand from Limbo (limborevolution.com) to Viv (viv.co), with the marketing site now served from content.viv.co. Limbo publishes no public API, developer portal, SDK, or /.well-known/ discovery surface; this profile captures its identity and probed security posture only.
image: https://content.viv.co/hubfs/VIv%20green%20circle.png
layout: provider
modified: '2026-07-19'
name: Limbo
nav: Providers
network: true
overview: 'Limbo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Metabolic Health, and Weight Loss.


  Limbo''s developer surface includes engineering blog, signup flow, YouTube channel, and 8 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.86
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/limbo/limbo-2026-10-11T110455.png
security:
- kind: domain-security
  name: Limbo Domain Security
  slug: limbo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: limbo
tags:
- Company
- Health
- Digital Health
- Metabolic Health
- Weight Loss
- Wearables
- Consumer Health
- Consumer
website: https://limborevolution.com/
---
