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
api_count: 1
apis:
- description: API documentation not publicly available; no machine-readable contract found.
  name: Treace API
  slug: treace-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/treace-medical-concepts/hosts/treace-medical-concepts-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/treace-medical-concepts-hosts.yml
- group: other
  href: https://artifacts.apis.io/treace-medical-concepts/vendors/treace-medical-concepts-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/treace-medical-concepts-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.treace.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://www.treace.com/about-us/management/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.treace.com/products/whats-new/
- group: company
  title: ''
  type: Blog
  url: https://www.treace.com/blog/2025/10/16/speedmtp-j-thun/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/treace-medical-concepts/security/treace-medical-concepts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/treace-medical-concepts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.treace.com/
coverage:
  checked: '2026-12-23'
  detail: No public API documentation or machine-readable contract was found on the provider's website or API hosts.
  evidence:
  - status: 404
    url: https://www.treace.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Treace Medical Concepts is a medical device company focused on developing innovative technologies for spinal surgery and orthopedic procedures. The company provides advanced implant solutions, surgical planning tools, and data-driven platforms to improve patient outcomes and surgeon efficiency. Their offerings integrate with modern operating room workflows and aim to set new standards in clinical care.
layout: provider
modified: '2026-12-23'
name: Treace Medical Concepts
nav: Providers
network: true
overview: 'Treace Medical Concepts is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Medical, Device, Orthopedic, Spinal, and Surgery.


  Treace Medical Concepts'' developer surface includes changelog, engineering blog, and 7 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 10.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 62.5
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Treace Medical Concepts Domain Security
  slug: treace-medical-concepts-domain-security
  summary_line: TLSv1.3 · DMARC
slug: treace-medical-concepts
tags:
- Medical
- Device
- Orthopedic
- Spinal
- Surgery
website: https://www.treace.com/
---
