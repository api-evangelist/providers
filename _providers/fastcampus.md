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
  href: https://artifacts.apis.io/fastcampus/hosts/fastcampus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fastcampus-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fastcampus.co.kr/info/policies/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fastcampus
- group: auth
  href: https://artifacts.apis.io/fastcampus/security/fastcampus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastcampus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fastcampus.co.kr
coverage:
  checked: '2026-12-01'
  detail: Fastcampus website provides no public API documentation or developer program.
  evidence:
  - status: 200
    url: https://fastcampus.co.kr
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Fastcampus (패스트캠퍼스) is a Korean education platform offering online and offline courses for adults, focusing on technology, business, and personal development. It aims to change lives through lifelong learning, providing a wide range of subjects from AI to entrepreneurship, and operates multiple physical campuses and corporate training services across South Korea.
image: https://cdn.day1company.io/prod/uploads/202611/151448-1204/%E1%84%8B%E1%85%A9%E1%84%91%E1%85%B3%E1%86%AB%E1%84%80%E1%85%B3%E1%84%85%E1%85%A2%E1%84%91%E1%85%B3-%E1%84%8A%E1%85%A5%E1%86%B7%E1%84%82%E1%85%A6%E1%84%8B%E1%85%B5%E1%86%AF---616-336.jpg
layout: provider
modified: '2026-12-01'
name: Fastcampus
nav: Providers
network: true
overview: Fastcampus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 39
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: Fastcampus Domain Security
  slug: fastcampus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fastcampus
tags:
- Company
website: https://fastcampus.co.kr
---
