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
api_count: 1
apis:
- description: API for Flowmanual construction takeoff and estimating platform (requires authentication).
  name: Flowmanual API
  slug: flowmanual-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://flowmanual.com
- group: commercial
  href: https://artifacts.apis.io/flowmanual/plans/flowmanual-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowmanual-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/flowmanual/well-known/flowmanual-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flowmanual-security.txt
- group: agent
  href: https://artifacts.apis.io/flowmanual/well-known/flowmanual-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowmanual-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowmanual/hosts/flowmanual-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flowmanual-hosts.yml
- group: auth
  href: https://artifacts.apis.io/flowmanual/security/flowmanual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowmanual-domain-security.yml
coverage:
  detail: Access to the OpenAPI spec redirects to a login page requiring authentication.
  evidence:
  - status: 307
    url: https://flowmanual.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Flowmanual provides construction takeoff and estimating software that leverages AI chat to read drawings, specs, contracts and pricing data, enabling estimators to automate quantity takeoffs, generate cost estimates, and collaborate via a chat interface. Backed by Y Combinator, the platform offers secure, encrypted at‑rest data handling, integrates with rate libraries, and supports project teams in delivering accurate bids faster.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flowmanual.png
layout: provider
modified: '2026-07-17'
name: Flowmanual
nav: Providers
network: true
overview: Flowmanual is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
plans:
- name: Flowmanual Plans Pricing
  plan_count: 2
  slug: flowmanual-plans-pricing
random_paper: 38
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 10.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.8
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 0.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flowmanual Domain Security
  slug: flowmanual-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flowmanual
tags:
- Company
website: https://flowmanual.com
---
