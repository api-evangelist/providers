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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/g2crowd-com/llms/g2crowd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/g2crowd-com-llms.txt
- group: other
  href: https://artifacts.apis.io/g2crowd-com/hosts/g2crowd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/g2crowd-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/g2crowd-com/vendors/g2crowd-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/g2crowd-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/g2crowd-com/security/g2crowd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/g2crowd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://g2crowd.com/
created: '2026-10-20'
description: G2 Software Solutions provides a platform that aggregates software reviews and ratings from users and experts, helping businesses make informed technology purchasing decisions. The service offers detailed product comparisons, market insights, and analytics across a wide range of software categories, supporting B2B buyers in evaluating solutions based on real-world feedback and performance data.
layout: provider
modified: '2026-10-20'
name: G2 Software Solutions
nav: Providers
network: true
overview: G2 Software Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Reviews, B2B, and Analytics.
random_paper: 20
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.25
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
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: G2 Software Solutions Domain Security
  slug: g2crowd-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: g2crowd-com
tags:
- Company
- Software
- Reviews
- B2B
- Analytics
website: https://g2crowd.com/
---
