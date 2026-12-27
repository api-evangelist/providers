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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MatchAwards provides a searchable platform for U.S. government contracts, grants, awards, and jobs via its MCP API.
  name: MatchAwards API
  slug: matchawards-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/matchawards-com/llms/matchawards-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matchawards-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/matchawards-com/well-known/matchawards-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matchawards-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/matchawards-com/hosts/matchawards-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/matchawards-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/matchawards-com/vendors/matchawards-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/matchawards-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/matchawards-com/packages/matchawards-com-packages.yml
  title: ''
  type: SDKs
  url: packages/matchawards-com-packages.yml
- group: build
  href: https://artifacts.apis.io/matchawards-com/packages/matchawards-com-packages.yml
  title: ''
  type: Packages
  url: packages/matchawards-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/matchawards
- group: auth
  href: https://artifacts.apis.io/matchawards-com/security/matchawards-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matchawards-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matchawards.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/matchawards/matchawards-mcp
coverage:
  checked: '2026-11-18'
  detail: The provider's site offers an MCP endpoint but no publicly available OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://matchawards.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MatchAwards connects businesses, contractors, students, and job seekers with U.S. government contracts, grants, awards, and jobs. It provides a searchable platform listing over 13,500 open contract opportunities across 150 agencies, updated daily, helping users find relevant opportunities and understand who is buying and winning.
image: https://matchawards.com/home_logo.png
layout: provider
modified: '2026-11-18'
name: MatchAwards
nav: Providers
network: true
overview: MatchAwards is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Contracts, Grants, Awards, and Job.
random_paper: 11
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.3
      score: 6.7
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matchawards-com/matchawards-com-2026-12-08T230315.png
security:
- kind: domain-security
  name: MatchAwards Domain Security
  slug: matchawards-com-domain-security
  summary_line: TLSv1.3
slug: matchawards-com
tags:
- Government
- Contracts
- Grants
- Awards
- Job
website: https://matchawards.com/
---
