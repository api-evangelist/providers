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
- description: Layerzerolabs provides a platform for zero‑knowledge proofs and privacy‑preserving computation. Documentation is hosted on a JavaScript‑rendered site without a public machine‑readable contract.
  name: Layerzerolabs API
  slug: layerzerolabs-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/layerzerolabs/hosts/layerzerolabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/layerzerolabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/layerzerolabs/vendors/layerzerolabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/layerzerolabs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/layerzerolabs/security/layerzerolabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layerzerolabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://layerzerolabs.com
coverage:
  checked: '2026-12-05'
  detail: The provider's documentation site returns a JavaScript shell and no machine‑readable OpenAPI spec was found after rendering attempts.
  evidence:
  - status: 200
    url: https://layerzerolabs.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: 'Layerzerolabs is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-05'
name: Layerzerolabs
nav: Providers
network: true
overview: Layerzerolabs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 7
score:
  band: minimal
  composite: 1.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.47
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.5
  provenance: null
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
screenshot: https://apis.io/screenshots/layerzerolabs/layerzerolabs-2026-12-08T224051.png
security:
- kind: domain-security
  name: Layerzerolabs Domain Security
  slug: layerzerolabs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: layerzerolabs
tags:
- Company
website: https://layerzerolabs.com
---
