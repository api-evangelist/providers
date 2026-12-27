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
  href: https://artifacts.apis.io/clas/hosts/clas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clas-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clas.com/en/b-line/communication-goods-excl/goods-excl/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clas.com/fr/privacy-policy-cookie-restriction-mode
- group: start
  title: ''
  type: Login
  url: https://www.clas.com/fr/customer/account/login/
- group: auth
  href: https://artifacts.apis.io/clas/security/clas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clas.com
- group: other
  href: https://artifacts.apis.io/clas/privacy/clas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clas-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.clas.com
  - status: 403
    url: https://equityzen.com/company/clas
  reason: no-developer-program
  state: none
created: '2026-10-08'
description: Clas is a European industrial equipment supplier offering a wide range of workshop solutions, lifts, compressors, and tools. Their online store provides product catalogs, technical manuals, and a quick‑checkout system for professional users. The site includes detailed product pages, distributor contacts, and support resources, reflecting a mature e‑commerce platform for industrial customers.
image: https://www.clas.com/media/seo/store/logo/default/Clas-img-partage.jpg
layout: provider
modified: '2026-10-08'
name: Clas
nav: Providers
network: true
overview: Clas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 19
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clas/clas-2026-11-03T124322.png
security:
- kind: domain-security
  name: Clas Domain Security
  slug: clas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clas
tags:
- Company
website: https://www.clas.com
---
