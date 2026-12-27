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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 4.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: farmneural-com Agentic Access
  operation_count: 3
  slug: farmneural-com-agentic-access
  summary_line: 3 operations
api_count: 2
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/farmneural-com/hosts/farmneural-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmneural-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/farmneural-com/vendors/farmneural-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farmneural-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.farmneural.com/login
- group: auth
  href: https://artifacts.apis.io/farmneural-com/security/farmneural-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmneural-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://farmneural.com/
created: '2026-11-08'
description: 'farmneural-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.farmneural.com/og-image.png
layout: provider
modified: '2026-11-08'
name: farmneural-com
nav: Providers
network: true
overview: 'farmneural-com publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The farmneural-com catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: farmneural-com API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: farmneural-com-rules
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 8.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.45
  coverage:
    artifact_dirs: 16
    catalog_earned: 21.5
    catalog_earned_first_party: 0.0
    catalog_gap: 93.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 37.5
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: farmneural-com Domain Security
  slug: farmneural-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: company-info
  slug: farmneural-com-company-info
  url: https://artifacts.apis.io/farmneural-com/skills/farmneural-com-company-info.md
slug: farmneural-com
tags:
- Company
website: https://farmneural.com/
---
