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
  href: https://artifacts.apis.io/epson/hosts/epson-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epson-hosts.yml
- group: other
  href: https://artifacts.apis.io/epson/vendors/epson-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epson-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://epson.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://epson.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.epson.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cp.epson.com/
- group: auth
  href: https://artifacts.apis.io/epson/security/epson-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epson-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epson.com/
- group: commercial
  href: https://artifacts.apis.io/epson/terms/epson-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/epson-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/epson/eligibility/epson-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/epson-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/epson/ai-preferences/epson-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/epson-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/epson/data-license/epson-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/epson-data-license.yml
created: '2026-10-27'
description: Epson is a global technology company that designs and manufactures imaging, printing, and visual communication products. It serves consumers, businesses, and industrial markets with printers, scanners, projectors, and industrial automation solutions. The company emphasizes innovation, sustainability, and a broad international presence across many regions.
layout: provider
modified: '2026-10-27'
name: Epson
nav: Providers
network: true
overview: 'Epson is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Printing, Imaging, Automation, and Hardware.


  Epson''s developer surface includes engineering blog, documentation, and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.5
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/epson/epson-2026-11-03T131607.png
security:
- kind: domain-security
  name: Epson Domain Security
  slug: epson-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: epson
tags:
- Company
- Printing
- Imaging
- Automation
- Hardware
- Consumer
website: https://epson.com/
---
