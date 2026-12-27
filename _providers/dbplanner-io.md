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
- description: DB Planner offers database planning services but does not expose a public API.
  name: DB Planner API
  slug: db-planner-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/dbplanner-io/plans/dbplanner-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dbplanner-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/dbplanner-io/llms/dbplanner-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dbplanner-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/dbplanner-io/well-known/dbplanner-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dbplanner-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/dbplanner-io/hosts/dbplanner-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dbplanner-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/dbplanner-io/vendors/dbplanner-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dbplanner-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dbplanner-io/security/dbplanner-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dbplanner-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dbplanner.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://dbplanner.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://dbplanner.io/features
- group: operate
  title: ''
  type: Support
  url: https://dbplanner.io/faq
coverage:
  checked: '2026-11-05'
  detail: No public API documentation or machine‑readable contract was found on the provider's sites.
  evidence:
  - status: 200
    url: https://console.dbplanner.io/
  reason: not-a-software-company
  state: none
created: '2026-11-05'
description: 'dbplanner-io is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://dbplanner.io/og/default.png
layout: provider
modified: '2026-11-05'
name: DB Planner
nav: Providers
network: true
overview: 'DB Planner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Database Diagram, ER Diagram, DBML, Real-Time Collaboration, and SQL Import.


  DB Planner''s developer surface includes pricing, getting-started guide, support, and 7 more developer resources.'
plans:
- name: DB Planner Plans Pricing
  plan_count: 3
  slug: dbplanner-io-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 15.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.51
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DB Planner Domain Security
  slug: dbplanner-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dbplanner-io
tags:
- Database Diagram
- ER Diagram
- DBML
- Real-Time Collaboration
- SQL Import
- Code Export
- AI Design
website: https://dbplanner.io/
---
