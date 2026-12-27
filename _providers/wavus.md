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
  href: https://artifacts.apis.io/wavus/hosts/wavus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wavus-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://wavus.co.kr/sub/board/news/list.asp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.wavus.co.kr/
- group: auth
  href: https://artifacts.apis.io/wavus/security/wavus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wavus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://wavus.co.kr
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://portal.wavus.co.kr/api/mcp
  - status: 200
    url: http://wavus.co.kr
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: WAVUS is a company identified in the API Evangelist harvest backlog from a venture‑capital portfolio source. Publicly available information is limited; attempts to access the listed website (wavus.co.kr) result in HTTP 403 responses, and no alternative official domain or documentation site could be located via automated searches. Consequently, the company’s API offerings, documentation, and other public resources remain undisclosed at this time.
image: https://wavus.co.kr/ogImg.jpg
layout: provider
modified: '2026-10-23'
name: WAVUS
nav: Providers
network: true
overview: WAVUS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Platform, and Services.
random_paper: 6
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 6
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
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
  provenance: null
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
screenshot: https://apis.io/screenshots/wavus/wavus-2026-11-03T150023.png
security:
- kind: domain-security
  name: WAVUS Domain Security
  slug: wavus-domain-security
  summary_line: TLSv1.2 · DMARC
slug: wavus
tags:
- Company
- Technology
- Platform
- Services
website: http://wavus.co.kr
---
