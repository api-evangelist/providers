---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/flowbot/plans/flowbot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowbot-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/flowbot/hosts/flowbot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowbot-hosts.yml
- group: build
  href: https://artifacts.apis.io/flowbot/integrations/flowbot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flowbot-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/flowbot/packages/flowbot-packages.yml
  title: ''
  type: SDKs
  url: packages/flowbot-packages.yml
- group: build
  href: https://artifacts.apis.io/flowbot/packages/flowbot-packages.yml
  title: ''
  type: Packages
  url: packages/flowbot-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.getflowbot.com
created: '2026-12-16'
description: Flowbot is a New York based startup from the Y Combinator Summer 2019 batch, described by YC as a natural language-driven programming assistant. Its product, PySearch, was a context-aware Python documentation search tool delivered as extensions for VS Code and Atom, letting developers switch between Python and plain English inside the IDE, with Basic, Developer and Team pricing tiers. The getflowbot.com site did not respond when checked on 2026-12-16 and no public API is documented.
layout: provider
modified: '2026-12-16'
name: Flowbot
nav: Providers
network: true
overview: Flowbot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Artificial Intelligence, Natural Language Processing, and Code Search.
plans:
- name: Flowbot Plans Pricing
  plan_count: 3
  slug: flowbot-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Flowbot Rate Limits
  slug: flowbot-rate-limits
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: flowbot
tags:
- Company
- Developer Tools
- Artificial Intelligence
- Natural Language Processing
- Code Search
- Python
- IDE Extensions
website: https://www.getflowbot.com
---
