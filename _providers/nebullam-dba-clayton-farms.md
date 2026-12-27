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
    agentic_commerce: self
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
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nebullam-dba-clayton-farms/llms/nebullam-dba-clayton-farms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nebullam-dba-clayton-farms-llms.txt
- group: agent
  href: https://artifacts.apis.io/nebullam-dba-clayton-farms/well-known/nebullam-dba-clayton-farms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nebullam-dba-clayton-farms-well-known.yml
- group: other
  href: https://artifacts.apis.io/nebullam-dba-clayton-farms/vendors/nebullam-dba-clayton-farms-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nebullam-dba-clayton-farms-vendors.yml
- group: other
  href: https://artifacts.apis.io/nebullam-dba-clayton-farms/hosts/nebullam-dba-clayton-farms-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nebullam-dba-clayton-farms-hosts.yml
- group: company
  title: ''
  type: Website
  url: http://ClaytonFarms.com
- group: auth
  href: https://artifacts.apis.io/nebullam-dba-clayton-farms/security/nebullam-dba-clayton-farms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nebullam-dba-clayton-farms-domain-security.yml
created: '2026-12-23'
description: Nebullam (DBA Clayton Farms) operates a restaurant that offers a menu of salads, wraps, soups, smoothies, and beverages. It sells these food and drink items directly to customers for pickup or delivery through its online ordering system. The menu includes items such as Crunchy Asian Salad, Harvest Salad, Mediterranean Salad, various smoothies, and bottled water.
layout: provider
modified: '2026-12-23'
name: Nebullam (DBA Clayton Farms)
nav: Providers
network: true
overview: Nebullam (DBA Clayton Farms) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Startups, Farming, and Technology.
random_paper: 17
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.08
  coverage:
    artifact_dirs: 7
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
    discoverability: 51.8
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nebullam (DBA Clayton Farms) Domain Security
  slug: nebullam-dba-clayton-farms-domain-security
  summary_line: TLSv1.3
slug: nebullam-dba-clayton-farms
tags:
- Company
- Agriculture
- Startups
- Farming
- Technology
website: http://ClaytonFarms.com
---
