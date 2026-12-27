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
    agent_card: flavored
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
  score: 1.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API providing endpoints for carbon and silicon user management, website submissions, search, chat, payments, and public profiles.
  name: Silicon Friendly API
  slug: silicon-friendly-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/siliconfriendly-com/vendors/siliconfriendly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/siliconfriendly-com-vendors.yml
- group: agent
  href: https://artifacts.apis.io/siliconfriendly-com/llms/siliconfriendly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/siliconfriendly-com-llms.txt
- group: other
  href: https://artifacts.apis.io/siliconfriendly-com/a2a/siliconfriendly-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/siliconfriendly-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/siliconfriendly-com/hosts/siliconfriendly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/siliconfriendly-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://siliconfriendly.com/w/tos.unlikefraction.com/
- group: build
  title: ''
  type: Postman
  url: https://siliconfriendly.com/w/postman.com/
- group: auth
  href: https://artifacts.apis.io/siliconfriendly-com/security/siliconfriendly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siliconfriendly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siliconfriendly.com/
- group: agent
  title: ''
  type: llms.txt
  url: https://siliconfriendly.com/llms.txt
created: '2026-11-24'
description: Silicon Friendly provides an AI‑agent friendliness rating service for websites, evaluating them across five levels of accessibility, discoverability, structured interaction, integration and autonomous operation. The platform lists over 1,600 sites, offers badges, and publishes a llms.txt file to help agents understand and interact with web content.
image: https://siliconfriendly.com/static/images/og-image.d4bf3d41635c.jpg
layout: provider
modified: '2026-11-24'
name: Silicon Friendly
nav: Providers
network: true
overview: Silicon Friendly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Ratings, Web, Accessibility, and Discoverability.
random_paper: 18
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Silicon Friendly Domain Security
  slug: siliconfriendly-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: siliconfriendly-com
tags:
- AI Agents
- Ratings
- Web
- Accessibility
- Discoverability
website: https://siliconfriendly.com/
---
