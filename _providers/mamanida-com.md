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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Documentation for Mamanida fashion guides and brand information.
  name: Mamanida Guides API
  slug: mamanida-guides-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/mamanida-com/hosts/mamanida-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mamanida-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mamanida-com/vendors/mamanida-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mamanida-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://mamanida.com/guides
- group: auth
  href: https://artifacts.apis.io/mamanida-com/security/mamanida-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mamanida-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mamanida.com/
coverage:
  checked: '2026-11-17'
  detail: The provider only offers HTML guides with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://mamanida.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: 'mamanida-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://mamanida.com/__l5e/assets-v1/c8721c25-4aa8-4453-85e2-0ddcb5a0564c/mamanida-social-card.jpg
layout: provider
modified: '2026-11-17'
name: Mamanida
nav: Providers
network: true
overview: 'Mamanida is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include maternity wear, nursing wear, clothing comparison, and affiliate guide.


  Mamanida''s developer surface includes documentation and 4 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/mamanida-com/mamanida-com-2026-12-08T225900.png
security:
- kind: domain-security
  name: Mamanida Domain Security
  slug: mamanida-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mamanida-com
tags:
- maternity wear
- nursing wear
- clothing comparison
- affiliate guide
website: https://mamanida.com/
---
