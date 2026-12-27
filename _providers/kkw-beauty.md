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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kkw-beauty/well-known/kkw-beauty-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kkw-beauty-well-known.yml
- group: other
  href: https://artifacts.apis.io/kkw-beauty/hosts/kkw-beauty-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kkw-beauty-hosts.yml
- group: other
  href: https://artifacts.apis.io/kkw-beauty/vendors/kkw-beauty-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kkw-beauty-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/kkw-beauty/security/kkw-beauty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kkw-beauty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skknbykim.com/password
coverage:
  checked: '2026-12-05'
  detail: API documentation is behind a password-protected page at /password, preventing public access.
  evidence:
  - status: 200
    url: https://skknbykim.com/password
  reason: auth-required
  state: gated
created: '2026-12-05'
description: SKKN BY KIM is a luxury skincare brand founded by Kim Kardashian, offering a range of high‑performance beauty products focused on skin health and confidence. The brand emphasizes innovative formulations, sustainable packaging, and a personalized approach to self‑care. Although the company announced winding down operations in 2025, its legacy includes a curated line of cleansers, serums, moisturizers, and body care items that have been featured in major retail channels and online platforms.
image: http://skknbykim.com/cdn/shop/files/Color_Black_2.png?crop=center&height=1024&v=1655232598&width=1024
layout: provider
modified: '2026-12-05'
name: SKKN BY KIM
nav: Providers
network: true
overview: SKKN BY KIM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Beauty, Luxury, and Cosmetics.
random_paper: 28
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.23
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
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
screenshot: https://apis.io/screenshots/kkw-beauty/kkw-beauty-2026-12-08T222930.png
security:
- kind: domain-security
  name: SKKN BY KIM Domain Security
  slug: kkw-beauty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kkw-beauty
tags:
- Company
- Skincare
- Beauty
- Luxury
- Cosmetics
website: https://skknbykim.com/password
---
