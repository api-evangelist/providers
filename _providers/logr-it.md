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
  href: https://artifacts.apis.io/logr-it/llms/logr-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logr-it-llms.txt
- group: agent
  href: https://artifacts.apis.io/logr-it/well-known/logr-it-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/logr-it-well-known.yml
- group: other
  href: https://artifacts.apis.io/logr-it/hosts/logr-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/logr-it-hosts.yml
- group: other
  href: https://artifacts.apis.io/logr-it/vendors/logr-it-vendors.yml
  title: ''
  type: Vendors
  url: vendors/logr-it-vendors.yml
- group: auth
  href: https://artifacts.apis.io/logr-it/security/logr-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logr-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://logr.it/
coverage:
  checked: '2026-11-17'
  detail: The provider’s site offers no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications despite having a public website.
  evidence:
  - status: 200
    url: https://logr.it/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Logr is a community‑driven personal logging platform that lets anyone capture moments, thoughts, and activities in a live, shareable timeline. Users can claim unique handles, post updates, and explore logs from creators, celebrities, and technologists. The service emphasizes human‑centric storytelling, offering free forever access and tools for both individuals and developers to integrate logging into apps.
image: https://logr.it/opengraph-image?f6abe9977f674f39
layout: provider
modified: '2026-11-17'
name: Logr
nav: Providers
network: true
overview: Logr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Community, Logging, Timelines, Handles, and Free.
random_paper: 22
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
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
  previous_composite: 4.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/logr-it/logr-it-2026-12-08T225219.png
security:
- kind: domain-security
  name: Logr Domain Security
  slug: logr-it-domain-security
  summary_line: TLSv1.3 · HSTS
slug: logr-it
tags:
- Community
- Logging
- Timelines
- Handles
- Free
website: https://logr.it/
---
