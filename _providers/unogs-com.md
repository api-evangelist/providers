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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/unogs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/unogs-com/security/unogs-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/unogs-com-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/unogs-com/hosts/unogs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unogs-com-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uNoGS
- group: auth
  href: https://artifacts.apis.io/unogs-com/security/unogs-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unogs-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unogs-com/security/unogs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unogs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unogs.com/
coverage:
  checked: '2026-12-15'
  detail: Docs page provides only HTML without a machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://unogs.com/search/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: uNoGS (Unofficial Netflix Online Global Search) provides a searchable database of Netflix content across all regional catalogs. Users can query titles, check availability in different countries, and discover where to stream. The service aggregates data from multiple Netflix regions, offering a unified view for developers and consumers to explore global Netflix libraries.
layout: provider
modified: '2026-12-15'
name: uNoGS
nav: Providers
network: true
overview: uNoGS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Streaming, and Search.
random_paper: 0
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 15.1
      score: 12.5
      weight: 0.15
    base: 6.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.3
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 6.3
    discoverability: 35.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.3
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: uNoGS Domain Security
  slug: unogs-com-domain-security
  summary_line: TLSv1.2
- kind: vulnerability-disclosure
  name: uNoGS Vulnerability Disclosure
  slug: unogs-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: unogs-com
tags:
- Company
- Media
- Streaming
- Search
website: https://unogs.com/
---
