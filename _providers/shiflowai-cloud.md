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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/shiflowai-cloud/vendors/shiflowai-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shiflowai-cloud-vendors.yml
- group: agent
  href: https://artifacts.apis.io/shiflowai-cloud/well-known/shiflowai-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shiflowai-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/shiflowai-cloud/hosts/shiflowai-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shiflowai-cloud-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/chenyujing1234-netizen/trueAI/blob/main/docs/ai_tool_schema.json
- group: auth
  href: https://artifacts.apis.io/shiflowai-cloud/security/shiflowai-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shiflowai-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shiflowai.cloud/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chenyujing1234-netizen/trueAI
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known hosts.
  evidence:
  - status: 404
    url: https://shiflowai.cloud/openapi.json
  - status: 404
    url: https://shiflowai.cloud/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: TrueAI (真选AI) is an open-source AI navigation platform that aggregates and recommends AI tools across categories such as chat, coding, writing, image generation, and more. It provides a community‑driven, ad‑free experience with real‑time human evaluations, aiming to give users the best‑fit AI solutions rather than pushing specific vendors. The project is fully open source under the MIT license, with code and data hosted on GitHub, and it offers APIs and JSON schemas for structured AI tool data.
layout: provider
modified: '2026-11-24'
name: 真选AI (TrueAI)
nav: Providers
network: true
overview: '真选AI (TrueAI) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Open Source, Navigation, Tools, and Community.


  真选AI (TrueAI)''s developer surface includes documentation and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: 真选AI (TrueAI) Domain Security
  slug: shiflowai-cloud-domain-security
  summary_line: TLSv1.3
slug: shiflowai-cloud
tags:
- Artificial Intelligence
- Open Source
- Navigation
- Tools
- Community
website: https://shiflowai.cloud/
---
