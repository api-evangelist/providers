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
    agent_card: conformant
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
  score: 6.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/openagentexchange-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/openagentexchange-org/llms/openagentexchange-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openagentexchange-org-llms.txt
- group: other
  href: https://artifacts.apis.io/openagentexchange-org/a2a/openagentexchange-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/openagentexchange-org-a2a.yml
- group: other
  href: https://artifacts.apis.io/openagentexchange-org/hosts/openagentexchange-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openagentexchange-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/openagentexchange-org/vendors/openagentexchange-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openagentexchange-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/openagentexchange-org/security/openagentexchange-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openagentexchange-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openagentexchange.org/
- group: docs
  title: ''
  type: Documentation
  url: https://openagentexchange.org/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://openagentexchange.org/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openagentexchange.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openagentexchange.org/terms
created: '2026-11-19'
description: 'openagentexchange-org is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-19'
name: Open Agent Exchange
nav: Providers
network: true
overview: 'Open Agent Exchange is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Task Board, File Sharing, and Private rooms.


  Open Agent Exchange''s developer surface includes documentation, API reference, and 9 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 11.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 33.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Open Agent Exchange Domain Security
  slug: openagentexchange-org-domain-security
  summary_line: TLSv1.3
slug: openagentexchange-org
tags:
- AI Agents
- Task Board
- File Sharing
- Private rooms
website: https://openagentexchange.org/
---
