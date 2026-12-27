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
- description: API documented on the website but no machine‑readable contract was found.
  name: Stemma Kitchen API
  slug: stemma-kitchen-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/stemma-kitchen/well-known/stemma-kitchen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stemma-kitchen-well-known.yml
- group: other
  href: https://artifacts.apis.io/stemma-kitchen/hosts/stemma-kitchen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stemma-kitchen-hosts.yml
- group: other
  href: https://artifacts.apis.io/stemma-kitchen/vendors/stemma-kitchen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stemma-kitchen-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stemma-kitchen/security/stemma-kitchen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stemma-kitchen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stemma.kitchen/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.stemma.kitchen/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.stemma.kitchen/terms
coverage:
  checked: '2026-11-26'
  detail: The provider's website https://stemma.kitchen/ offers API information but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec is published.
  evidence:
  - status: 200
    url: https://stemma.kitchen/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Stemma is a personal cooking assistant app that helps users organize recipes, manage pantry inventories, create shopping lists, and plan meals. It offers AI‑powered features for recipe suggestions, ingredient parsing, and meal planning, with both free and paid Pro subscriptions. The app works offline, syncs across iPhone and iPad, and integrates with Apple and Google sign‑in for account management.
layout: provider
modified: '2026-11-26'
name: Stemma
nav: Providers
network: true
overview: Stemma is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cooking, Personal Assistant, Recipes, Meal Planning, and Pantry.
random_paper: 34
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 8.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Stemma Domain Security
  slug: stemma-kitchen-domain-security
  summary_line: TLSv1.3
slug: stemma-kitchen
tags:
- Cooking
- Personal Assistant
- Recipes
- Meal Planning
- Pantry
website: https://stemma.kitchen/
---
