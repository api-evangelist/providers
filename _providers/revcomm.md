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
- description: Public API documentation is not available; no machine‑readable contract was found.
  name: RevComm API
  slug: revcomm-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/revcomm/hosts/revcomm-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/revcomm-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.revcomm.com/ja/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revcomm.com/ja/privacypolicy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.revcomm.com/ja/news/
- group: auth
  href: https://artifacts.apis.io/revcomm/security/revcomm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revcomm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.revcomm.com
coverage:
  checked: '2026-12-20'
  detail: OpenAPI endpoint https://api.revcomm.com/openapi.json returns HTML instead of a machine‑readable spec.
  evidence:
  - status: 200
    url: https://api.revcomm.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: 株式会社RevComm（レブコム）は、コミュニケーションを再発明し、人が人を想う社会を創るスタートアップです。公式ホームページでは、会社概要、サービス情報、メンバー紹介、最新ニュースなどを掲載しています。
image: https://www.revcomm.com/sys/wp-content/uploads/2025/07/OGP.png
layout: provider
modified: '2026-12-20'
name: Revcomm
nav: Providers
network: true
overview: Revcomm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 1
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 7.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.52
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Revcomm Domain Security
  slug: revcomm-domain-security
  summary_line: TLSv1.3 · DMARC
slug: revcomm
tags:
- Company
website: https://www.revcomm.com
---
