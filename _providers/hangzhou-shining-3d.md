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
- description: API documentation and developer resources for Shining 3D products.
  name: Shining3D API
  slug: shining3d-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/hangzhou-shining-3d/conformance/hangzhou-shining-3d-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hangzhou-shining-3d-conformance.yml
- group: other
  href: https://artifacts.apis.io/hangzhou-shining-3d/hosts/hangzhou-shining-3d-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hangzhou-shining-3d-hosts.yml
- group: other
  href: https://artifacts.apis.io/hangzhou-shining-3d/vendors/hangzhou-shining-3d-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hangzhou-shining-3d-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shining3d.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.shining3d.com/en/support/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shining3d.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.shining3d.com/news/einstar-ez-go-your-first-ai-powered-mobile-3d-scanner?hsLang=en
- group: auth
  href: https://artifacts.apis.io/hangzhou-shining-3d/security/hangzhou-shining-3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hangzhou-shining-3d-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shining3d.com/
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on api.shining3d.com despite probing common spec endpoints.
  evidence:
  - status: 200
    url: https://api.shining3d.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hangzhou Shining 3D provides high‑accuracy 3D scanning and metrology solutions for industrial applications, including optical 3D measuring, dynamic tracking systems, handheld laser scanners, and precision inspection equipment. The company serves sectors such as manufacturing, quality control, and research, offering products like FreeScan series, OptimScan, and hybrid light‑source scanners. Its global presence includes multilingual sites and a focus on innovation in 3D digitization technology.
image: https://www.shining3d.com/hubfs/Website-2024/All%20family%20shining%203d%20digitizing%20featured.png
layout: provider
modified: '2026-12-03'
name: Hangzhou Shining 3D
nav: Providers
network: true
overview: 'Hangzhou Shining 3D is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Scanning, Metrology, Industrial, and Manufacturing.


  Hangzhou Shining 3D''s developer surface includes support and 8 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 12.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hangzhou-shining-3d/hangzhou-shining-3d-2026-12-08T213841.png
security:
- kind: domain-security
  name: Hangzhou Shining 3D Domain Security
  slug: hangzhou-shining-3d-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hangzhou-shining-3d
tags:
- Company
- 3D Scanning
- Metrology
- Industrial
- Manufacturing
website: https://www.shining3d.com/
---
