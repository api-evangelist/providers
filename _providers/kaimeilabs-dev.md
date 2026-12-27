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
- description: Kaimei Labs provides deterministic verification infrastructure for AI agent outputs.
  name: Kaimei Labs API
  slug: kaimei-labs
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/kaimeilabs-dev/hosts/kaimeilabs-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaimeilabs-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaimeilabs-dev/vendors/kaimeilabs-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaimeilabs-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kaimeilabs.dev/terms
- group: auth
  href: https://artifacts.apis.io/kaimeilabs-dev/security/kaimeilabs-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaimeilabs-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kaimeilabs.dev/
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on the provider's hosts.
  evidence:
  - status: 403
    url: https://api.kaimeilabs.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: 'kaimeilabs-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-13'
name: Kaimei Labs
nav: Providers
network: true
overview: Kaimei Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Verification, AI Agents, procedural domain, Food Tech, and SDK.
random_paper: 6
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.62
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kaimeilabs-dev/kaimeilabs-dev-2026-12-08T222329.png
security:
- kind: domain-security
  name: Kaimei Labs Domain Security
  slug: kaimeilabs-dev-domain-security
  summary_line: TLSv1.3
slug: kaimeilabs-dev
tags:
- Verification
- AI Agents
- procedural domain
- Food Tech
- SDK
website: https://kaimeilabs.dev/
---
