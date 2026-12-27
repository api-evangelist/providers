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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/prospre-io/llms/prospre-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prospre-io-llms.txt
- group: other
  href: https://artifacts.apis.io/prospre-io/hosts/prospre-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prospre-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/prospre-io/vendors/prospre-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prospre-io-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prospre
- group: auth
  href: https://artifacts.apis.io/prospre-io/security/prospre-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prospre-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prospre.io/
coverage:
  checked: '2026-12-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 404
    url: https://api.prospre.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Prospre Nutrition Inc. provides a mobile and web application that generates personalized meal plans based on users' calorie and macro targets, dietary preferences, and restrictions. The app also includes a macro tracker, automatic grocery list creation with ordering options through Instacart and Amazon Fresh, and AI‑driven coaching suggestions. It is aimed at individuals seeking to plan, track, and purchase food to meet fitness and nutrition goals.
layout: provider
modified: '2026-12-24'
name: Prospre Nutrition Inc.
nav: Providers
network: true
overview: Prospre Nutrition Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nutrition App, Macro Tracker, Grocery List, and Dietary Preferences.
random_paper: 0
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prospre Nutrition Inc. Domain Security
  slug: prospre-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prospre-io
tags:
- Nutrition App
- Macro Tracker
- Grocery List
- Dietary Preferences
website: https://prospre.io/
---
