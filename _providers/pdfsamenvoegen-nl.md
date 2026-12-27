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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://pdfsamenvoegen.nl/privacy/
- group: auth
  href: https://artifacts.apis.io/pdfsamenvoegen-nl/well-known/pdfsamenvoegen-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pdfsamenvoegen-nl-security.txt
- group: agent
  href: https://artifacts.apis.io/pdfsamenvoegen-nl/well-known/pdfsamenvoegen-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pdfsamenvoegen-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/pdfsamenvoegen-nl/hosts/pdfsamenvoegen-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdfsamenvoegen-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdfsamenvoegen-nl/vendors/pdfsamenvoegen-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdfsamenvoegen-nl-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pdfsamenvoegen.nl/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdfsamenvoegen.nl/privacy/
- group: start
  title: ''
  type: Login
  url: https://pdfsamenvoegen.nl/accounts/login/
- group: company
  title: ''
  type: Blog
  url: https://pdfsamenvoegen.nl/blog/
- group: auth
  href: https://artifacts.apis.io/pdfsamenvoegen-nl/security/pdfsamenvoegen-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pdfsamenvoegen-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pdfsamenvoegen-nl/security/pdfsamenvoegen-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdfsamenvoegen-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdfsamenvoegen.nl/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://pdfsamenvoegen.nl/mcp
  - status: 200
    url: https://pdfsamenvoegen.nl/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: PDF Samenvoegen is a Dutch online service that allows users to merge multiple PDF files into a single document without requiring an account or upload. The tool supports up to 25 files, provides drag‑and‑drop ordering, and generates a downloadable PDF instantly. It is free, privacy‑focused, and designed for quick, hassle‑free PDF combination for personal and professional use.
image: https://pdfsamenvoegen.nl/static/images/og-image.1ae4d2c519d7.png
layout: provider
modified: '2026-11-20'
name: PDF Samenvoegen
nav: Providers
network: true
overview: 'PDF Samenvoegen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include PDF, Tool, File, Merge, and Free.


  PDF Samenvoegen''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 15.1
      score: 23.7
      weight: 0.15
    base: 13.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PDF Samenvoegen Domain Security
  slug: pdfsamenvoegen-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PDF Samenvoegen Vulnerability Disclosure
  slug: pdfsamenvoegen-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pdfsamenvoegen-nl
tags:
- PDF
- Tool
- File
- Merge
- Free
website: https://pdfsamenvoegen.nl/
---
