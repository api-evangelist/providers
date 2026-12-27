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
    markdown_negotiation: true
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
  score: 16.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/worldku-com/llms/worldku-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worldku-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/worldku-com/well-known/worldku-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/worldku-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/worldku-com/hosts/worldku-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/worldku-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/worldku-com/vendors/worldku-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/worldku-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/worldku-com/security/worldku-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldku-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://worldku.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.worldku.com/en/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.worldku.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.worldku.com/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.worldku.com/en/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.worldku.com/en/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://help.worldku.com
created: '2026-11-28'
description: Worldku provides a personal AI platform that remembers your interactions, offers chat, journaling, radio, geo‑recognition, fishing games, and board games. Users can add photos, manage memories, and access the AI via web or console. The service includes free and paid plans, extensive documentation, and a focus on privacy and user‑controlled data.
image: https://assets.worldku.com/brands/app_worldku/ac427e106bcf01f10dc3fd17a19fba18/og-default.png
layout: provider
modified: '2026-11-28'
name: Worldku
nav: Providers
network: true
overview: 'Worldku is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Personal Assistant, Chatbots, memory management, and Productivity.


  Worldku''s developer surface includes documentation, pricing, engineering blog, support, and 8 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 13.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.33
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Worldku Domain Security
  slug: worldku-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: worldku-com
tags:
- Artificial Intelligence
- Personal Assistant
- Chatbots
- memory management
- Productivity
website: https://worldku.com/
---
