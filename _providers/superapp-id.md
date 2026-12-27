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
  href: https://artifacts.apis.io/superapp-id/hosts/superapp-id-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/superapp-id-hosts.yml
- group: other
  href: https://artifacts.apis.io/superapp-id/vendors/superapp-id-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/superapp-id-vendors.yml
- group: auth
  href: https://artifacts.apis.io/superapp-id/security/superapp-id-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superapp-id-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superapp.id/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superapp.id/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superapp.id/terms-condition.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://superapp.id/privacy-policy.html
coverage:
  checked: '2026-12-24'
  detail: superapp.id is a consumer and village-agent shopping site that points only to its Android app (com.superagent.agent), seller registration and legal pages; /developers, /docs and /api return its Halaman Tidak Ditemukan 404 page, app.superapp.id is just an app deep-link redirect, and api.superapp.id does not resolve.
  evidence:
  - status: 200
    url: https://superapp.id/
  - status: 404
    url: https://superapp.id/developers
  - status: 404
    url: https://superapp.id/docs
  - status: 200
    url: https://app.superapp.id/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: SuperApp (Aplikasi Super, operated by PT Krakatau Karya Abadi) is an Indonesian social-commerce and rural distribution platform that supplies staple goods to agent-run village shops across East Java through a single Android app, with free delivery, a Jawara loyalty program, promotions and seller registration. It publishes no public developer program, API or documentation. Backed by Y Combinator.
layout: provider
modified: '2026-12-24'
name: SuperApp
nav: Providers
network: true
overview: SuperApp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Social Commerce, Distribution, and Indonesia.
random_paper: 10
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.43
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SuperApp Domain Security
  slug: superapp-id-domain-security
  summary_line: TLSv1.3
slug: superapp-id
tags:
- Company
- E-Commerce
- Social Commerce
- Distribution
- Indonesia
- Mobile App
website: https://superapp.id/
---
