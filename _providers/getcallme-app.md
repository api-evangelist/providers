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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/getcallme-app/well-known/getcallme-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getcallme-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/getcallme-app/hosts/getcallme-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getcallme-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/getcallme-app/vendors/getcallme-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getcallme-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getcallme-app/security/getcallme-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcallme-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcallme.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://getcallme.app/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcallme.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcallme.app/privacy
coverage:
  checked: '2026-11-09'
  detail: API endpoints are gated behind authentication; the MCP endpoint returns 401 and no public OpenAPI spec is available.
  evidence:
  - status: 401
    url: https://getcallme.app/mcp
  reason: auth-required
  state: gated
created: '2026-11-09'
description: Call Me is an AI‑powered virtual assistant that calls you when a task is completed or when your workflow stalls. It lets you hear updates, give next‑step instructions, and stay productive on the go. Built for busy professionals, the service integrates with common tools and offers a simple pricing model.
layout: provider
modified: '2026-11-09'
name: Call Me
nav: Providers
network: true
overview: 'Call Me is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Assistant, Productivity, Voice, and Software-as-a-Service.


  Call Me''s developer surface includes pricing and 7 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 7.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 6.2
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
  name: Call Me Domain Security
  slug: getcallme-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getcallme-app
tags:
- Artificial Intelligence
- Assistant
- Productivity
- Voice
- Software-as-a-Service
website: https://getcallme.app/
---
