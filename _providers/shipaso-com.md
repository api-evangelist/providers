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
  href: https://artifacts.apis.io/shipaso-com/plans/shipaso-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipaso-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/shipaso-com/llms/shipaso-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipaso-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shipaso-com/hosts/shipaso-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipaso-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shipaso-com/vendors/shipaso-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shipaso-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://shipaso.com/pricing.md
- group: auth
  href: https://artifacts.apis.io/shipaso-com/security/shipaso-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipaso-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shipaso.com/
coverage:
  checked: '2026-11-24'
  detail: MCP endpoint requires text/event-stream which we cannot retrieve without proper Accept header.
  evidence:
  - status: 406
    url: https://api.shipaso.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: ShipASO provides an end‑to‑end ASO automation loop that audits, researches, optimizes, pushes, and verifies App Store and Google Play metadata. It offers a free open‑source agent and hosted plans ranging from free to $64.99/mo, enabling developers to improve app rankings without paid data APIs. The platform includes keyword research, copy optimization, automated submissions, and rank tracking across multiple markets, with transparent pricing and no seat or keyword quotas.
image: https://shipaso.com/og/card.png
layout: provider
modified: '2026-11-24'
name: ShipASO
nav: Providers
network: true
overview: 'ShipASO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include ASO, App Store, Google Play, Automation, and SEO.


  ShipASO''s developer surface includes pricing and 6 more developer resources.'
plans:
- name: ShipASO Plans Pricing
  plan_count: 4
  slug: shipaso-com-plans-pricing
random_paper: 3
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShipASO Domain Security
  slug: shipaso-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shipaso-com
tags:
- ASO
- App Store
- Google Play
- Automation
- SEO
- Company
website: https://shipaso.com/
---
