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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/twentyfour26/hosts/twentyfour26-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/twentyfour26-hosts.yml
- group: other
  href: https://artifacts.apis.io/twentyfour26/vendors/twentyfour26-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/twentyfour26-vendors.yml
- group: auth
  href: https://artifacts.apis.io/twentyfour26/security/twentyfour26-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twentyfour26-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://twentyfour26.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://twentyfour26.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://twentyfour26.com/terms/
- group: start
  title: ''
  type: Login
  url: https://twentyfour26.com/sign-in?redirect_url=%2Fparts
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://twentyfour26.com/privacy/
coverage:
  checked: '2026-12-24'
  detail: twentyfour26 sells CNC machining through a web upload-and-quote account; its site (homepage, privacy, terms, sitemap) links no API, docs or developer program, and /docs and /developers return 404.
  evidence:
  - status: 200
    url: https://twentyfour26.com/
  - status: 200
    url: https://twentyfour26.com/sitemap.xml
  - status: 404
    url: https://twentyfour26.com/docs
  - status: 404
    url: https://twentyfour26.com/developers
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: twentyfour26 is a Y Combinator and Founders, Inc backed rapid CNC machining shop in San Francisco. Customers upload a STEP file (optionally with a PDF drawing); twentyfour26's software reads the geometry, checks whether the part fits its standardized machining cell, flags features that need changing, and turns accepted designs into a quote and machining plan, with parts cut and inspected in its own shop. It offers online part submission and quoting through a web account; it publishes no public API, developer documentation, SDK or machine-readable contract.
layout: provider
modified: '2026-12-24'
name: twentyfour26
nav: Providers
network: true
overview: twentyfour26 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, CNC Machining, Hardware, and Quoting.
random_paper: 31
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 10.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.73
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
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
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: twentyfour26 Domain Security
  slug: twentyfour26-domain-security
  summary_line: TLSv1.3 · DMARC
slug: twentyfour26
tags:
- Company
- Manufacturing
- CNC Machining
- Hardware
- Quoting
- Y Combinator
website: https://twentyfour26.com/
---
