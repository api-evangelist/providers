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
  href: https://artifacts.apis.io/kenexis/hosts/kenexis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kenexis-hosts.yml
- group: other
  href: https://artifacts.apis.io/kenexis/vendors/kenexis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kenexis-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.kenexis.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kenexis.com/about/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.kenexis.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kenexis
- group: auth
  href: https://artifacts.apis.io/kenexis/security/kenexis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kenexis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kenexis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.kenexis.com/software/
- group: docs
  title: ''
  type: APIReference
  url: https://kiss.kenexis.com
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract discovered on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.kenexis.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Kenexis, founded in 2004, is a leading technical safety consultancy and software provider specializing in process safety. It offers expert services such as Process Hazard Analysis, Safety Instrumented Systems, Quantitative Risk Analysis, and fire & gas mapping, alongside a suite of cloud‑based software tools (Open‑PHA, SIS lifecycle, Fault Tree, Bowtie, MOC, Open‑Audit, Consequence Modeling, and more). Kenexis also delivers training, webinars, and resources to help organizations manage chemical and stored‑energy risks effectively.
layout: provider
modified: '2026-11-09'
name: Kenexis
nav: Providers
network: true
overview: 'Kenexis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Safety, Engineering, Software, and Training.


  Kenexis'' developer surface includes support, documentation, API reference, and 7 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.76
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kenexis/kenexis-2026-12-08T222617.png
security:
- kind: domain-security
  name: Kenexis Domain Security
  slug: kenexis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kenexis
tags:
- Company
- Safety
- Engineering
- Software
- Training
website: https://www.kenexis.com/
---
