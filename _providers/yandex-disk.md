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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://ya.cc/t/1cSZixjB3gkSva
- group: auth
  href: https://artifacts.apis.io/yandex-disk/well-known/yandex-disk-yandex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yandex-disk-yandex-security.txt
- group: agent
  href: https://artifacts.apis.io/yandex-disk/well-known/yandex-disk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yandex-disk-well-known.yml
- group: other
  href: https://artifacts.apis.io/yandex-disk/hosts/yandex-disk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yandex-disk-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://yandex.com/support/yandex-360/customers/purchase/en/pay
- group: company
  title: ''
  type: Blog
  url: https://360.yandex.com/blog/
- group: auth
  href: https://artifacts.apis.io/yandex-disk/security/yandex-disk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yandex-disk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yandex-disk/security/yandex-disk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yandex-disk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://disk.yandex.com/
- group: docs
  title: ''
  type: Documentation
  url: https://yandex.com/support/yandex-360/customers/disk/web/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://360.yandex.com/disk/
coverage:
  checked: '2026-11-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API hosts.
  evidence:
  - status: 404
    url: https://api.yandex.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Yandex Disk is a cloud storage service offered by Yandex as part of the Yandex 360 suite. It provides personal and business users with secure file syncing, sharing, and backup across devices, supporting large files up to 100 GB and offering plans ranging from 200 GB to unlimited storage. Features include AI‑enhanced photo editing, document collaboration, and integration with other Yandex services such as Mail and Docs.
image: https://avatars.mds.yandex.net/get-bunker/56833/d0a714a997e211f1ac8c16bf03f57abf/orig
layout: provider
modified: '2026-11-15'
name: Yandex Disk
nav: Providers
network: true
overview: 'Yandex Disk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Storage, File Sync, Backup, AI Features, and Yandex 360.


  Yandex Disk''s developer surface includes support, engineering blog, documentation, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 12.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yandex Disk Domain Security
  slug: yandex-disk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Yandex Disk Vulnerability Disclosure
  slug: yandex-disk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: yandex-disk
tags:
- Cloud Storage
- File Sync
- Backup
- AI Features
- Yandex 360
website: https://disk.yandex.com/
---
