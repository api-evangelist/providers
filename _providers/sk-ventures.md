---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  type: Blog
  url: https://www.skvcap.com/blog/
- group: auth
  href: https://artifacts.apis.io/sk-ventures/security/sk-ventures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sk-ventures-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skvcap.com
- group: company
  title: ''
  type: Blog
  url: https://skvcap.com/#blog-video
created: '2026-07-17'
description: SK Ventures is a seed-stage venture capital firm run by general partners Paul Kedrosky and Eric Norlin that backs science-driven founders who are deep domain experts in their startup's field. The firm invests around themes surfaced through the founders' technology conferences (Defrag, Glue) — identity, software infrastructure, security, and emerging technologies — providing early capital, practical guidance, connections, and pathways to later funding rounds. Its portfolio spans 50+ companies including Blockstream, Wealthfront, Rachio, Sphero, Premise, FullContact, and Klue, with notable exits including FanDuel, Remitly, Cloudability, and Kinvey. Surfaced as a portfolio company of foundry-group and profiled in the API Evangelist network; SK Ventures publishes a marketing website but no public API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sk-ventures.png
layout: provider
modified: '2026-10-06'
name: SK Ventures
nav: Providers
network: true
overview: 'SK Ventures is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Capital, Investor, Seed Stage, and Startups.


  SK Ventures'' developer surface includes engineering blog and 3 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 1.2
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.1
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
screenshot: https://apis.io/screenshots/sk-ventures/sk-ventures-2026-09-02T155704.png
security:
- kind: domain-security
  name: SK Ventures Domain Security
  slug: sk-ventures-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sk-ventures
tags:
- Company
- Venture Capital
- Investor
- Seed Stage
- Startups
- Technology
- Infrastructure
- Identity
website: https://skvcap.com
---
