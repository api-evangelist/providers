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
  href: https://artifacts.apis.io/polyup/security/polyup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polyup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://letsmod.com
- group: company
  title: ''
  type: Blog
  url: https://medium.com/polyup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/letsmod
- group: operate
  title: ''
  type: Support
  url: mailto:help@letsmod.com
- group: agent
  href: https://artifacts.apis.io/polyup/llms/polyup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polyup-llms.txt
created: '2026-07-17'
description: Let'sMOD (formerly Polyup) is a Sunnyvale, California company founded in 2015 that builds a consumer platform where users aged 8 and up can play, modify, remix, and share short 3D microgames and AI-powered interactive memes. Originally a computational-thinking and math learning tool under the Polyup brand, the product has evolved into a generative-AI-driven microgame and viral-content community at letsmod.com. Let'sMOD is a 500 Global portfolio company. It exposes no public developer API, SDK, or developer portal today; its public GitHub organization contains only internal CLI tooling and configuration. This profile was added to the API Evangelist network as a portfolio lead and enriched via live domain-security probing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/polyup.png
layout: provider
modified: '2026-07-20'
name: Polyup
nav: Providers
network: true
overview: 'Polyup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, Gaming, Generative AI, and Consumer.


  Polyup''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 18.4
      score: 1.0
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.95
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 5.0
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
screenshot: https://apis.io/screenshots/polyup/polyup-2026-09-02T151712.png
security:
- kind: domain-security
  name: Polyup Domain Security
  slug: polyup-domain-security
  summary_line: TLSv1.3 · DMARC
slug: polyup
tags:
- Company
- EdTech
- Gaming
- Generative AI
- Consumer
- Metaverse
website: https://letsmod.com
---
