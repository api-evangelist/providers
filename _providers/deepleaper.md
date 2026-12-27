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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/deepleaper/well-known/deepleaper-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deepleaper-well-known.yml
- group: other
  href: https://artifacts.apis.io/deepleaper/hosts/deepleaper-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepleaper-hosts.yml
- group: auth
  href: https://artifacts.apis.io/deepleaper/security/deepleaper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepleaper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deepleaper.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.deepleaper.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.deepleaper.com/about/
- group: docs
  title: ''
  type: APIReference
  url: https://www.deepleaper.com/marketplace/
coverage:
  checked: '2026-11-30'
  detail: Developer portal provides HTML docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.deepleaper.com/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Deepleaper provides AI-driven workforce automation solutions, enabling businesses to deploy digital AI employees that handle tasks, manage data flows, and execute decisions within defined contracts. Their platform abstracts complex AI integration into configurable workstations, allowing non‑technical users to harness AI for productivity, governance, and cost‑effective operations across various enterprise functions.
layout: provider
modified: '2026-11-30'
name: Deepleaper
nav: Providers
network: true
overview: 'Deepleaper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Workforce, and Enterprise.


  Deepleaper''s developer surface includes documentation, API reference, and 5 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 9.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.25
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 25.6
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deepleaper Domain Security
  slug: deepleaper-domain-security
  summary_line: TLSv1.3
slug: deepleaper
tags:
- Company
- Artificial Intelligence
- Automation
- Workforce
- Enterprise
website: https://www.deepleaper.com
---
