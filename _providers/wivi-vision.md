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
  href: https://artifacts.apis.io/wivi-vision/hosts/wivi-vision-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wivi-vision-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wivivision.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wivivision.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://wivivision.com/news/
- group: auth
  href: https://artifacts.apis.io/wivi-vision/security/wivi-vision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wivi-vision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wivivision.com
- group: company
  title: ''
  type: Blog
  url: https://wivivision.com/blog/
- group: commercial
  href: https://artifacts.apis.io/wivi-vision/terms/wivi-vision-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wivi-vision-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wivi-vision/privacy/wivi-vision-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wivi-vision-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wivi-vision/eligibility/wivi-vision-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wivi-vision-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wivi-vision/data-license/wivi-vision-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wivi-vision-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.wivivision.com
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: WIVI Vision provides innovative e‑health solutions focused on visual health. It assesses, detects and trains non‑strabismic binocular dysfunctions, offering a rapid 10‑minute visual assessment that measures over 100 parameters across five visual areas. The platform aims to improve quality of life by delivering objective, integral eye‑care diagnostics and personalized training, positioning itself at the intersection of technology and eye health.
image: https://wivivision.com/wp-content/uploads/2024/11/wivi-circulo-arcoiris2.png
layout: provider
modified: '2026-10-21'
name: WIVI Vision
nav: Providers
network: true
overview: 'WIVI Vision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Eye Care, Diagnostics, and Innovation.


  WIVI Vision''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.18
  coverage:
    artifact_dirs: 14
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
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wivi-vision/wivi-vision-2026-11-03T150222.png
security:
- kind: domain-security
  name: WIVI Vision Domain Security
  slug: wivi-vision-domain-security
  summary_line: TLSv1.3
slug: wivi-vision
tags:
- Company
- Health Tech
- Eye Care
- Diagnostics
- Innovation
website: https://www.wivivision.com
---
