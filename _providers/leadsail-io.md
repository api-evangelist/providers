---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/leadsail-io/hosts/leadsail-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/leadsail-io-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LeadSail
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/LeadSail/leadsail-sdk-python
coverage:
  checked: '2026-12-25'
  detail: LeadSail withdrew its MCP Registry listing io.leadsail.api/store-audit on 2026-12-25 as "Project discontinued", and leadsail.io (Cloudflare zone still delegated) returns NOERROR with no A/AAAA records, so the site, the api.leadsail.io/mcp server and the openapi.leadsail.io REST endpoint are all unreachable.
  evidence:
  - status: NOERROR, no A/AAAA records
    url: dns:leadsail.io
  - status: no address (connection never established)
    url: https://leadsail.io/
  - status: no address (connection never established)
    url: https://api.leadsail.io/
  - status: no address (connection never established)
    url: https://openapi.leadsail.io/
  - status: 200
    url: https://github.com/LeadSail/leadsail-sdk-python
  reason: defunct
  state: none
created: '2026-12-25'
description: 'LeadSail was a "Software Growth Engine" from AutoRun Limited that found buyers for software products at the moment they complained about a competitor (which it called Demand-Moment Selling), returning verified contacts with evidence links. It exposed an action-dispatched REST endpoint at openapi.leadsail.io/open_api (X-Api-Key), a remote MCP server at api.leadsail.io/mcp with radar_scan, audit_store and about_leadsail tools, and an MIT-licensed Python SDK on GitHub. The project is discontinued: its MCP Registry entry (io.leadsail.api/store-audit) was marked deleted on 2026-12-25 with the message "Project discontinued", and the leadsail.io domain no longer publishes any address records.'
layout: provider
modified: '2026-12-25'
name: LeadSail
nav: Providers
network: true
overview: LeadSail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Lead Generation, Sales Intelligence, and MCP.
random_paper: 12
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: leadsail-io
tags:
- Company
- Defunct
- Lead Generation
- Sales Intelligence
- MCP
- Growth Marketing
---
