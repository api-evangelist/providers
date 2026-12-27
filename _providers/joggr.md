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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Joggr is a documentation platform purpose-built for software teams, helping engineering teams create and maintain technical documentation. Joggr exposes APIs and a Model Context Protocol (MCP) server '
  name: Joggr
  slug: joggr
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/joggr/plans/joggr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/joggr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/joggr/rate-limits/joggr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/joggr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/joggr/finops/joggr-finops.yml
  title: ''
  type: FinOps
  url: finops/joggr-finops.yml
- group: auth
  href: https://artifacts.apis.io/joggr/security/joggr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joggr-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/joggr
- group: company
  title: ''
  type: Website
  url: https://www.joggr.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.joggr.ai/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.joggr.ai/llms.txt
created: '2025-03-01'
description: Joggr is a documentation platform purpose-built for software teams. It bridges the gap between traditional dev docs and modern development workflows, helping engineering teams create and maintain technical documentation. Joggr ships native MCP integration with AI coding agents (Claude Code, Cursor, Windsurf) and APIs for building custom Slackbots, agents, and workflows on top of the platform. The primary domain has moved from joggr.io to joggr.ai.
finops:
- has_sources: false
  method: generated
  name: Joggr Finops
  primary_unit: request
  service_category: API
  slug: joggr-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/joggr.png
layout: provider
modified: '2026-04-28'
name: Joggr
nav: Providers
network: true
overview: 'Joggr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Tools, Documentation, Technical Writing, AI Coding Agents, and MCP.


  Joggr''s developer surface includes documentation and 7 more developer resources.'
plans:
- name: Joggr Plans Pricing
  plan_count: 3
  slug: joggr-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Joggr Rate Limits
  slug: joggr-rate-limits
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joggr/joggr-2026-06-20T183747.png
security:
- kind: domain-security
  name: Joggr Domain Security
  slug: joggr-domain-security
  summary_line: TLSv1.3 · HSTS
slug: joggr
tags:
- Developer Tools
- Documentation
- Technical Writing
- AI Coding Agents
- MCP
website: https://www.joggr.ai/
---
