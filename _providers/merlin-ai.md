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
api_count: 1
apis:
- description: GraphQL API for Merlin AI platform
  name: Merlin AI GraphQL API
  slug: merlin-ai-graphql-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/merlin-ai/hosts/merlin-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/merlin-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/merlin-ai/vendors/merlin-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/merlin-ai-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.merlinai.co/plans
- group: start
  title: ''
  type: Login
  url: https://app.merlinai.co/login
- group: auth
  href: https://artifacts.apis.io/merlin-ai/security/merlin-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merlin-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.merlinai.co
created: '2026-12-21'
description: Merlin AI provides operational intelligence for the built world, offering an orchestration layer that connects real‑world production data, analytics, and automation. Their platform enables construction, infrastructure, and facilities teams to monitor, predict, and optimize project execution, improving efficiency, safety, and cost management across the lifecycle of built assets.
image: https://merlinai.com/og-image.png
layout: provider
modified: '2026-12-21'
name: Merlin AI
nav: Providers
network: true
overview: 'Merlin AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Operational Intelligence, Construction, and Automation.


  Merlin AI''s developer surface includes pricing and 5 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 9.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.73
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Merlin AI Domain Security
  slug: merlin-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: merlin-ai
tags:
- Company
- Artificial Intelligence
- Operational Intelligence
- Construction
- Automation
website: https://www.merlinai.co
---
