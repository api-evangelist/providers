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
- group: other
  href: https://artifacts.apis.io/miredot/hosts/miredot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/miredot-hosts.yml
- group: other
  href: https://artifacts.apis.io/miredot/vendors/miredot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/miredot-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Miredot
- group: auth
  href: https://artifacts.apis.io/miredot/security/miredot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/miredot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://miredot.com/
coverage:
  checked: '2026-10-20'
  detail: Attempts to fetch OpenAPI spec at https://api.miredot.com/openapi.json failed with SSL error and no spec was found.
  evidence:
  - status: error
    url: https://api.miredot.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-20'
description: Miredot, developed by Qmino, is a Java‑based REST API documentation generator that creates up‑to‑date, developer‑friendly documentation directly from source code. It supports popular frameworks such as Spring MVC and JAX‑RS, integrates with Maven or Gradle, and offers a quick setup in under five minutes. The tool aims to eliminate documentation drift by automatically regenerating docs on each build, providing live examples, pricing details, a blog, and comprehensive guides for developers.
layout: provider
modified: '2026-10-20'
name: Qmino
nav: Providers
network: true
overview: Qmino is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Documentation, Java, and REST.
random_paper: 36
score:
  band: minimal
  composite: 2.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.09
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 4.8
  previous_composite: 2.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/miredot/miredot-2026-11-03T135655.png
security:
- kind: domain-security
  name: Qmino Domain Security
  slug: miredot-domain-security
  summary_line: TLSv1.3
slug: miredot
tags:
- Company
- Documentation
- Java
- REST
website: https://miredot.com/
---
