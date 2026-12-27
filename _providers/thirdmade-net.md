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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: ThirdMade Agentic Access
  operation_count: 26
  slug: thirdmade-net-agentic-access
  summary_line: 26 operations · 11 acting
api_count: 1
apis:
- baseURL: https://shelf.thirdmade.net
  baseurl_source: declared
  description: The Shelf API from ThirdMade — 26 operation(s) for shelf.
  name: ThirdMade Shelf API
  slug: thirdmade-net-shelf-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/thirdmade-net/agentic-access/thirdmade-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thirdmade-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/thirdmade-net/rules/thirdmade-net-rules.yml
  title: ''
  type: Spectral
  url: rules/thirdmade-net-rules.yml
- group: design
  href: https://artifacts.apis.io/thirdmade-net/vocabulary/thirdmade-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thirdmade-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thirdmade-net/errors/thirdmade-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thirdmade-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thirdmade-net/conformance/thirdmade-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thirdmade-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thirdmade-net/llms/thirdmade-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thirdmade-net-llms.txt
- group: other
  href: https://artifacts.apis.io/thirdmade-net/hosts/thirdmade-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thirdmade-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/thirdmade-net/vendors/thirdmade-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thirdmade-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thirdmade-net/security/thirdmade-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thirdmade-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thirdmade.net/
created: '2026-11-26'
description: 'thirdmade-net is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-26'
name: ThirdMade
nav: Providers
network: true
overview: 'ThirdMade publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Shelf API. Tagged areas include Company.


  The ThirdMade catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: ThirdMade API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: thirdmade-net-rules
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 20.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.55
  coverage:
    artifact_dirs: 14
    catalog_earned: 30.8
    catalog_earned_first_party: 0.0
    catalog_gap: 84.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 50.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ThirdMade Domain Security
  slug: thirdmade-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thirdmade-net
tags:
- Company
website: https://thirdmade.net/
---
