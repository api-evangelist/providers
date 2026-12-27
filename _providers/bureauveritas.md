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
  href: https://artifacts.apis.io/bureauveritas/hosts/bureauveritas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bureauveritas-hosts.yml
- group: other
  href: https://artifacts.apis.io/bureauveritas/vendors/bureauveritas-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bureauveritas-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://group.bureauveritas.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://personaldataprotection.bureauveritas.com/privacypolicy
- group: company
  title: ''
  type: Newsroom
  url: https://group.bureauveritas.com/newsroom
- group: auth
  href: https://artifacts.apis.io/bureauveritas/security/bureauveritas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bureauveritas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://group.bureauveritas.com
- group: commercial
  href: https://artifacts.apis.io/bureauveritas/terms/bureauveritas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bureauveritas-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/bureauveritas/data-license/bureauveritas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bureauveritas-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: Main website returns HTML pages without machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://group.bureauveritas.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-03'
description: Bureau Veritas is a global leader in testing, inspection and certification services, helping clients improve performance and manage risk across a wide range of industries. The company provides expertise in quality, health, safety, environment and sustainability, offering solutions that enable businesses to achieve excellence and compliance. With a presence in over 140 countries, Bureau Veritas supports clients in navigating technological and societal changes to drive sustainable performance.
layout: provider
modified: '2026-11-03'
name: Bureau Veritas
nav: Providers
network: true
overview: Bureau Veritas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Testing, Inspection, Certification, Sustainability, and ESG Reporting.
random_paper: 10
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 9.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 8.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bureau Veritas Domain Security
  slug: bureauveritas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bureauveritas
tags:
- Testing
- Inspection
- Certification
- Sustainability
- ESG Reporting
- Risk Management
website: https://group.bureauveritas.com
---
