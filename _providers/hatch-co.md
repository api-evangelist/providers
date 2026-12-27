---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/hatch-co/hosts/hatch-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hatch-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/hatch-co/vendors/hatch-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hatch-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hatch.co/terms
- group: operate
  title: ''
  type: Support
  url: https://help.hatch.co/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hatch.co/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.hatch.co/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.hatch.co/
- group: auth
  href: https://artifacts.apis.io/hatch-co/security/hatch-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hatch-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hatch.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hatch.co/learn/hatch-sleep-clock
- group: commercial
  href: https://artifacts.apis.io/hatch-co/terms/hatch-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hatch-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hatch-co/privacy/hatch-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hatch-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hatch-co/eligibility/hatch-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hatch-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hatch-co/ai-preferences/hatch-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hatch-co-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hatch-co/data-license/hatch-co-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hatch-co-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Hatch provides smart sleep devices and does not offer a public developer API.
  evidence:
  - status: 200
    url: https://www.hatch.co/
  reason: not-a-software-company
  state: none
created: '2026-10-29'
description: Hatch offers a variety of smart sleep devices to help you sleep better night after night. Create healthy sleeping habits for the whole family with Hatch. Their flagship Hatch Sleep Clock is a sleep tracker designed to get you to sleep without relying on scores, offering customizable light and sound routines.
image: https://www.hatch.co/img/logos/hatch-logo.svg
layout: provider
modified: '2026-10-29'
name: Hatch
nav: Providers
network: true
overview: 'Hatch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sleep, Health, Smart Home, IoT, and Family.


  Hatch''s developer surface includes support, engineering blog, documentation, getting-started guide, and 11 more developer resources.'
plans:
- name: Hatch Plans Pricing
  plan_count: 0
  slug: hatch-co-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Hatch Rate Limits
  slug: hatch-co-rate-limits
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 16.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.14
  coverage:
    artifact_dirs: 27
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    conformance: unknown
    mcp: derived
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
screenshot: https://apis.io/screenshots/hatch-co/hatch-co-2026-11-03T133238.png
security:
- kind: authentication
  name: Hatch Authentication
  slug: hatch-co-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Hatch Domain Security
  slug: hatch-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hatch-co
tags:
- Sleep
- Health
- Smart Home
- IoT
- Family
- Wellness
website: https://www.hatch.co/
---
