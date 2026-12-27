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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Pantry Aide meal planning and grocery shopping services.
  name: Pantry Aide API
  slug: pantry-aide-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pantryaide-com/plans/pantryaide-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pantryaide-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pantryaide-com/llms/pantryaide-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pantryaide-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pantryaide-com/well-known/pantryaide-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pantryaide-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pantryaide-com/hosts/pantryaide-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pantryaide-com-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://pantryaide.com/guides
- group: auth
  href: https://artifacts.apis.io/pantryaide-com/security/pantryaide-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pantryaide-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pantryaide.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://pantryaide.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pantryaide.com/privacy-policy
coverage:
  checked: '2026-11-20'
  detail: Documentation pages exist but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract was found.
  evidence:
  - status: 200
    url: https://pantryaide.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Pantry Aide provides automated meal planning and grocery shopping assistance. Users input family preferences, and the service generates weekly meal plans, creates shopping lists, and can send the list to Kroger or Instacart. It offers a free tier with limited AI‑generated plans and a paid tier unlocking more plans, recipe extraction, and direct cart creation. The platform integrates AI to suggest meals, extract recipes from photos, and streamline grocery procurement, aiming to save time and reduce food waste.
image: https://pantryaide.com/pantry-door-og-image.png
layout: provider
modified: '2026-11-20'
name: Pantry Aide
nav: Providers
network: true
overview: 'Pantry Aide is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Meal Planning, Grocery Shopping, Artificial Intelligence, Free Tier, and Paid Plans.


  Pantry Aide''s developer surface includes documentation, pricing, and 7 more developer resources.'
plans:
- name: Pantry Aide Plans Pricing
  plan_count: 2
  slug: pantryaide-com-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pantry Aide Domain Security
  slug: pantryaide-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pantryaide-com
tags:
- Meal Planning
- Grocery Shopping
- Artificial Intelligence
- Free Tier
- Paid Plans
website: https://pantryaide.com/
---
