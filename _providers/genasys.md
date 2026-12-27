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
- group: auth
  href: https://artifacts.apis.io/genasys/well-known/genasys-my-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/genasys-my-security.txt
- group: agent
  href: https://artifacts.apis.io/genasys/well-known/genasys-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genasys-well-known.yml
- group: other
  href: https://artifacts.apis.io/genasys/hosts/genasys-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genasys-hosts.yml
- group: other
  href: https://artifacts.apis.io/genasys/vendors/genasys-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genasys-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.genasys.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.genasys.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.genasys.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.genasys.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.genasys.com/category/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.genasys.com/
- group: auth
  href: https://artifacts.apis.io/genasys/security/genasys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genasys-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.genasys.com/
- group: commercial
  href: https://artifacts.apis.io/genasys/terms/genasys-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/genasys-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/genasys/privacy/genasys-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/genasys-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/genasys/eligibility/genasys-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/genasys-eligibility.yml
created: '2026-10-25'
description: Genasys provides emergency communications software and acoustic devices that enable real‑time, targeted evacuation management, mass notification, and audible alerts through networked acoustic hailing devices. Their platform helps organizations be ready when it matters, combining protective communications, mass notification technology, and acoustic solutions for critical events.
layout: provider
modified: '2026-10-25'
name: Genasys
nav: Providers
network: true
overview: 'Genasys is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Emergency Communications, Acoustic Devices, Mass Notification, and Evacuation Management.


  Genasys'' developer surface includes support, engineering blog, documentation, and 12 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 15.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.93
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 15.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genasys/genasys-2026-11-03T132548.png
security:
- kind: domain-security
  name: Genasys Domain Security
  slug: genasys-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: genasys
tags:
- Company
- Emergency Communications
- Acoustic Devices
- Mass Notification
- Evacuation Management
website: https://www.genasys.com/
---
