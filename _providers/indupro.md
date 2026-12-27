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
  href: https://artifacts.apis.io/indupro/hosts/indupro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indupro-hosts.yml
- group: other
  href: https://artifacts.apis.io/indupro/vendors/indupro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indupro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.induprotx.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.induprotx.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.induprotx.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.induprotx.com/our-company/team/
- group: auth
  href: https://artifacts.apis.io/indupro/security/indupro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indupro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.induprotx.com/
coverage:
  checked: '2026-12-04'
  detail: InduPro is a biotechnology company with no public developer API documented.
  evidence:
  - status: 200
    url: https://www.induprotx.com/
  reason: not-a-software-company
  state: none
created: '2026-12-04'
description: InduPro is a clinical-stage biotechnology company advancing a broad pipeline of potential first‑in‑class bispecific and multispecific therapeutics in oncology and immunology. The company focuses on spatial biology to design proximity‑by‑design medicines, aiming to improve human health through innovative therapeutic approaches.
image: https://www.induprotx.com/wp-content/themes/indupro/screenshot.png
layout: provider
modified: '2026-12-04'
name: InduPro
nav: Providers
network: true
overview: InduPro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Oncology, Immunology, Therapeutics, and Spatial Biology.
random_paper: 9
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/indupro/indupro-2026-12-08T220420.png
security:
- kind: domain-security
  name: InduPro Domain Security
  slug: indupro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: indupro
tags:
- Biotechnology
- Oncology
- Immunology
- Therapeutics
- Spatial Biology
- Clinical Stage
website: https://www.induprotx.com/
---
