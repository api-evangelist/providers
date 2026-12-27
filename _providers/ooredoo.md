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
    agentic_access: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ooredoo Agentic Access
  operation_count: 1
  slug: ooredoo-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.ooredoo.com
  baseurl_source: declared
  description: The Oauth API from Ooredoo, for oauth.
  name: Ooredoo OAuth API
  slug: ooredoo-oauth-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/ooredoo/agentic-access/ooredoo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ooredoo-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ooredoo/rules/ooredoo-rules.yml
  title: ''
  type: Spectral
  url: rules/ooredoo-rules.yml
- group: design
  href: https://artifacts.apis.io/ooredoo/conformance/ooredoo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ooredoo-conformance.yml
- group: other
  href: https://artifacts.apis.io/ooredoo/hosts/ooredoo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ooredoo-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ooredoo/security/ooredoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ooredoo-domain-security.yml
created: '2026-11-30'
description: 'Ooredoo is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-30'
name: Ooredoo
nav: Providers
network: true
overview: 'Ooredoo publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: OAuth API. Tagged areas include Company.


  The Ooredoo catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Ooredoo API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: ooredoo-rules
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 16.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 29.5
    catalog_earned_first_party: 0.0
    catalog_gap: 85.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 41.3
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Ooredoo Domain Security
  slug: ooredoo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ooredoo
tags:
- Company
---
