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
  href: https://artifacts.apis.io/h2scan/hosts/h2scan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/h2scan-hosts.yml
- group: other
  href: https://artifacts.apis.io/h2scan/vendors/h2scan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/h2scan-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://h2scan.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://h2scan.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://h2scan.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://h2scan.com/company/leadership/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/H2scan
- group: auth
  href: https://artifacts.apis.io/h2scan/security/h2scan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/h2scan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://h2scan.com
coverage:
  checked: '2026-12-03'
  detail: No public developer documentation or machine‑readable API contract was found on h2scan.com or its subdomains.
  evidence:
  - status: 404
    url: https://h2scan.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: H2scan delivers advanced hydrogen sensor technology, offering cloud‑based analytics and expert support to help operators prevent failures and make smarter decisions across critical assets. Their platform provides real‑time hydrogen detection, data visualization, and predictive maintenance tools for industrial applications, ensuring safety and efficiency in hydrogen handling environments.
image: https://h2scan.com/wp-content/uploads/2026/12/Yoast-SEO-banner-12.2-1-1024x576.png
layout: provider
modified: '2026-12-03'
name: H2scan
nav: Providers
network: true
overview: 'H2scan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hydrogen, Sensors, Cloud Analytics, and Industrial.


  H2scan''s developer surface includes support and 8 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.3
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/h2scan/h2scan-2026-12-08T213705.png
security:
- kind: domain-security
  name: H2scan Domain Security
  slug: h2scan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: h2scan
tags:
- Company
- Hydrogen
- Sensors
- Cloud Analytics
- Industrial
website: https://h2scan.com
---
