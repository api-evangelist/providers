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
- group: agent
  href: https://artifacts.apis.io/japan-post/llms/japan-post-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/japan-post-llms.txt
- group: other
  href: https://artifacts.apis.io/japan-post/hosts/japan-post-hosts.yml
  title: ''
  type: Hosts
  url: hosts/japan-post-hosts.yml
- group: commercial
  href: https://mypage.jpid.pf.japanpost.jp/register/terms
  title: ''
  type: TermsOfService
  url: https://mypage.jpid.pf.japanpost.jp/register/terms?_gl=1*1m33ffs*_ga*NDEwODQwNTg3LjE3NDg0OTQxMzM.*_ga_SHH42S0D3Z*czE3Njg0MDI3NTIkbzE2JGcxJHQxNzY4NDAyNzk0JGoxOCRsMCRoMA..
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.post.japanpost.jp/privacy.html
- group: auth
  href: https://artifacts.apis.io/japan-post/security/japan-post-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/japan-post-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.post.japanpost.jp
- group: commercial
  href: https://artifacts.apis.io/japan-post/terms/japan-post-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/japan-post-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/japan-post/privacy/japan-post-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/japan-post-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/japan-post/eligibility/japan-post-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/japan-post-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/japan-post/data-license/japan-post-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/japan-post-data-license.yml
coverage:
  checked: '2026-10-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at api.japanpost.jp.
  evidence:
  - status: 0
    url: https://api.japanpost.jp/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: Japan Post (日本郵便株式会社) is Japan's national postal service provider, offering mail, parcel, logistics, financial and insurance services. It operates an extensive domestic and international network, providing online tools for postage calculation, tracking, address lookup, and e‑services for individuals and businesses. The corporation also runs digital platforms for e‑mail, banking, and e‑commerce support, reflecting its modernized operations beyond traditional mail.
image: https://www.post.japanpost.jp/assets/images/logo-yubin-text.svg
layout: provider
modified: '2026-10-13'
name: Japan Post
nav: Providers
network: true
overview: Japan Post is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Postal, Logistics, Finance, and e-Services.
random_paper: 21
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.68
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/japan-post/japan-post-2026-11-03T134125.png
security:
- kind: domain-security
  name: Japan Post Domain Security
  slug: japan-post-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: japan-post
tags:
- Company
- Postal
- Logistics
- Finance
- e-Services
website: https://www.post.japanpost.jp
---
