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
  href: https://artifacts.apis.io/tresca-app/llms/tresca-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tresca-app-llms.txt
- group: other
  href: https://artifacts.apis.io/tresca-app/hosts/tresca-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tresca-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/tresca-app/vendors/tresca-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tresca-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tresca-app/security/tresca-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tresca-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tresca.app/
- group: docs
  title: ''
  type: Documentation
  url: https://tresca.app/agents/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tresca.app/privacy/
- group: company
  title: ''
  type: About
  url: https://tresca.app/about/
coverage:
  checked: '2026-11-22'
  detail: Provider documentation is HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://tresca.app/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Tresca is an independent directory of MCP servers, agent skills and AI assistants for engineering software. It organizes listings by engineering discipline and tool, providing verified information sourced from project repositories. Operated by Northlark, Tresca does not accept paid placements and aims to help engineers discover compatible MCP solutions across structural, civil, mechanical, and other domains.
image: https://tresca.app/og/home.png
layout: provider
modified: '2026-11-22'
name: Tresca
nav: Providers
network: true
overview: 'Tresca is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Engineering, Directory, MCP, Artificial Intelligence, and Open Source.


  Tresca''s developer surface includes documentation and 7 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tresca Domain Security
  slug: tresca-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tresca-app
tags:
- Engineering
- Directory
- MCP
- Artificial Intelligence
- Open Source
website: https://tresca.app/
---
