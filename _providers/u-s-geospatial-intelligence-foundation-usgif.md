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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/u-s-geospatial-intelligence-foundation-usgif/well-known/u-s-geospatial-intelligence-foundation-usgif-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/u-s-geospatial-intelligence-foundation-usgif-well-known.yml
- group: other
  href: https://artifacts.apis.io/u-s-geospatial-intelligence-foundation-usgif/hosts/u-s-geospatial-intelligence-foundation-usgif-hosts.yml
  title: ''
  type: Hosts
  url: hosts/u-s-geospatial-intelligence-foundation-usgif-hosts.yml
- group: other
  href: https://artifacts.apis.io/u-s-geospatial-intelligence-foundation-usgif/vendors/u-s-geospatial-intelligence-foundation-usgif-vendors.yml
  title: ''
  type: Vendors
  url: vendors/u-s-geospatial-intelligence-foundation-usgif-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usgif.org/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usgif.org/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://usgif.org/category/news/
- group: auth
  href: https://artifacts.apis.io/u-s-geospatial-intelligence-foundation-usgif/security/u-s-geospatial-intelligence-foundation-usgif-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/u-s-geospatial-intelligence-foundation-usgif-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usgif.org
- group: commercial
  href: https://artifacts.apis.io/u-s-geospatial-intelligence-foundation-usgif/terms/u-s-geospatial-intelligence-foundation-usgif-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/u-s-geospatial-intelligence-foundation-usgif-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/u-s-geospatial-intelligence-foundation-usgif/privacy/u-s-geospatial-intelligence-foundation-usgif-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/u-s-geospatial-intelligence-foundation-usgif-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/u-s-geospatial-intelligence-foundation-usgif/eligibility/u-s-geospatial-intelligence-foundation-usgif-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/u-s-geospatial-intelligence-foundation-usgif-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/u-s-geospatial-intelligence-foundation-usgif/data-license/u-s-geospatial-intelligence-foundation-usgif-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/u-s-geospatial-intelligence-foundation-usgif-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: The USGIF website provides no machine‑readable API specification despite public pages.
  evidence:
  - status: error
    url: https://usgif.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: The U.S. Geospatial Intelligence Foundation (USGIF) is a nonprofit organization that serves as the global community for geospatial intelligence (GEOINT). It brings together government, industry, and academia to advance the use of geospatial data, analytics, and technology for national security and public benefit. USGIF hosts the annual GEOINT Symposium, provides education, research, and networking opportunities, and publishes standards and best practices for the GEOINT ecosystem.
image: https://usgif.org/wp-content/plugins/bb-plugin/img/pixel.png
layout: provider
modified: '2026-10-28'
name: U.S. Geospatial Intelligence Foundation (USGIF)
nav: Providers
network: true
overview: U.S. Geospatial Intelligence Foundation (USGIF) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geospatial, Intelligence, Non-Profit, and Community.
random_paper: 10
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.81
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
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/u-s-geospatial-intelligence-foundation-usgif/u-s-geospatial-intelligence-foundation-usgif-2026-11-03T145339.png
security:
- kind: domain-security
  name: U.S. Geospatial Intelligence Foundation (USGIF) Domain Security
  slug: u-s-geospatial-intelligence-foundation-usgif-domain-security
  summary_line: TLSv1.3 · DMARC
slug: u-s-geospatial-intelligence-foundation-usgif
tags:
- Company
- Geospatial
- Intelligence
- Non-Profit
- Community
website: https://usgif.org
---
