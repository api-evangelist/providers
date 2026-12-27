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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/gonkbot-com/llms/gonkbot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gonkbot-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gonkbot-com/well-known/gonkbot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gonkbot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gonkbot-com/hosts/gonkbot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gonkbot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gonkbot-com/vendors/gonkbot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gonkbot-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gonkbot-com/security/gonkbot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gonkbot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gonkbot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gonkbot.com/index.md
- group: docs
  title: ''
  type: APIReference
  url: https://gonkbot.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://gonkbot.com/#how
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gonkbot.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gonkbot.com/terms
created: '2026-11-10'
description: Gonkbot is a golf round-logging and coaching memory service for AI assistants. It allows golfers to narrate holes conversationally, stores structured data, computes statistics, trends, and unofficial handicap math, and provides post-round coaching reviews with persistent player profiles. The service integrates with ChatGPT, Claude, and other AI platforms to enhance the golfing experience.
image: https://gonkbot.com/brand/hero-putting.jpg
layout: provider
modified: '2026-11-10'
name: Gonkbot
nav: Providers
network: true
overview: 'Gonkbot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Golf, AI Assistant, Scorecards, Handicap, and Remote MCP.


  Gonkbot''s developer surface includes documentation, API reference, getting-started guide, and 8 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 12.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gonkbot-com/gonkbot-com-2026-12-08T212841.png
security:
- kind: domain-security
  name: Gonkbot Domain Security
  slug: gonkbot-com-domain-security
  summary_line: TLSv1.3
slug: gonkbot-com
tags:
- Golf
- AI Assistant
- Scorecards
- Handicap
- Remote MCP
- Integration
website: https://gonkbot.com/
---
