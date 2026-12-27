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
- group: operate
  title: ''
  type: Support
  url: https://help.adikteev.com/hc/en-us
- group: other
  href: https://artifacts.apis.io/adikteev/hosts/adikteev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adikteev-hosts.yml
- group: other
  href: https://artifacts.apis.io/adikteev/vendors/adikteev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adikteev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/adikteev/security/adikteev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adikteev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.adikteev.com/
- group: company
  title: ''
  type: Blog
  url: https://www.adikteev.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.adikteev.com/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adikteev.com/hubfs/Legal%20doc/Terms%20%26%20conditions%20June%202026.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adikteev.com/your-personal-data
- group: commercial
  href: https://artifacts.apis.io/adikteev/terms/adikteev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adikteev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adikteev/eligibility/adikteev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adikteev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/adikteev/data-license/adikteev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adikteev-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Help site renders JavaScript shells without exposing machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://help.adikteev.com/hc/en-us
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: Adikteev provides mobile app user acquisition and retargeting solutions, helping app developers grow their user base through data‑driven advertising, in‑app retargeting, and cross‑platform campaigns. The company offers a suite of tools for user retention, performance measurement, and campaign optimization, serving clients worldwide across iOS, Android, and CTV platforms.
layout: provider
modified: '2026-10-28'
name: Adikteev
nav: Providers
network: true
overview: 'Adikteev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, Advertising, Retargeting, and User Acquisition.


  Adikteev''s developer surface includes support, engineering blog, documentation, and 9 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.16
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 12.2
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
screenshot: https://apis.io/screenshots/adikteev/adikteev-2026-11-03T120305.png
security:
- kind: domain-security
  name: Adikteev Domain Security
  slug: adikteev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adikteev
tags:
- Company
- Mobile
- Advertising
- Retargeting
- User Acquisition
website: https://www.adikteev.com/
---
