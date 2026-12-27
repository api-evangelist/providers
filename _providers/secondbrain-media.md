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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/secondbrain-media/plans/secondbrain-media-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/secondbrain-media-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/secondbrain-media/llms/secondbrain-media-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secondbrain-media-llms.txt
- group: agent
  href: https://artifacts.apis.io/secondbrain-media/well-known/secondbrain-media-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/secondbrain-media-well-known.yml
- group: other
  href: https://artifacts.apis.io/secondbrain-media/hosts/secondbrain-media-hosts.yml
  title: ''
  type: Hosts
  url: hosts/secondbrain-media-hosts.yml
- group: other
  href: https://artifacts.apis.io/secondbrain-media/vendors/secondbrain-media-vendors.yml
  title: ''
  type: Vendors
  url: vendors/secondbrain-media-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onsecondbrain.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.onsecondbrain.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onsecondbrain.com/privacy
- group: auth
  href: https://artifacts.apis.io/secondbrain-media/security/secondbrain-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secondbrain-media-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onsecondbrain.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.onsecondbrain.com/guide/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onsecondbrain.com/pricing
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.secondbrain.media/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Secondbrain provides a work continuity platform that helps users capture meetings, daily notes, and automatically generate actionable tasks with owners and dates. It offers a seamless way to plan weeks, retain project memory, and stay organized without manual effort, delivering a unified workspace for personal and team productivity.
image: https://www.onsecondbrain.com/og/home.png
layout: provider
modified: '2026-11-23'
name: Secondbrain
nav: Providers
network: true
overview: 'Secondbrain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Work continuity, Meeting recaps, Knowledge Graph, and Integration.


  Secondbrain''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: Secondbrain Plans Pricing
  plan_count: 4
  slug: secondbrain-media-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 17.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Secondbrain Domain Security
  slug: secondbrain-media-domain-security
  summary_line: TLSv1.3 · HSTS
slug: secondbrain-media
tags:
- Work continuity
- Meeting recaps
- Knowledge Graph
- Integration
website: https://www.onsecondbrain.com/
---
