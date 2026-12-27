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
  href: https://artifacts.apis.io/liveedu/vendors/liveedu-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/liveedu-vendors.yml
- group: build
  href: https://artifacts.apis.io/liveedu/packages/liveedu-packages.yml
  title: ''
  type: SDKs
  url: packages/liveedu-packages.yml
- group: build
  href: https://artifacts.apis.io/liveedu/packages/liveedu-packages.yml
  title: ''
  type: Packages
  url: packages/liveedu-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EducationEcosystem
- group: company
  title: ''
  type: Website
  url: https://educationecosystem.com
- group: other
  href: https://artifacts.apis.io/liveedu/hosts/liveedu-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/liveedu-hosts.yml
- group: auth
  href: https://artifacts.apis.io/liveedu/security/liveedu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveedu-domain-security.yml
coverage:
  checked: '2026-12-19'
  detail: The provider's website returns HTML but no API documentation or OpenAPI spec was discoverable.
  evidence:
  - status: 200
    url: https://educationecosystem.com
  reason: no-developer-program
  state: none
created: '2026-12-06'
description: Liveedu is an emerging education technology provider focused on delivering live, interactive learning experiences for students and educators. The platform aims to integrate real-time video, collaborative tools, and assessment features to support remote and hybrid education models. Public information about its services, platform architecture, and API offerings is currently limited, and the company appears to be in early stages of establishing its online presence. Detailed documentation, specifications, or developer resources are not yet publicly available, and attempts to locate a functional website result in a parked domain redirect, indicating that the official site may still be under development.
layout: provider
modified: '2026-12-06'
name: Liveedu
nav: Providers
network: true
overview: Liveedu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Live Streaming, Interactive Learning, and EdTech.
random_paper: 30
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 6.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.89
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liveedu/liveedu-2026-12-08T224958.png
security:
- kind: domain-security
  name: Liveedu Domain Security
  slug: liveedu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: liveedu
tags:
- Company
- Education
- Live Streaming
- Interactive Learning
- EdTech
website: https://educationecosystem.com
---
